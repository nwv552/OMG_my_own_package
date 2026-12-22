import numpy as np

class Normal:
    def __init__(self, mean : float, std : float)->None:
        self.mean = mean
        self.std = std

    def sample(self, rng : np.random.Generator)-> float:
        return rng.normal(self.mean, self.std)


# class Normal:
#     def __init__(self, mean : float, std : float)->None:
#         self.mean = mean
#         self.std = std

#     def sample(self, rng : np.random.Generator, N : int = N)-> float:
#         return rng.normal(self.mean, self.std, size = N)


class Poisson:
    def __init__(self, mean : float)->None:
        self.mean = mean

    def sample(self, rng : np.random.Generator)-> float:
        return rng.poisson(self.mean)

class Uniform:
    def __init__(self, low : float, high : float)->None:
        self.low = low
        self.high = high

    def sample(self, rng : np.random.Generator)-> float:
        return rng.uniform(self.low, self.high)
