# A Python Package for Ease-of-use Uncertainty Propagation

## Why this exists
This package is usefull for propogating variabels over a function by variabels that are genrated through monte carlo simulation. The package is neat for propegating the variabels with few inputs by the use of classes for defining their given distributions. Which make the package good for Uncertainty Propagation, their the number of sampels of propegated values and the seed for them can be choosen too. 
The packages class system makes it convient to add distribution yourself to propogate over.

## Installation
Clone this repository to a folder on your device with the `git clone <HTTPS link>` command in the terminal. Navagate to the folder containing the .toml file and activate the wanted enviroment that the package should be intalled to and install it by:
```bash
pip install -e .
```
The package is now available in the chosen enviroment

## Main API
The core theme of the code in the classes is that, they all can return a value with the sample function like defined in the class `RandomInput`, which takes as input a rng and self in the function "sample" and returns any value like this:
```python
def sample(self, rng : np.random.Generator) -> Any:
```
The basic classes are specified to follow the `RandomInput` class. The basic classes that can be imported are these:
- `Constant` for variabels that is always constant, so it returns the same value given in the atribute
- `Empirical` for variabels that can range from the values in a list given, and returns a value from the list randomly with equal probability
- `Model` for variabels whose distribution is defined by an output from a given callable function. The functions input and output should look like this `function(rng : np.random.Generator) -> Any`

Gaussian, Poisson and Uniform distributions which corospond to a special case of the model class. They are often used, therefore can they also be imported as one of the standard classes:
- `Normal` takes in a mean and std and makes the normal distribution with `rng.mean`
- `Poisson` takes in a mean and makes the poisson distribution with `rng.poisson`
- `Uniform` takes in a low and high boundary for the interval and makes the uniform distribution with `rng.uniform`

Other NumPy distributions can be defined as a function and used for model like this:

```python
def exponential(rng: np.random.Generator) -> float:
    return rng.exponential(10)

Model(exponential)
```
There the Numpy distribution of $\text{Exp}(x=10) is used

An other exampel of the use of model could be using a linear function with a normal distribution build in it like this, electively using the Normal class:
```python
def linear(rng : np.random.Generator, a : float = 1.5, b : float = 7.1) -> float:
    x = Normal(2.5, 0.3).sample(rng)
    y = a * x +b
    return y

Model(linear)
```
The core usefullnes of the package is the propogation function called `propagate`. The progation function is used for propogating variabels over a given function, chosen in arguments, using monte carlo semulation to generate numbers chosen by the seed used in arguments. Where the number of sampels propogated over the function is given as an argument in `propagate` The variabals' distributions are chosen by the use of the classes and are inserted as the input argument. A optional argument in `propagate` is giving a list of strings with the variabals' symbol, like this for example `["a", "b"]`. It can help making sure that the variabals is given in the right order as they should be inserted in the function they are propogated over. This argument called Parameters is purely for convience of reminding the user the right order, it does not do anything to help codewise.

`propagate` works overall by using a monte carlo simulation to make random genrated numbers by the use of the rng `numpy.random`. It uses the inpus from the classes to know how the numbers should be genrated for each variabel. After that it inserts the varibals with the same index in the function chosen to be propegated over and finds the function value from the varibals for each index. Witch  `propagate` gives in a list as output

## Minimal Example
Imagine we wanted to find the impulse of a moving train from it's mass and velocity. We have measured the mass of the train and modelled as a normal distribution with mean 30_000 kg and uncertainty 500 kg. The velocity of the train is measured to a approximately uniform distribution with lower boundary 27 m/s and higher boundary 28 m/s . We can then propogate the mean and uncertainty to a distribution of impulses with `propagate` like this:
```python
import numpy as np
import matplotlib.pyplot as plt

from OMG_my_own_pacage import propagate as pro, Normal, Uniform

#Defining the impuls as the function to be propogated over
def impuls(m : float, v : float) -> float: #kg * m/s
    p = m * v
    return p

#state the distributions for the variabels m and v in the same order as impuls() takes them 
# as arguments
Input = [Normal(30_000, 500), Uniform(27, 28)]


impulses = pro(Sampels = 10_000, Input = Input, function = impuls, Seed = 44531)

#Calulating the mean and std for the distribution of impulses
mean_impuls = np.mean(impulses)
uncertainty_impuls = np.std(impulses)

#Plotting the distribution of impulses
plt.hist(impulses, bins = 100)
plt.xlabel("impulse [kg * m/s]")
plt.ylabel("frequency")
plt.show()
```