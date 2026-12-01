#!/usr/bin/env python3
"""
Test runner & benchmarking utility for search algorithms in solution.py.
Compares:
  1. greedy (Greedy Best-First)
  2. Astar-with-heuristic (A*)
  3. Astar-no-heuristic (Uniform Cost Search)
"""

import argparse
import glob
import json
import math
import os
import sys
import time
from typing import Dict, Any, List

# Environment fallback: if numpy is not in current environment, check ~/Code/.venv
try:
    import numpy
except ImportError:
    venv_python = os.path.expanduser("~/Code/.venv/bin/python")
    if os.path.exists(venv_python) and sys.executable != venv_python:
        os.execv(venv_python, [venv_python] + sys.argv)
    else:
        raise

from solution import Problem, Solver, SolverMode, Heuristic

SOLVER_MAP = {
    "1": SolverMode.GREEDY,
    "2": SolverMode.A_STAR,
    "3": SolverMode.UCS,
}

def benchmark_solver(problem_data: Dict[str, Any], solver_mode: str) -> Dict[str, Any]:
    """Runs a single solver on problem data and returns timing and metrics."""
    problem = Problem(problem_data)
    heuristic = Heuristic(problem_data)
    solver = Solver()

    start_time = time.perf_counter()
    try:
        result = solver.solve(problem, solver_mode, heuristic)
        elapsed_ms = (time.perf_counter() - start_time) * 1000.0
        return {
            "status": "SOLVED",
            "time_ms": elapsed_ms,
            "cost": result.get("total_cost", 0.0),
            "expansions": result.get("n_expansions", 0),
            "steps": len(result.get("action_sequence", [])),
        }
    except ValueError as e:
        elapsed_ms = (time.perf_counter() - start_time) * 1000.0
        return {
            "status": "UNSOLVABLE",
            "time_ms": elapsed_ms,
            "cost": None,
            "expansions": None,
            "steps": None,
            "error": str(e),
        }

def get_problem_stats(problem_data: Dict[str, Any]) -> Dict[str, Any]:
    """Extracts grid dimensions, package count, and total walkable state space size."""
    params = problem_data["parameters"]
    w, h = params["grid_width"], params["grid_height"]
    pkgs = len(problem_data["packages"])
    terrain_costs = problem_data["terrain_costs"]
    walkable = sum(
        1
        for row in problem_data["grid_map"]
        for cell in row
        if terrain_costs.get(cell, -1) > 0
    )
    return {
        "grid": f"{w}x{h}",
        "pkgs": pkgs,
        "states": walkable * (2 ** pkgs),
    }

def run_tests(files: List[str], solvers: List[str] = None, runs: int = 1, verbose: bool = False, check_optimality: bool = True):
    if solvers is None:
        solvers = [SOLVER_MAP["1"], SOLVER_MAP["2"], SOLVER_MAP["3"]]

    header = (
        f"{'Problem':<24} | {'Grid':^7} | {'Pkgs':^4} | {'States':^7} | "
        f"{'Solver':<21} | {'Status':^10} | {'Time (ms)':^11} | {'Cost':^10} | {'Exp':^7} | {'Steps':^7}"
    )
    sep = "-" * len(header)
    print(sep)
    print(header)
    print(sep)

    check_messages = []

    for filepath in files:
        filename = os.path.basename(filepath)
        try:
            with open(filepath, "r") as f:
                data = json.load(f)
            stats = get_problem_stats(data)
        except Exception as err:
            print(f"{filename:<24} | Error loading file: {err}")
            continue

        file_lines = []
        solver_results = {}
        for mode in solvers:
            total_time = 0.0
            last_res = None
            for _ in range(runs):
                res = benchmark_solver(data, mode)
                total_time += res["time_ms"]
                last_res = res

            solver_results[mode] = last_res
            status = last_res["status"]
            if status == "UNSOLVABLE" and not verbose:
                continue

            avg_time = total_time / runs
            time_str = f"{avg_time:6.2f} ms"
            cost_str = f"{last_res['cost']:8.2f}" if last_res["cost"] is not None else "   N/A  "
            exp_str = f"{last_res['expansions']:5d}" if last_res["expansions"] is not None else "  N/A  "
            step_str = f"{last_res['steps']:5d}" if last_res["steps"] is not None else "  N/A  "

            file_lines.append(
                f"{filename:<24} | {stats['grid']:^7} | {stats['pkgs']:^4} | {stats['states']:^7} | "
                f"{mode:<21} | {status:^10} | {time_str:^11} | {cost_str:^10} | {exp_str:^7} | {step_str:^7}"
            )

        if file_lines:
            for line in file_lines:
                print(line)
            print(sep)

        # Check UCS and A* cost optimality (matches hidden with -q, mismatches always break through)
        ucs_res = solver_results.get(SolverMode.UCS)
        if ucs_res is None:
            ucs_res = benchmark_solver(data, SolverMode.UCS)

        astar_res = solver_results.get(SolverMode.A_STAR)
        if astar_res is None:
            astar_res = benchmark_solver(data, SolverMode.A_STAR)

        if ucs_res["status"] == "SOLVED" and astar_res["status"] == "SOLVED":
            if math.isclose(ucs_res["cost"], astar_res["cost"], rel_tol=1e-5, abs_tol=1e-6):
                if check_optimality:
                    check_messages.append(f"  ✅ Match for {filename}: Cost = {ucs_res['cost']:.4f}")
            else:
                check_messages.append(f"  ❌ Mismatch for {filename}: {ucs_res['cost']:.4f} != {astar_res['cost']:.4f}")
        elif ucs_res["status"] == "UNSOLVABLE" and astar_res["status"] == "UNSOLVABLE":
            if check_optimality and verbose:
                check_messages.append(f"  ✅ Match for {filename}: Both UCS and A* are UNSOLVABLE")
        else:
            check_messages.append(f"  ❌ Mismatch for {filename}: UCS is {ucs_res['status']} while A* is {astar_res['status']}")

    if check_messages:
        print("\nCost Optimality Checks (UCS vs A*):")
        for msg in check_messages:
            print(msg)

def main():
    parser = argparse.ArgumentParser(description="Benchmark solvers across problem test suites.")
    parser.add_argument("files", nargs="*", help="Specific problem JSON files to test (defaults to problem*.json)")
    parser.add_argument("-s", "--show", type=str, default="123", help="Solvers to run (1: Greedy, 2: A*, 3: UCS, e.g. -s 1, -s 2, -s 12)")
    parser.add_argument("-v", "--verbose", action="store_true", help="Show unsolvable problems/results (hidden by default)")
    parser.add_argument("-q", "--quiet", action="store_true", help="Hide passing UCS == A* checks (mismatches still shown)")
    parser.add_argument("--runs", "-r", type=int, default=1, help="Number of repetitions to average timings over (default: 1)")
    args = parser.parse_args()

    selected_solvers = [SOLVER_MAP[d] for d in ["1", "2", "3"] if d in args.show]
    if not selected_solvers:
        print(f"Error: Invalid solver selection '{args.show}'. Must contain digits 1 (Greedy), 2 (A*), or 3 (UCS).")
        sys.exit(1)

    target_files = args.files
    if not target_files:
        target_files = sorted(glob.glob("problem*.json"))
        if not target_files:
            print("No problem files found in current directory.")
            sys.exit(1)

    run_tests(target_files, solvers=selected_solvers, runs=max(1, args.runs), verbose=args.verbose, check_optimality=(not args.quiet))

if __name__ == "__main__":
    main()
