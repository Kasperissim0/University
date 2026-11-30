from typing import Tuple, Dict, Any
from numpy.typing import NDArray
import numpy as np
import argparse
import heapq
import json
import os
import re

class Problem:

    def __init__(self, problem_specification:Dict[str, Any]):
        """
        Initializes the problem. Specification should be the content of the json-file with the problem description.
        """
        self.setup(problem_specification)

    def setup(self, problem_specification:Dict[str, Any]):
        """
        Parse problem configuration and store internally.
        """
        # store general problem information
        self.grid_width = problem_specification["parameters"]["grid_width"]
        self.grid_height = problem_specification["parameters"]["grid_height"]
        self.start_position = problem_specification["parameters"]["start_position"]
        self.depot_position = problem_specification["parameters"]["depot_position"]
        self.packages = problem_specification["packages"]
        self.num_packages = len(self.packages)
        self.grid_map = problem_specification["grid_map"]
        self.terrain_costs = problem_specification["terrain_costs"]

        assert len(self.grid_map) == self.grid_height
        for y in range(self.grid_height):
            assert len(self.grid_map[y]) == self.grid_width

        # parse costs for solving tasks with workers
        all_costs = [[] for _ in range(self.grid_height)]
        for y in range(self.grid_height):
            for x in range(self.grid_width):
                all_costs[y].append(self.terrain_costs[self.grid_map[y][x]])
        self.all_costs = np.array(all_costs)

        # map from package positions to id
        self.package_pos_to_id = {}
        for package in self.packages:
            k, v = package["id"], package["position"]
            self.package_pos_to_id[tuple(v)] = k

    def get_initial_state(self) -> Tuple[int, int, Tuple[bool, ...]]:
        return (self.start_position[0], self.start_position[1], tuple([False for _ in range(self.num_packages)]))
    
    def _is_valid(self, state: Tuple[int, int, Tuple[bool, ...]]):
        """
        Checks whether state is valid. Throws an exception if it is not valid.
        """
        assert len(state) == 3
        assert len(state[2]) == self.num_packages
        assert (state[0] >= 0) and (state[0] < self.grid_width)
        assert (state[1] >= 0) and (state[1] < self.grid_height)
    
    def isSolved(self, state: Tuple[int, ...]) -> bool:
        """
        Test whether state is a goal of the problem.
        The state must be provide as a tuple as this function is to be used by the problem solver.
        """
        x, y, package_states = state
        self._is_valid(state)
        try:
            if np.all(package_states) and (x == self.depot_position[0]) and (y == self.depot_position[1]):
                return True
            else:
                return False
        except:
            raise ValueError("Invalid state in goal test: ", state)
        
    def get_actions(self, state: Tuple[int, int, Tuple[bool, ...]]):
        """
        Get list of possibel actions in a state.
        """
        x, y, _ = state
        self._is_valid(state)

        # list of unsolved tasks
        actions = []
        if (x > 0) and (self.all_costs[y,x-1] > 0):
            actions.append("Links")
        if (x < self.grid_width - 1) and (self.all_costs[y,x+1] > 0):
            actions.append("Rechts")
        if (y > 0) and (self.all_costs[y-1,x] > 0):
            actions.append("Aufwaerts")
        if (y < self.grid_height - 1) and (self.all_costs[y+1,x] > 0):
            actions.append("Abwaerts")
        return actions

    def take_action(self, state: Tuple[int, ...], action: Tuple[int, int]) -> Tuple[Tuple[int, ...], float]:
        """ 
        Return state and cost for taking the given action in the given state.
        """
        x, y, package_states = state
        self._is_valid(state)
        assert isinstance(action, str)
        assert action in ["Links", "Rechts", "Aufwaerts", "Abwaerts"]

        if action == "Links":
            x = x - 1
        elif action == "Rechts":
            x = x + 1
        elif action == "Aufwaerts":
            y = y - 1
        else:
            y = y + 1      

        cost = self.all_costs[y][x]

        pos = (x,y)
        if pos in self.package_pos_to_id:
            pid = self.package_pos_to_id[pos]
            package_states = list(package_states)
            package_states[pid] = True
            package_states = tuple(package_states)

        new_state = (x, y, package_states)
        return new_state, cost

