"""Selection algorithms for genetic algorithms.

This package contains various selection strategies for choosing parents
in genetic algorithms.
"""

from selection_algorithms.base import SelectionStrategy
from selection_algorithms.roulette_wheel import RouletteWheel

__all__ = ['SelectionStrategy', 'RouletteWheel']
