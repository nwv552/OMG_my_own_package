from typing import Any
import numpy as np
from collections.abc import Callable

class RandomInput:
    '''Basic class for representing random variables'''
    def sample(self, rng : np.random.Generator) -> Any:
        ...

#Constant
class Constant(RandomInput):

    def __init__(self, constant : Any) ->None:
        self.constant = constant

    def sample(self, rng : np.random.Generator) -> Any:
        return self.constant

#Empirical

class Empirical(RandomInput):
    def __init__(self, empirical : list[Any]) -> None:
        self.empirical = empirical

    def sample(self, rng : np.random.Generator) -> Any:
        return rng.choice(self.empirical)

#Model

class Model(RandomInput):

    def __init__(self, model : Callable[[np.random.Generator], any]) -> None:
        self.model = model

    def sample(self, rng : np.random.Generator) -> Any:
        return self.model(rng)