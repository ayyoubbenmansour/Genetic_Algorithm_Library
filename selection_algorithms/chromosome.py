from selection_algorithms.config import Config
import random
from typing import Optional


class Chromosome:
    """Represents an individual solution in the genetic algorithm.
    
    Attributes:
        config: Configuration object
        genes: List of binary gene values (0 or 1)
        fitness: Transformed fitness value used for selection
        raw_fitness: Original fitness value from fitness function
        normalized_fitness: Normalized fitness for probability calculations
        cumulative_prob: Cumulative probability for roulette wheel selection
    """
    
    def __init__(self, config: Config, genes: Optional[list[int]] = None):
        self.config = config
        if genes is None:
            self.genes = [random.randint(0, 1) for _ in range(config.num_genes)]
        else:
            self.genes = genes.copy()
        self.fitness: float = 0.0
        self.raw_fitness: float = 0.0
        self.normalized_fitness: float = 0.0
        self.cumulative_prob: float = 0.0
    
    def mutate(self) -> None:
        """Randomly mutate genes based on mutation rate."""
        for i in range(len(self.genes)):
            if random.random() <= self.config.mutation_rate:
                self.genes[i] = self.flip_bit(self.genes[i])
    
    @staticmethod
    def flip_bit(value: int) -> int:
        """Flip a binary gene value (0 -> 1, 1 -> 0)."""
        return 1 - value
    
    def __repr__(self) -> str:
        return f"Chromosome(raw_fitness={self.raw_fitness:.4f}, num_genes={len(self.genes)})"
    
    def __str__(self) -> str:
        return f"Fitness: {self.raw_fitness:.4f}"
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Chromosome):
            return NotImplemented
        return self.genes == other.genes
    
    def __hash__(self) -> int:
        return hash(tuple(self.genes))