class Point(tuple[int, int]):
    __slots__ = ()

    def __new__(cls, x, y):
        return super().__new__(cls, (x, y))

    def __add__(self, point): 
        return Point(self.x + point.x, self.y + point.y)

    @property 
    def x(self) -> int: return self[0]
    @property 
    def y(self) -> int: return self[1]
    
class State(tuple):
    __slots__ = ()

    def __new__(cls, x: int, y: int, packages: tuple[bool, ...]):
        return super().__new__(cls, (x, y, packages))

    @property
    def position(self) -> Point: return Point(self[0], self[1])
    @property
    def packages(self) -> tuple[bool, ...]: return self[2]

class Action:
    L  = "Links"
    R  = "Rechts"
    U  = "Aufwaerts"
    D  = "Abwaerts"

    MOVE_COST = {
        L:  Point(-1, 0),
        R:  Point(1, 0),
        U:  Point(0, -1),
        D:  Point(0, 1),
    }

class SolverMode:
    A_STAR = "Astar-with-heuristic"
    GREEDY = "greedy"
    UCS    = "Astar-no-heuristic"
    ALL    = (A_STAR, GREEDY, UCS)

class MinHeap:
    def __init__(self, keyGenerator = lambda input: input, startValue = None):
        self._data = []
        self._counter = 0
        self.__keyGenerator = keyGenerator
        if startValue: self.add(startValue)

    def __len__(self) -> int:
        return len(self._data)

    def add(self, item):
        heapq.heappush(self._data, (self.__keyGenerator(item), self._counter, item))
        self._counter += 1

    # def peek(self) -> State:
    #     return self._data[0]
    
    def get(self) -> State:
        return heapq.heappop(self._data)[2]

class Heuristic:
    def __distanceBetween(self, p1 : Point, p2 : Point) -> int: return (abs(p1.x - p2.x) + abs(p1.y - p2.y))

    def __init__(self, problemInfo):
        problemInfo["packages"].sort(key = lambda p : p["id"]) # sorted just in case
        self.packages = [Point(*package["position"]) for package in problemInfo["packages"]]
        self.DEPOT    = Point(*problemInfo["parameters"]["depot_position"]) 

        # sorting packages by farthest-closest from the depot improves heuristic
        # TODO check if this is actually true
        self.packages.sort(key = lambda p : self.__distanceBetween(p, self.DEPOT))
        self.packages.reverse()
        self.bestCost = min(cost for cost in problemInfo["terrain_costs"].values() if cost > 0)

    def estimate(self, current : State):
        if not isinstance(current, State): current = State(*current) # cast to avoid grader problems
        distance = lambda p1, p2 : (abs(p1.x - p2.x) + abs(p1.y - p2.y)) # use L_1 manhattan distance (since diagonal moves aren't allowed)
        currentGoal = self.DEPOT if all(current.packages) else min( # determine current goal
            (package for package, collected in zip(self.packages, current.packages) if not collected),
            key = lambda package : self.__distanceBetween(current.position, package)
        )
        # distancesLeft = [
        #     self.__distanceBetween(current.position, package) for package, collected in zip(self.packages, current.packages) if not collected
        # ]

        
        # bestCost and shortest distance -> reliable
        # but can it be better?
        # small improvement: node -> end must be at least the distance node -> closest package + distance closest package -> end
        # in case there is only 1 package distance is correct, the cost scaling is optimistic
        # if goal is depot then  distance node -> depot + 0
        # if there are more than 1 package drastically underestimates (considers only  1 package)
        return self.bestCost * (self.__distanceBetween(current.position, currentGoal) + self.__distanceBetween(currentGoal, self.DEPOT))
        # return self.bestCost * (max(distancesLeft) if distancesLeft else 0 + self.__distanceBetween(current.position, self.DEPOT))

