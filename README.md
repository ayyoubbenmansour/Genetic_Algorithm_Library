# Genetic Algorithm Library in Python 3

## What is a Genetic Algorithm?

A Genetic Algorithm (GA) is an Artificial Intelligence algorithm designed to mimic the process of natural evolution. It is largely inspired by Darwin's theory of evolution and the concept of "survival of the fittest."

Genetic algorithms excel at solving optimization problems and provide one of the fastest convergence rates when parameters are properly configured.

The algorithm creates a random population of **N** individuals and iteratively evolves them according to the needs of the optimization problem through:
- **Selection**: Choosing the fittest individuals
- **Crossover**: Combining genetic information from parents
- **Mutation**: Introducing random variations
- **Elitism**: Preserving the best solutions

For a comprehensive introduction, check out this [article on Genetic Algorithms](https://towardsdatascience.com/introduction-to-genetic-algorithms-including-example-code-e396e98d8bf3).

---

## Installation

```bash
# Clone or download the project
cd genetic-algorithm-in-python-master

# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## Project Structure

```
genetic-algorithm/
├── images/                          # Example images
│   ├── cross.jpg
│   └── s.jpg
├── selection_algorithms/            # Main package
│   ├── __init__.py                  # Package initialization
│   ├── base.py                      # SelectionStrategy ABC
│   ├── chromosome.py                # Chromosome class
│   ├── config.py                    # Configuration dataclass
│   ├── genetic_algorithm.py         # Main GA engine
│   ├── roulette_wheel.py            # Roulette wheel selection
│   └── image_reconstruction.py      # Example application
├── requirements.txt                 # Project dependencies
├── .gitignore                       # Git ignore patterns
└── README.md                        # This file
```

### `selection_algorithms/config.py`
Configuration dataclass that defines the basis of the algorithm. These can be modified at startup or during runtime.

```python
@dataclass
class Config:
    num_genes: int = 400
    mutation_rate: float = 0.002
    population_size: int = 600
    ideal_fitness: float = 0.0
    elite_count: int = 20
    fitness_mode: str = "minimize"  # "minimize" or "maximize"
    crossover_rate: float = 0.95
    gene_type: str = "binary"
```

### `selection_algorithms/chromosome.py`
Represents an individual solution in the population.

**Key Methods:**
- `mutate()`: Randomly mutates genes based on `mutation_rate`
- `flip_bit(value)`: Flips a binary gene (0 → 1 or 1 → 0)

**Attributes:**
- `genes`: List of binary values representing the solution
- `fitness`: Transformed fitness value used for selection
- `raw_fitness`: Original fitness value from fitness function
- `normalized_fitness`: Normalized fitness for probability calculations
- `cumulative_prob`: Cumulative probability for roulette wheel selection

### `selection_algorithms/base.py`
Abstract base class for selection strategies. Makes it easy to implement new selection algorithms.

### `selection_algorithms/roulette_wheel.py`
Implements Roulette Wheel Selection for parent selection.

**Key Methods:**
- `select()`: Returns two different chromosomes based on their fitness probabilities

Fitter individuals have a higher probability of being selected for reproduction, ensuring better solutions propagate through generations.

### `selection_algorithms/genetic_algorithm.py`
The main evolution engine that orchestrates the genetic algorithm.

**Key Methods:**

```python
def crossover(parent1, parent2):
    """
    Performs single-point crossover between two parents.
    Returns two children based on crossover_rate.
    """
```

```python
def fix_negative_fitness(population):
    """
    Shifts all fitness values to positive if any are negative.
    This ensures proper probability calculations in selection.
    """
```

```python
def evolve(generations, fitness_func, callback=None):
    """
    Runs the genetic algorithm for the specified number of generations.
    
    Args:
        generations: Number of generations to evolve
        fitness_func: User-defined function to evaluate chromosomes
        callback: Optional callback function executed after each generation
    
    Returns:
        Best individual found during evolution
    """
```

---

## How to Use the Library

Using this library is straightforward. Check the `selection_algorithms/image_reconstruction.py` for a complete example.

### Basic Usage

**Step 1: Import Required Modules**

```python
from selection_algorithms.genetic_algorithm import GeneticAlgorithm
from selection_algorithms.config import Config
```

**Step 2: Define Your Fitness Function**

The fitness function evaluates how good a solution is. For minimization problems, return lower values for better solutions.

```python
def fitness_func(chromosome):
    # Calculate fitness based on chromosome.genes
    # chromosome.genes is a list of 0s and 1s
    fitness = 0
    
    # Your fitness calculation logic here
    # Example: count the number of 1s
    fitness = sum(chromosome.genes)
    
    return fitness
```

**Step 3: (Optional) Define a Callback**

This function is called after every generation. Useful for logging, visualization, or debugging.

```python
def on_generation(generation, best):
    """
    Called after each generation with the generation number 
    and the best individual found in that generation.
    """
    print(f"Generation {generation}: Best Fitness = {best.raw_fitness}")
```

**Step 4: Create the GeneticAlgorithm Object and Run Evolution**

```python
# Use default config
ga = GeneticAlgorithm()

# Or create custom config
config = Config(
    num_genes=200,
    population_size=1000,
    mutation_rate=0.01,
    fitness_mode="maximize"
)
ga = GeneticAlgorithm(config)

# Run evolution
best = ga.evolve(
    generations=300,             # Run for 300 generations
    fitness_func=fitness_func,   # Your fitness function
    callback=on_generation       # Optional: your callback
)

# Access the best solution found
print("Best solution:", best.genes)
print("Best fitness:", best.raw_fitness)
```

### Customizing Configuration

Access and modify the configuration:

```python
ga = GeneticAlgorithm()

# Modify configuration for your specific problem
ga.config.num_genes = 200              # Adjust to your problem size
ga.config.population_size = 1000       # Larger population for complex problems
ga.config.mutation_rate = 0.01         # Higher mutation for more exploration
ga.config.elite_count = 50             # Preserve more top solutions
ga.config.fitness_mode = "maximize"    # For maximization problems

# Run evolution
best = ga.evolve(500, fitness_func)
```

---

## Example: Image Reconstruction

The `selection_algorithms/image_reconstruction.py` example demonstrates the power of genetic algorithms.

**What it does:**
- Loads a 20×20 binary image
- Starts with random pixel patterns
- Evolves the pattern to match the target image
- Shows real-time visualization of the evolution

**To run the example:**

```bash
cd selection_algorithms
python3 image_reconstruction.py
```

The genetic algorithm will evolve random noise into the target image over 300 generations!

---

## API Summary

### Main Classes & Methods

| Class | Method | Description |
|-------|--------|-------------|
| `GeneticAlgorithm` | `evolve(generations, fitness_func, callback=None)` | Main evolution loop |
| `GeneticAlgorithm` | `crossover(parent1, parent2)` | Single-point crossover |
| `GeneticAlgorithm` | `fix_negative_fitness(population)` | Normalize negative fitness values |
| `RouletteWheel` | `select()` | Select two parents based on fitness |
| `Chromosome` | `mutate()` | Mutate genes based on mutation rate |
| `Chromosome` | `flip_bit(value)` | Flip a binary gene value |

### Configuration Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `num_genes` | int | 400 | Number of genes per chromosome |
| `mutation_rate` | float | 0.002 | Probability of gene mutation |
| `population_size` | int | 600 | Population size |
| `ideal_fitness` | float | 0.0 | Target fitness for early stopping |
| `elite_count` | int | 20 | Number of elites to preserve |
| `fitness_mode` | str | "minimize" | "minimize" or "maximize" |
| `crossover_rate` | float | 0.95 | Crossover probability |
| `gene_type` | str | "binary" | Gene type (only binary supported) |

---

## Features

- ✅ **Type-Safe**: Comprehensive type hints throughout
- ✅ **Validated Config**: Dataclass with automatic validation
- ✅ **Extensible**: Abstract base class for selection strategies
- ✅ **Optimized**: Set-based deduplication for better performance
- ✅ **Professional**: Clean code with magic methods (`__repr__`, `__hash__`)
- ✅ **Well-Documented**: Comprehensive docstrings
- ✅ **Python 3.x**: Modern Python with dataclasses and type hints

---

## Fitness Modes

- **Minimize**: Lower fitness values are better (e.g., error minimization)
  - Set `fitness_mode = "minimize"`
  - The algorithm internally inverts fitness values for selection

- **Maximize**: Higher fitness values are better (e.g., reward maximization)
  - Set `fitness_mode = "maximize"`
  - Fitness values are used directly for selection

---

## How the Algorithm Works

1. **Initialization**: Create a random population of chromosomes
2. **For each generation**:
   - Evaluate fitness for all individuals using your fitness function
   - Create Roulette Wheel based on fitness probabilities
   - Select parents and perform crossover to create offspring
   - Apply mutation to offspring
   - Preserve elite individuals (best solutions)
   - Replace old population with new generation
3. **Termination**: Return the best individual found

The algorithm stops early if `ideal_fitness` is reached, otherwise runs for the specified number of generations.

---

## Requirements

- Python 3.x
- numpy>=2.0.0
- opencv-python>=4.0.0 (for examples)

Install with:
```bash
pip install -r requirements.txt
```

---

## Contributing

Contributions, issues, and feature requests are welcome! Feel free to improve the library or add new selection algorithms.

---

## License

This project is open source and available for educational and research purposes.

---

## Author

Created to provide an easy-to-use, well-documented Genetic Algorithm library for Python 3 with minimal dependencies and a clean, Pythonic API.
