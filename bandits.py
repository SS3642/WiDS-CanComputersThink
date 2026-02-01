"""Bandit arm used by 01_multi_armed_bandits.ipynb: Bandit(mean) and pullLever()."""
import random


class Bandit:
    """One arm of a k-armed bandit: each pull returns a reward drawn from N(mean, 1)."""

    def __init__(self, mean):
        self.mean = mean

    def pullLever(self):
        return random.gauss(self.mean, 1.0)
