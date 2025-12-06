import random
import copy
from typing import Callable, Optional

from selection_algorithms.chromosome import Chromosome
from selection_algorithms.config import Config
from selection_algorithms.base import SelectionStrategy
from selection_algorithms.roulette_wheel import RouletteWheel


class GeneticAlgorithm:
    """Main genetic algorithm engine.
    
    Orchestrates the evolution process including selection, crossover,
    mutation, and elite preservation.
    
    Attributes:
        config: Configuration object
        generation: Current generation number
        seen_genes: Set of gene sequences seen in current generation
    """
    
    def __init__(self, config: Optional[Config] = None):
        """Initialize the genetic algorithm.
        
        Args:
            config: Configuration object. If None, uses default Config.
        """
        self.config = config if config is not None else Config()
        self.generation: int = 0
        self.seen_genes: set[tuple[int, ...]] = set()
    
    def crossover(self, parent1: Chromosome, parent2: Chromosome) -> tuple[Chromosome, Chromosome]:
        """Perform single-point crossover between two parents.
        
        Args:
            parent1: First parent chromosome
            parent2: Second parent chromosome
            
        Returns:
            Tuple of two child chromosomes
        """
        # Randomly create a crossover point
        point = random.randint(1, len(parent1.genes) - 1)

        # Prepare child genes
        child1_genes = parent1.genes[:point] + parent2.genes[point:]
        child2_genes = parent2.genes[:point] + parent1.genes[point:]

        child1 = Chromosome(self.config)
        child2 = Chromosome(self.config)

        # Apply crossover with probability
        if random.random() <= self.config.crossover_rate:
            child1.genes = child1_genes
        else:
            child1.genes = parent1.genes.copy()
        
        if random.random() <= self.config.crossover_rate:
            child2.genes = child2_genes
        else:
            child2.genes = parent2.genes.copy()

        return child1, child2
    
    def fix_negative_fitness(self, population: list[Chromosome]) -> None:
        """Shift all fitness values to positive if any are negative.
        
        This ensures proper probability calculations in selection algorithms.
        
        Args:
            population: List of chromosomes
        """
        min_fitness = min(chromosome.fitness for chromosome in population)

        # Origin shift only if fitnesses are negative
        if min_fitness >= 0:
            return
        
        for chromosome in population:
            chromosome.fitness += abs(min_fitness)
    
    def evolve(
        self,
        generations: int,
        fitness_func: Callable[[Chromosome], float],
        callback: Optional[Callable[[int, Chromosome], None]] = None,
        selector: Optional[SelectionStrategy] = None
    ) -> Chromosome:
        """Run the genetic algorithm for specified number of generations.
        
        Args:
            generations: Number of generations to evolve
            fitness_func: Function that takes a Chromosome and returns its fitness value
            callback: Optional callback function called after each generation.
                     Receives (generation_number, best_individual)
            selector: Optional selection strategy. If None, uses RouletteWheel.
            
        Returns:
            Best individual found during evolution
            
        Raises:
            ValueError: If generations <= 0
            TypeError: If fitness_func is not callable
        """
        # Validation
        if generations <= 0:
            raise ValueError("generations must be positive")
        if not callable(fitness_func):
            raise TypeError("fitness_func must be callable")
        
        # Initialize population
        population = [Chromosome(self.config) for _ in range(self.config.population_size)]
        best = Chromosome(self.config)
        best.fitness = float('-inf')

        for gen in range(generations):
            print(f"Running for Generation {self.generation}")
            
            # Reset seen genes for this generation
            self.seen_genes = set()

            # Evaluate fitness for all individuals
            for chromosome in population:
                fitness_value = fitness_func(chromosome)
                chromosome.raw_fitness = fitness_value

                # Transform fitness based on optimization mode
                if self.config.fitness_mode == 'minimize':
                    fitness_value *= -1
                chromosome.fitness = fitness_value
            
            # Origin shift if needed
            self.fix_negative_fitness(population)

            # Create selector if not provided
            current_selector = selector if selector else RouletteWheel(population, self.config)
            if selector is None:
                # Update selector with current population
                current_selector = RouletteWheel(population, self.config)
            
            next_gen: list[Chromosome] = []

            # Create next generation through selection and reproduction
            for _ in range(self.config.population_size // 2):
                # Select parents
                parent1, parent2 = current_selector.select()

                # Crossover
                child1, child2 = self.crossover(parent1, parent2)
                
                # Mutate
                child1.mutate()
                child2.mutate()

                # Add to next generation if unique
                genes_tuple1 = tuple(child1.genes)
                if genes_tuple1 not in self.seen_genes:
                    next_gen.append(child1)
                    self.seen_genes.add(genes_tuple1)

                genes_tuple2 = tuple(child2.genes)
                if genes_tuple2 not in self.seen_genes:
                    next_gen.append(child2)
                    self.seen_genes.add(genes_tuple2)
            
            # Sort by fitness and preserve elites
            population.sort(key=lambda x: x.fitness, reverse=True)
            
            # Save best individual
            best = copy.deepcopy(population[0])
            
            # Check for early termination
            if best.raw_fitness == self.config.ideal_fitness:
                return best
            
            # Elite preservation
            for i in range(self.config.elite_count):
                genes_tuple = tuple(population[i].genes)
                if genes_tuple not in self.seen_genes and len(next_gen) > i:
                    next_gen[len(next_gen) - i - 1] = copy.deepcopy(population[i])
            
            # Execute callback
            if callback is not None:
                callback(self.generation, population[0])

            self.generation += 1
            print(f"best {population[0].raw_fitness}")
            
            population = next_gen
            
        return best
    
    def __repr__(self) -> str:
        return f"GeneticAlgorithm(generation={self.generation}, population_size={self.config.population_size})"


# Backward compatibility alias
GeneticUtility = GeneticAlgorithm
