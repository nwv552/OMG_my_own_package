from typing import Any
import numpy as np
from collections.abc import Callable

class RandomInput:
    '''Basic class for representing random variables'''
    def sample(self, rng : np.random.Generator) -> Any:
        ...

#Constant
class Constant(RandomInput):
    '''
    Atributes
        Constant: A value that is choosen as a constant, the choosen value is the one being genrated
    
    Metheods
        sample: A function that returns the constant and has rng as a argument
    '''
    def __init__(self, constant : Any) ->None:
        self.constant = constant

    def sample(self, rng : np.random.Generator) -> Any:
        '''The function takes a rng as a input and returns the constant'''
        return self.constant

#Empirical

class Empirical(RandomInput):
    '''
    Atributes
        empirical: A list of values, from the list a value can be choosen with a rng

    Metheods
        sample: A function that uses the list from empirical with an rng as argument and returns one of the values from the list randomly
    '''
    def __init__(self, empirical : list[Any]) -> None:
        self.empirical = empirical

    def sample(self, rng : np.random.Generator) -> Any:
        '''The function has rng as input, then uses the list from empirical and returns one of the values from the list by the use of a rng with a .choice'''
        return rng.choice(self.empirical)

#Model

class Model(RandomInput):
    '''
    Atributes
        model: A function that has an rng as an input and returns a value
    
    Metheods
        sample: A function that uses the function defined and a rng as an input and returns the defined function with the rng inserted in the argument of the defined function
    '''
    def __init__(self, model : Callable[[np.random.Generator], any]) -> None:
        self.model = model

    def sample(self, rng : np.random.Generator) -> Any:
        '''The function takes a rng as argument, uses the defined function and returns the defined function with the rng inserted in the argument of the defined function'''
        return self.model(rng)