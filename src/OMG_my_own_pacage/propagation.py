import numpy as np
from collections.abc import Callable
from OMG_my_own_pacage.kinds import RandomInput

#Defining the function and its inputs
def propagate(Sampels : int, Input : list[RandomInput], function : Callable, Seed : int, Parameters : list[str]  | None = None) -> list[float]:
    '''
    Description
        The purpose of this function is to use the monto carlo method to generate random numbers for a given distribution for parameters and then progate these parameters over a given function. Which gives values for propogated values over the function.
    
    Args
        Sampels: This parameter descirbes how many sampels of genrated values their will be generated, it needs to be a posetive integer
        

        Input: This parameter is a list of classes, that has the RandomInput structur, where you can call on .sample on the class to get the RandomInput. In the classes you can give atributes used to generate the distribution concerned to the parameter for the propogate function. The standard distribution classes of this package that can be imported is these:
         Normal(mean, std)
         Poisson(lam)
         Uniform(low, high)

        The kinds of distribution classes of this package that can be imported is these:
         Constant(constant) used for distributions with constant values
         Empirical(empirical) used for making a distribution with values drawn from the empirical list
         Model(model) used for making a distribution that is defined from the model function

    
        function: This parameter is the propogate function the genrated values for each of the entries from the function are propogated over

        
        Seed: This parameter determines the seed the random numbers are genrated from
    
        
        Parameters: The default value is none. The parameters is a list containing the names of the entries in the given function and the order the entries needed to be inserted in the given function in. This argument is used for reminding you to make sure the list of classes in the Input argument is in the right order when later inserted in the function to be propogated over.
                             

    Returns
        The function returns a list of values propogated over the propogation function chossen.
    
    Raises
        All the arguments but the parameter argument needed to be filled out before the function works
        The function gives the valueError "The list of parameter symbols 'parmaters' do not match the length of the list of classes 'input'" if the length og parmaters do not match the length of input
    
    Example
        >>> def propogate_function(a,b,c):
                y = (a+b)*c
                return y
        >>> Parameters = ["a", "b", "c"]
        >>> Input = [Normal(10.4, 1.1), Poisson(6), Empirical([4, 22, 33.5, 23.5, 11.7, 1.8, 2.7])]
        >>> propagate(Sampels = 10_000, Input, propogate_function, seed = 93242, Parameters)
        ([346.1394058307931, 403.72431998896207, ..., 348.75319191064284]) #List of propogated values
    '''
    #Saves the random generate command with the given seed
    rng = np.random.default_rng(Seed)

    #The parameter arguments is optional is just a argument, you can give, to remind yourself, that you put the Input in the right order
    #in relation to the parameters in the function you give
    if Parameters is None:
        Parameters = np.ones(len(Input)).tolist()

    if len(Parameters) != len(Input):
        raise ValueError("The list of parameter symbols 'parmaters' do not match the length of the list of classes 'input'")

    #Defining a function in the function, the function is used for making the asked distribution
    #It first uses if statments to check if the distribution needs to be normal, poisson, constant or empirical
    #It when uses the values given in the list with what distribution it is, to generate the distribution
    def distribute(Input_list : RandomInput, N_sampels : int) -> list:
        #Making empty list for the Distribution
        Distribution_list = []
        #Generate the distribution
        for i in range(N_sampels):
            Distribution = Input_list.sample(rng)
            Distribution_list.append(Distribution)
        
        return Distribution_list
       

    #Makes a for loop that saves all the list of all the genrated values to the corosponding parameter
    #Which give a list in a list, whcih contain a list of genrated parameter, where each parameter have N genrated values, where N is determined by Sampels
    for i in range(len(Parameters)):
       Parameters[i] = distribute(Input[i], Sampels)
  
    #Makes an empty list for the N sampels of generated values for the function given 
    f_values = []
    #zip is used for going through all the parameter values that are the same index after they are inserted in the function
    #And then appended to to the list of f_values
    for par in zip(*Parameters):
        fuk_inserted_par = function(*par)
        f_values.append(fuk_inserted_par)
    return f_values