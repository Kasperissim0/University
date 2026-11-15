import json
import numpy as np
import argparse
import os
import heapq
from problem import Problem
import re
from numpy import random
    
class Heuristic:
    def __init__(self, problem_specification):
         pass

    def estimate(self, state):
        return 0.

class Solver:
    def __init__(self):
        pass
    
    def get_solution(self, node):
        """
        Backtrack a solution.
        """
        raise NotImplementedError()

    def solve(self, problem, heuristic):
        """
        Try up to 10 random actions
        """
        state = problem.get_initial_state()
        if problem.is_goal_state(state):
            return self.get_solution(None)
        for i in range(10):
            # Note that the following random state could be infeasible
            possible_actions = problem.get_actions(state)
            action = random.choice(possible_actions)
            state, cost = problem.take_action(state, action)

            if problem.is_goal_state(state):
                return self.get_solution(None)
                        
        # If no solution is found
        raise ValueError("I was not able to solve the problem, sorry.")
    

if __name__ == "__main__":
    # parsing of commandline arguments
    parser = argparse.ArgumentParser("My amazing solvers.")
    parser.add_argument("solver")
    parser.add_argument("filename")
    args = parser.parse_args()

    # load problem specification
    if not os.path.exists(args.filename):
        raise ValueError("File not found.")
    
    with open(args.filename, "r") as f:
        problem_specification = json.load(f)
        
    print(problem_specification)
    print("I should run the following solver:", args.solver)
           
    problem = Problem(problem_specification=problem_specification)

    if args.solver == "Astar-with-heuristic":
        heuristic = Heuristic(problem_specification=problem_specification)
    elif args.solver == "Astar-no-heuristic":
        heuristic = Heuristic(problem_specification=problem_specification)
    else:
        raise ValueError("Invalid solver")
    solver = Solver()
    solver.solve(problem, heuristic)


