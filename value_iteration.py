from typing import Dict, Optional
from agents import Agent
from environment import Environment
from mdp import MarkovDecisionProcess, S, A
import json
from helpers.utils import NotImplemented

# This is a class for a generic Value Iteration agent
class ValueIterationAgent(Agent[S, A]):
    mdp: MarkovDecisionProcess[S, A] # The MDP used by this agent for training 
    utilities: Dict[S, float] # The computed utilities
                                # The key is the string representation of the state and the value is the utility
    discount_factor: float # The discount factor (gamma)

    def __init__(self, mdp: MarkovDecisionProcess[S, A], discount_factor: float = 0.99) -> None:
        super().__init__()
        self.mdp = mdp
        self.utilities = {state:0 for state in self.mdp.get_states()} # We initialize all the utilities to be 0
        self.discount_factor = discount_factor
    
    # Given a state, compute its utility using the bellman equation
    # if the state is terminal, return 0
    def compute_bellman(self, state: S) -> float:
        #TODO: Complete this function
        # If the state is terminal, its utility is 0 by definition for this assignment
        if self.mdp.is_terminal(state):
            return 0.0

        # For each possible action, compute the expected utility using the Bellman equation:
        # U(s) = max_a sum_{s'} P(s'|s,a) [ R(s,a,s') + gamma * U(s') ]
        best_utility = None
        for action in self.mdp.get_actions(state):
            expected_utility = 0.0
            for next_state, prob in self.mdp.get_successor(state, action).items():
                reward = self.mdp.get_reward(state, action, next_state)
                expected_utility += prob * (reward + self.discount_factor * self.utilities[next_state])
            if (best_utility is None) or (expected_utility > best_utility):
                best_utility = expected_utility

        # If no actions are available (shouldn't happen in provided MDPs), default to 0
        return 0.0 if best_utility is None else best_utility
    
    # Applies a single utility update
    # then returns True if the utilities has converged (the maximum utility change is less or equal the tolerance)
    # and False otherwise
    def update(self, tolerance: float = 0) -> bool:
        #TODO: Complete this function
        # Perform a synchronous update for all states based on current utilities
        new_utilities: Dict[S, float] = {}
        max_change = 0.0
        for state in self.mdp.get_states():
            new_u = self.compute_bellman(state)
            new_utilities[state] = new_u
            change = abs(new_u - self.utilities[state])
            if change > max_change:
                max_change = change

        # Commit the update
        self.utilities = new_utilities
        # Converged if the largest change is within tolerance
        return max_change <= tolerance

    # This function applies value iteration starting from the current utilities stored in the agent and stores the new utilities in the agent
    # NOTE: this function does incremental update and does not clear the utilities to 0 before running
    # In other words, calling train(M) followed by train(N) is equivalent to just calling train(N+M)
    def train(self, iterations: Optional[int] = None, tolerance: float = 0) -> int:
        #TODO: Complete this function to apply value iteration for the given number of iterations
        # If iterations is None, iterate until convergence; otherwise, do up to the requested iterations
        count = 0
        if iterations is None:
            # Iterate until convergence condition is met
            while True:
                count += 1
                converged = self.update(tolerance)
                if converged:
                    break
            return count
        else:
            for _ in range(iterations):
                count += 1
                converged = self.update(tolerance)
                if converged:
                    break
            return count
    
    # Given an environment and a state, return the best action as guided by the learned utilities and the MDP
    # If the state is terminal, return None
    def act(self, env: Environment[S, A], state: S) -> A:
        #TODO: Complete this function
        # If terminal, there is no action to take
        if self.mdp.is_terminal(state):
            return None  # type: ignore

        # Select the action that maximizes the Bellman backup using the learned utilities.
        # If there is a tie, select the first action in the list returned by mdp.get_actions(state)
        best_action: Optional[A] = None
        best_value: Optional[float] = None
        actions = self.mdp.get_actions(state)
        for action in actions:
            value = 0.0
            for next_state, prob in self.mdp.get_successor(state, action).items():
                reward = self.mdp.get_reward(state, action, next_state)
                value += prob * (reward + self.discount_factor * self.utilities[next_state])
            if (best_value is None) or (value > best_value):
                best_value = value
                best_action = action

        return best_action  # type: ignore
    
    # Save the utilities to a json file
    def save(self, env: Environment[S, A], file_path: str):
        with open(file_path, 'w') as f:
            utilities = {self.mdp.format_state(state): value for state, value in self.utilities.items()}
            json.dump(utilities, f, indent=2, sort_keys=True)
    
    # loads the utilities from a json file
    def load(self, env: Environment[S, A], file_path: str):
        with open(file_path, 'r') as f:
            utilities = json.load(f)
            self.utilities = {self.mdp.parse_state(state): value for state, value in utilities.items()}