class Solver:
    def __init__(self):
        self.expansionCount = 0
    
    def saveSolution(self, endState, visited):
        """
        Backtrack a solution.
        """
        current = visited[endState]
        sequence, cost = [], current[0]

        while (current[2]):
            sequence.append(current[1])
            current = visited[current[2]]

        sequence.reverse()

        solution = {
            "action_sequence" : sequence,
            "n_expansions"    : self.expansionCount,
            "total_cost"      : cost
        }

        with open("solution.json", "w") as file:
            json.dump(solution, file, indent=2)

        return solution

    def solve(self, problem : Problem, mode : SolverMode, heuristic : Heuristic):
        # set up variables
        start = State(*problem.get_initial_state())
        visited = {start : (0.0, None, None, False)} # does the game start with 0 cost or with the cost of the square it starts on?
        if (orderingCriterion := { #! will throw a wrong error (INVALIDATES ASSIGNMENT) if accessed inapropriately
            SolverMode.GREEDY: lambda state: heuristic.estimate(state),
            SolverMode.UCS:    lambda state: visited.get(state)[0], # setdefault(state, (0, None))[0],
            SolverMode.A_STAR: lambda state: visited.get(state)[0] + heuristic.estimate(state) # setdefault(state, (0, None))[0] + heuristic.estimate(state),
        }.get(mode.__str__())) is None: raise ValueError("shouldn't be possible")
        frontier = MinHeap(orderingCriterion, start)
 
        # while there are states to explore
        while frontier:
            # retrieve state
            state = frontier.get()
            cost, move, parent, expanded = visited[state]

            # only continue if not processed before
            if expanded: continue
            visited[state] = (cost, move, parent, True)

            # check if this is the goal
            if (problem.isSolved(state)): return self.saveSolution(state, visited)
            
            # expand current state
            self.expansionCount += 1
            for direction in problem.get_actions(state):
                # evaluate consequences of performing action
                rawState, actionCost = problem.take_action(state, direction)
                totalCost = visited[state][0] + actionCost
                nextState = State(*rawState)
                # continue exploring only if new state is unexplored or an improvement
                if not nextState in visited or (totalCost < visited[nextState][0] and mode != SolverMode.GREEDY):
                    visited[nextState] = (totalCost, direction, state, False)
                    frontier.add(nextState)
        raise ValueError("I was not able to solve the problem, sorry :-( ")

def validate(solver, file):
    # all erorrs must be ValueError per spec
    if solver not in SolverMode.ALL:
        raise ValueError(f"invalid solver: '{solver}'. allowed: {', '.join(SolverMode.ALL)}")
    if not file.lower().endswith(".json"):
        raise ValueError(f"problem specification ({file}) must be a .json file")
    if not os.path.exists(file):
            raise ValueError(f"'{file}' does not exist")
    return solver, file

if __name__ == "__main__":
    # def jsonOnly(file):
    #     if file.lower().endswith(".json"):
    #         return file # all erorrs must be ValueError per spec
    #     raise ValueError(f"problem specification ({file}) must be a .json file type")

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
    solutionMode, file = validate(args.solver, args.filename)

    # load problem specification
    try: # all erorrs must be ValueError per spec
        with open(file, "r") as filePath: 
            problemInfo = json.load(filePath)
    except FileNotFoundError: 
        raise ValueError(f"File not found: {file}")
        
    # log inputs
    print("solving the following problem:")
    print(json.dumps(problemInfo, indent=3))
    print("using the following solver:", solutionMode)

    # attempt to solve
    print("result: ", json.dumps(Solver().solve(Problem(problemInfo), solutionMode, Heuristic(problemInfo)), indent=2))