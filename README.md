# Can Computers Think? Reinforcement learning, from bandits to the 15-puzzle

My Winter in Data Science (WiDS) 2025-26 project at IIT Bombay: four weeks of reinforcement learning, from the exploration problem in multi-armed bandits to a Q-learning agent for the 15-puzzle. References: Sutton and Barto, *Reinforcement Learning: An Introduction* (2nd ed.), and Morales, *Grokking Deep Reinforcement Learning*.

A full write-up of what each part does, how it works and what the results mean is in [`report/WiDS_RL_Project_Report.pdf`](report/WiDS_RL_Project_Report.pdf).

| Notebook | Topic | Main result |
|---|---|---|
| [`01_multi_armed_bandits.ipynb`](01_multi_armed_bandits.ipynb) | Greedy, epsilon-greedy, optimistic initial values, UCB on a 10-armed bandit (300 runs per curve) | Small epsilon beats greedy; UCB is best on average reward |
| [`02_mdp_modelling.ipynb`](02_mdp_modelling.ipynb) | Bandit Walk, Slippery Walk Five and Frozen Lake written as MDP dictionaries | Frozen Lake matches Gymnasium's `FrozenLake-v1` on every transition |
| [`03_dynamic_programming.ipynb`](03_dynamic_programming.ipynb) | Policy iteration (Jack's Car Rental) and value iteration (Gambler's Problem) | Reproduces Figures 4.2 and 4.3 of Sutton and Barto |
| [`04_15_puzzle_q_learning.ipynb`](04_15_puzzle_q_learning.ipynb) | Tabular Q-learning with a curriculum on the 15-puzzle, checked against A* | Solves about 98% of 10-move scrambles in near-optimal moves |

## Run it

```bash
pip install -r requirements.txt
jupyter notebook
```

Run the notebooks top to bottom. Notebook 03 takes one to two minutes (policy iteration over 441 states); the others take under a minute. Figures are saved to `figures/`.
