from algorithms.bfs import bfs
from algorithms.ucs import ucs
from algorithms.a_star import a_star
from algorithms.local_search import hill_climbing_replan

class Agent:
    def __init__(self, world_state):
        self.world_state = world_state
        self.current_location = None
        self.accumulated_points = 0

    def set_position(self, current_location):
        self.current_location = current_location

    def move():
        # This is a placeholder for actual movement logic
        # For now, let's just move randomly
        available_paths = self.world_state.get_possible_moves(self.current_location)
        if available_paths:
            next_location = random.choice(available_paths)
            self.current_location = next_location
            self.accumulated_points += self.world_state.get_cost(next_location)
            return next_location
        return None

    def get_score(self):
        return self.accumulated_points

    def set_algorithm(self, algorithm_name):
        """
        Sets the pathfinding algorithm to use.

        Args:
            algorithm_name (str): The name of the algorithm ('bfs', 'ucs', 'a_star', 'local_search').
        """
        if algorithm_name == 'bfs':
            self.algorithm = bfs
        elif algorithm_name == 'ucs':
            self.algorithm = ucs
        elif algorithm_name == 'a_star':
            self.algorithm = a_star
        elif algorithm_name == 'local_search':
            self.algorithm = hill_climbing_replan
        else:
            raise ValueError(f"Unknown algorithm: {algorithm_name}")

    def find_path(self, current_time_step=0):
        """
        Finds a path from start to goal using the selected algorithm.

        Returns:
            The result from the pathfinding algorithm, which is typically
            (path, nodes_expanded, cost).
        """
        if not self.algorithm:
            raise Exception("Algorithm not set. Call set_algorithm() first.")
        
        return self.algorithm(self.environment, self.environment.start_pos, self.environment.goal_pos, current_time_step)
