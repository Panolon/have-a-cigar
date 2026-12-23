"""
Reinforcement learning for an agent to learn classic tic tac toe game.

The idea is the following: the agent at each state will choose
as a next move the stage with the highest probability of winning.
So, we will simulate multiple games in order to generate a probability of a state.

We assume we play always 1 (or x)
State: list with 0 and 1 and length 9
Game: a list of States
validate: funciton that checks for a winner given a State
"""
import numpy as np

# Every State is a list with 0, 1 or None
def validate(state:np.array):
    if 




s = np.array([[1,1,1], [0,0,0],[0,0,0]])
validate(s)



