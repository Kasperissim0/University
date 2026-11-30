import json
import numpy as np
import argparse
import os
import heapq
import re
from problem import Problem

class Point(tuple):
    __slots__ = ()

    def __new__(cls, x, y):
        return super().__new__(cls, (x, y))

    x = property(lambda self: self[0])
    y = property(lambda self: self[1])
    
class Heuristic:
    def __init__(self, problemInfo):
        self.updateLocation(problemInfo["parameters"]["start_position"]).updateGoal(problemInfo["packages"][0]["position"])
        self.cost = problemInfo["terrain_costs"]

    def updateLocation(self, newLocation):
        self.location = Point(*newLocation)
        return self

    def updateGoal(self, newGoal):
        self.goal = Point(*newGoal)
        return self
    
    def estimate(self, state): # use L_1 manhattan distance (since diagonal moves aren't allowed)
        return abs(state.x - self.location.x) + abs(state.y - self.location.y)

class Solver:
    __supportedSolvers = ("Astar-with-heuristic", "Astar-no-heuristic")

    @classmethod
    def getOptions(cls): return cls.__supportedSolvers;
    
    def __init__(self): pass
    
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
            action = np.random.choice(possible_actions)
            state, cost = problem.take_action(state, action)

            if problem.is_goal_state(state):
                return self.get_solution(None)
                        
        # If no solution is found
        raise ValueError("I was not able to solve the problem, sorry.")
    
# def jsonOnly(file):
#     if file.lower().endswith(".json"):
#         return file # all erorrs must be ValueError per spec
#     raise ValueError(f"problem specification ({file}) must be a .json file type")

def validate(solver, file):
    options = Solver.getOptions()
    # all erorrs must be ValueError per spec
    if solver not in options:
        raise ValueError(f"invalid solver: '{solver}'. allowed: {', '.join(options)}")
    if not file.lower().endswith(".json"):
        raise ValueError(f"problem specification ({file}) must be a .json file")
    if not os.path.exists(file):
            raise ValueError(f"'{file}' does not exist")
    return solver, file

if __name__ == "__main__":
    # # set up argument schema
    # requiredArguments = (
    #     ("solver",   {"choices": Solver.getOptions()}),
    #     ("filename", {"type"   : jsonOnly})
    # )

    # # parse arguments
    # parser = argparse.ArgumentParser()
    # for option, constraint in requiredArguments: 
    #     parser.add_argument(option, **constraint)
    # args = parser.parse_args()

    parser = argparse.ArgumentParser()
    parser.add_argument("solver")
    parser.add_argument("filename")
    args = parser.parse_args() 
    solver, file = validate(args.solver, args.filename)

    # load problem specification
    try: # all erorrs must be ValueError per spec
        with open(file, "r") as filePath: 
            problemInfo = json.load(filePath)
    except FileNotFoundError: 
        raise ValueError(f"File not found: {file}")
        
    # log inputs
    print("solving the following problem:")
    print(json.dumps(problemInfo, indent=3))
    print("using the following solver:", solver)

    # attempt to solve
    Solver().solve(Problem(problemInfo), Heuristic(problemInfo))
