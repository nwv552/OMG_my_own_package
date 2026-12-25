import numpy as np

class Normal:
    '''
    Atributes
        mean: The value for the mean of the normal distribution
        std: The value of the std of the mean in the normal distribution

    Metheods
        sample: A function that takes a rng, mean and std as argumetns and returns a value from the normal distribution
    '''
    def __init__(self, mean : float, std : float)->None:
        self.mean = mean
        self.std = std

    def sample(self, rng : np.random.Generator)-> float:
        '''The function takes a rng, the mean and the std as arguments and returns a value genrated from the rng as a normal distribution with mean as mean and std as std'''
        return rng.normal(self.mean, self.std)


class Poisson:
    '''
    Atributes
        lam: The mean of the poisson distribution
    
    Metheods
        sample: A function that takes a rng and lam and returns a value from the poisson distribution   
    '''
    def __init__(self, lam : float)->None:
        self.lam = lam

    def sample(self, rng : np.random.Generator)-> int:
        '''The function takes a rng and the lam as arguments and returns a value genrated from the rng as a poisson distribution with mean as lam'''
        return rng.poisson(self.lam)


class Uniform:
    '''
    Atributes
        low: The lower boundary of the uniform distribution
        high: The upper boundary of the uniform distribution
    
    Metheods
        sample: A function that takes a rng, low and high as argumetns and returns a value from the uniform distribution
    '''
    def __init__(self, low : float, high : float)->None:
        self.low = low
        self.high = high

    def sample(self, rng : np.random.Generator)-> float:
        '''The function takes a rng, low and the high as arguments and returns a value genrated from the rng as a uniform distribution with lower boundary as low and upper boundary as high'''
        return rng.uniform(self.low, self.high)
