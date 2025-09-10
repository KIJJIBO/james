from collections import deque


class MazeSolver:
    def __init__(self, maze):
        self.maze = maze
        self.rows = len(maze)
        self.cols = len(maze[0])
        self.start = None
        self.goal = None

        # Find start and goal positions
        for i in range(self.rows):
            for j in range(self.cols):
                if self.maze[i][j] == 'S':
                    self.start = (i, j)
                elif self.maze[i][j] == 'G':
                    self.goal = (i, j)

        if self.start is None or self.goal is None:
            raise ValueError("Maze must have a start (S) and goal (G)")

    def get_possible_actions(self, state):
        """Return possible actions from a given cell"""
        i, j = state
        actions = []

        # Check up, down, left, right
        if i > 0 and self.maze[i - 1][j] != '#':  # Up
            actions.append('up')
        if i < self.rows - 1 and self.maze[i + 1][j] != '#':  # Down
            actions.append('down')
        if j > 0 and self.maze[i][j - 1] != '#':  # Left
            actions.append('left')
        if j < self.cols - 1 and self.maze[i][j + 1] != '#':  # Right
            actions.append('right')

        return actions

    def get_next_state(self, state, action):
        """Get the next state given current state and action"""
        i, j = state

        if action == 'up':
            return (i - 1, j)
        elif action == 'down':
            return (i + 1, j)
        elif action == 'left':
            return (i, j - 1)
        elif action == 'right':
            return (i, j + 1)

    def solve_bfs(self):
        """Solve the maze using BFS"""
        queue = deque([self.start])
        visited = {self.start: None}  # state: parent_state

        while queue:
            current = queue.popleft()

            if current == self.goal:
                # Reconstruct path
                path = []
                while current != self.start:
                    path.append(current)
                    current = visited[current]
                path.append(self.start)
                path.reverse()
                return path

            for action in self.get_possible_actions(current):
                next_state = self.get_next_state(current, action)
                if next_state not in visited:
                    visited[next_state] = current
                    queue.append(next_state)

        return None  # No path found

    def print_solution(self):
        """Print the maze with solution path"""
        path = self.solve_bfs()
        if not path:
            print("No solution found!")
            return

        # Create a copy of the maze for visualization
        maze_copy = [row[:] for row in self.maze]
        for state in path[1:-1]:  # Exclude start and goal
            i, j = state
            maze_copy[i][j] = '*'

        print("Maze with solution path:")
        for row in maze_copy:
            print(' '.join(row))
        print(f"\nSolution path: {path}")


# Example 5x5 maze
# 'S' = Start, 'G' = Goal, '#' = Wall, '.' = Empty cell
maze_5x5 = [
    ['S', '.', '.', '.', '#'],
    ['#', '#', '.', '#', '.'],
    ['.', '.', '.', '#', '.'],
    ['.', '#', '.', '.', '.'],
    ['.', '.', '#', 'G', '.']
]

# Solve the maze
print("MAZE PROBLEM SOLUTION")
print("\n")
solver = MazeSolver(maze_5x5)
print("a) Start state:", solver.start)
print("b) Goal state:", solver.goal)
print("c) Possible actions from each cell:")
for i in range(solver.rows):
    for j in range(solver.cols):
        if solver.maze[i][j] != '#':  # Don't check actions for walls
            print(f"  Cell ({i},{j}): {solver.get_possible_actions((i, j))}")

print("\nd) Solution using BFS:")
solver.print_solution()


