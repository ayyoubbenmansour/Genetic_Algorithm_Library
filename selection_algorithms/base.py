from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from chromosome import Chromosome


class SelectionStrategy(ABC):
    """Abstract base class for selection algorithms.
    
    All selection algorithms must implement the select() method
    which returns two parent chromosomes for reproduction.
    """
    
    @abstractmethod
    def select(self) -> tuple['Chromosome', 'Chromosome']:
        """Select two parent chromosomes from the population.
        
        Returns:
            A tuple of two Chromosome objects selected for reproduction.
            The two chromosomes should be different.
        """
        pass
