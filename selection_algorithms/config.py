from dataclasses import dataclass


@dataclass
class Config:
    """Configuration for the Genetic Algorithm.
    
    Attributes:
        num_genes: Number of genes per chromosome
        mutation_rate: Probability of gene mutation (0.0 to 1.0)
        population_size: Size of the population
        ideal_fitness: Target fitness value for early termination
        elite_count: Number of top individuals to preserve each generation
        fitness_mode: Either 'minimize' or 'maximize'
        crossover_rate: Probability of crossover occurring (0.0 to 1.0)
        gene_type: Type of genes (currently only 'binary' supported)
    """
    num_genes: int = 400
    mutation_rate: float = 0.002
    population_size: int = 600
    ideal_fitness: float = 0.0
    elite_count: int = 20
    fitness_mode: str = "minimize"
    crossover_rate: float = 0.95
    gene_type: str = "binary"
    
    def __post_init__(self):
        """Validate configuration values."""
        if self.num_genes <= 0:
            raise ValueError("num_genes must be positive")
        if not 0 <= self.mutation_rate <= 1:
            raise ValueError("mutation_rate must be between 0 and 1")
        if self.population_size <= 0:
            raise ValueError("population_size must be positive")
        if self.elite_count < 0:
            raise ValueError("elite_count must be non-negative")
        if self.elite_count >= self.population_size:
            raise ValueError("elite_count must be less than population_size")
        if not 0 <= self.crossover_rate <= 1:
            raise ValueError("crossover_rate must be between 0 and 1")
        if self.fitness_mode not in ("minimize", "maximize"):
            raise ValueError("fitness_mode must be 'minimize' or 'maximize'")