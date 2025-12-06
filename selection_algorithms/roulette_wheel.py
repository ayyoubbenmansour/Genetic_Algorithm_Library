from selection_algorithms.chromosome import Chromosome
from selection_algorithms.config import Config
from selection_algorithms.base import SelectionStrategy
import random
from typing import Optional


class RouletteWheel(SelectionStrategy):
    """Roulette Wheel selection algorithm.
    
    Selects individuals based on their fitness proportionally.
    Higher fitness individuals have a higher probability of selection.
    
    Attributes:
        chromosomes: List of chromosomes in the current population
        config: Configuration object
        total_fitness: Sum of all fitness values
    """
    
    def __init__(self, chromosomes: list[Chromosome], config: Config):
        self.chromosomes = chromosomes
        self.config = config
        self.total_fitness: float = 0.0
        self.setup()
    
    def select(self) -> tuple[Chromosome, Chromosome]:
        """Select two different chromosomes using roulette wheel selection.
        
        Returns:
            Tuple of two different Chromosome objects
        """
        # Select first chromosome
        chromosome1 = self._select_one()
        
        # Select second chromosome (must be different)
        chromosome2 = self._select_one()
        while chromosome2.genes == chromosome1.genes:
            chromosome2 = self._select_one()
        
        return chromosome1, chromosome2
    
    def _select_one(self) -> Chromosome:
        """Select a single chromosome using roulette wheel.
        
        Returns:
            A new Chromosome object with copied genes
        """
        random_value = random.random()
        for chromosome in self.chromosomes:
            if random_value <= chromosome.cumulative_prob:
                # Create new chromosome with same genes
                return Chromosome(self.config, genes=chromosome.genes)
        
        # Fallback (shouldn't happen with proper probabilities)
        return Chromosome(self.config, genes=self.chromosomes[-1].genes)
    
    def setup(self) -> None:
        """Calculate cumulative probabilities for roulette wheel selection."""
        self.calculate_total_fitness()
        self.normalize_fitness()
        
        current_sum = 0.0
        for chromosome in self.chromosomes:
            current_sum += chromosome.normalized_fitness
            chromosome.cumulative_prob = current_sum
    
    def calculate_total_fitness(self) -> None:
        """Calculate the sum of all fitness values."""
        self.total_fitness = sum(chromosome.fitness for chromosome in self.chromosomes)
    
    def normalize_fitness(self) -> None:
        """Normalize fitness values to probabilities (0.0 to 1.0)."""
        if self.total_fitness == 0:
            # Equal probability if all fitnesses are 0
            equal_prob = 1.0 / len(self.chromosomes)
            for chromosome in self.chromosomes:
                chromosome.normalized_fitness = equal_prob
        else:
            for chromosome in self.chromosomes:
                chromosome.normalized_fitness = chromosome.fitness / self.total_fitness
