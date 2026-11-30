#!/usr/bin/env python3
"""
Test runner & benchmarking utility for search algorithms in solution.py.
Compares:
  1. Astar-with-heuristic (A*)
  2. greedy (Greedy Best-First)
  3. Astar-no-heuristic (Uniform Cost Search)
"""

import argparse
import glob
import json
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

SOLVERS = [
    SolverMode.GREEDY,
    SolverMode.UCS,
    SolverMode.A_STAR,
]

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

def run_tests(files: List[str], runs: int = 1):
    header = f"{'Problem':<24} | {'Solver':<22} | {'Status':^10} | {'Time (ms)':^11} | {'Cost':^10} | {'Exp':^7} | {'Steps':^7}"
    sep = "-" * len(header)
    print(sep)
    print(header)
    print(sep)

    for filepath in files:
        filename = os.path.basename(filepath)
        try:
            with open(filepath, "r") as f:
                data = json.load(f)
        except Exception as err:
            print(f"{filename:<24} | Error loading file: {err}")
            continue

        for mode in SOLVERS:
            total_time = 0.0
            last_res = None
            for _ in range(runs):
                res = benchmark_solver(data, mode)
                total_time += res["time_ms"]
                last_res = res

            avg_time = total_time / runs
            time_str = f"{avg_time:6.2f} ms"
            status = last_res["status"]
            cost_str = f"{last_res['cost']:8.2f}" if last_res["cost"] is not None else "   N/A  "
            exp_str = f"{last_res['expansions']:5d}" if last_res["expansions"] is not None else "  N/A  "
            step_str = f"{last_res['steps']:5d}" if last_res["steps"] is not None else "  N/A  "

            print(f"{filename:<24} | {mode:<22} | {status:^10} | {time_str:^11} | {cost_str:^10} | {exp_str:^7} | {step_str:^7}")
        print(sep)

def main():
    parser = argparse.ArgumentParser(description="Benchmark solvers across problem test suites.")
    parser.add_argument("files", nargs="*", help="Specific problem JSON files to test (defaults to problem*.json)")
    parser.add_argument("--runs", "-r", type=int, default=1, help="Number of repetitions to average timings over (default: 1)")
    args = parser.parse_args()

    target_files = args.files
    if not target_files:
        target_files = sorted(glob.glob("problem*.json"))
        if not target_files:
            print("No problem files found in current directory.")
            sys.exit(1)

    run_tests(target_files, runs=max(1, args.runs))

if __name__ == "__main__":
    main()