class AmbulanceDispatchSystem:
    def __init__(self, city_map, hospitals, ambulance_locations):
        """
        Initialize the ambulance dispatch system

        Parameters:
        city_map: 2D array representing the city with traffic conditions
        hospitals: List of hospital locations [(row1, col1), (row2, col2), ...]
        ambulance_locations: List of ambulance locations [(row1, col1), (row2, col2), ...]
        """
        self.city_map = city_map
        self.rows = len(city_map)
        self.cols = len(city_map[0])
        self.hospitals = hospitals
        self.ambulance_locations = ambulance_locations

    def get_state_space(self):
        """
        Define the state space for the ambulance dispatch problem
        State: (emergency_location, available_ambulance_locations, hospital_locations)
        """
        # For simplicity, we'll consider a reduced state space
        # In practice, this would be more complex with multiple emergencies and ambulances
        return "State space includes all possible emergency locations, " \
               "ambulance positions, and hospital locations"

    def get_actions(self, state):
        """
        Define possible actions from a given state
        Actions: Dispatch an ambulance to the emergency, choose which hospital to go to
        """
        emergency_loc, ambulance_locs, hospital_locs = state
        actions = []

        # For each ambulance, create an action to dispatch it to the emergency
        for i, ambulance_loc in enumerate(ambulance_locs):
            actions.append(f"Dispatch ambulance {i} from {ambulance_loc} to {emergency_loc}")

        return actions

    def get_goal_test(self, emergency_location):
        """
        Define the goal test
        Goal: Ambulance reaches emergency, patient is transported to hospital
        """
        return f"Goal: Patient from {emergency_location} is delivered to a hospital"

    def get_path_cost(self, path):
        """
        Calculate the path cost
        Cost: Time to reach emergency + time to reach hospital
        """
        total_cost = 0
        for step in path:
            # Cost based on traffic conditions in the city map
            # In a real implementation, this would calculate actual time/distance
            total_cost += 1  # Simplified cost

        return total_cost

    def suggest_search_strategy(self):
        """
        Suggest a suitable search strategy for ambulance dispatch
        """
        strategy = "A* Search Algorithm"
        justification = """
        Justification:
        1. Ambulance dispatch requires finding the optimal path quickly
        2. A* is complete and optimal with an admissible heuristic
        3. We can use Manhattan distance or actual road distances as heuristics
        4. Time is critical in emergencies, so an informed search is preferable to blind search
        5. We need to consider traffic conditions, which can be incorporated into the cost function
        """
        return strategy, justification

    def find_optimal_ambulance(self, emergency_location):
        """
        Find the optimal ambulance to dispatch to an emergency
        Uses A* search to find the closest ambulance
        """
        best_ambulance = None
        min_cost = float('inf')
        best_path = None

        for i, ambulance_loc in enumerate(self.ambulance_locations):
            # Find path from ambulance to emergency (simplified)
            path = self.a_star_search(ambulance_loc, emergency_location)
            cost = self.get_path_cost(path)

            if cost < min_cost:
                min_cost = cost
                best_ambulance = i
                best_path = path

        return best_ambulance, best_path, min_cost

    def a_star_search(self, start, goal):
        """
        Simplified A* search implementation
        In a real system, this would consider actual road networks and traffic
        """
        # This is a placeholder implementation
        # Real implementation would use a proper graph search with heuristics
        return [start, goal]  # Simplified path


# Example usage for ambulance dispatch system
print("\n" )
print("AMBULANCE DISPATCH SYSTEM DESIGN")
print("\n")

# Example city map (simplified)
# Values could represent traffic conditions (higher = more traffic)
city_map = [
    [1, 2, 1, 3, 2],
    [2, 1, 2, 1, 3],
    [1, 3, 2, 1, 2],
    [2, 1, 3, 2, 1],
    [1, 2, 1, 3, 2]
]

hospitals = [(0, 0), (4, 4)]  # Hospital locations
ambulance_locations = [(1, 1), (3, 3)]  # Ambulance locations

dispatch_system = AmbulanceDispatchSystem(city_map, hospitals, ambulance_locations)

print("State space:", dispatch_system.get_state_space())
print()

# Example state
example_state = ((2, 2), ambulance_locations, hospitals)
print("Example actions from state", example_state, ":")
for action in dispatch_system.get_actions(example_state):
    print(" -", action)
print()

print("Goal test for emergency at (2,2):", dispatch_system.get_goal_test((2, 2)))
print()

strategy, justification = dispatch_system.suggest_search_strategy()
print("Suggested search strategy:", strategy)
print(justification)
print()

# Example emergency
emergency = (2, 2)
ambulance_idx, path, cost = dispatch_system.find_optimal_ambulance(emergency)
print(f"For emergency at {emergency}, dispatch ambulance {ambulance_idx}")
print(f"Path: {path}")
print(f"Estimated cost: {cost}")