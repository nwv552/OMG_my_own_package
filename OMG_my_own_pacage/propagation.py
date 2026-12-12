import numpy as np
from collections.abc import Callable

#Defining the function and its inputs
def propagate(Sampels : int, Input : list[list], function : Callable, Parameters : list[str], Seed : int) -> list[float]:
    '''
    Description
        The purpose of this function is to use the monto carlo method to generate random numbers for a given distribution for parameters and then progate these parameters over a given function. Which gives values for propogated values over the function.
    
    Args
        Sampels (int): This parameter descirbes how many sampels of genrated values their will be generated, it needs to be a posetive integer
        
        Input (list[list]): This parameter is a list containing lits, each of these lists contains a str in the index 0, that refers to the distribution this list other values will be used for to generate numbers, the other values in the list is numbers. Their are 5 distributions that can be used each with different parameter needed. The distributions list setup in the list looks like this for each distribution:
                        ["normal", mean, error] the error and mean of the values genrated
                        ["poisson", mean] the mean of the values generated
                        ["constant", constant ] what costant value generated
                        ["empirical", value, value, ..., value] What random values genrated from a selection of values which is value, value, ..., value
                        ["uniform", low, high] low is lower interval and high is the upper interval of the values genrated uniformly in the interval
                        The order of the lists in the list should be in the same order as their corsponding entrie in the argument Parameters. So it matches the order the lists genrated values are needed to be inserted in, in the given function propogated over
    
        function (Callable): This parameter is the propogate function the genrated values for each of the entries from the function are propogated over
    
        Parameters (str): A list containing the names of the entries in the given function and the order the entries needed to be inserted in tge given function in. This argument is used for reminding you to make sure the list in list in the Input argument is in the right order when later inserted in the function to be propogated over.
                             

    Returns
        The function returns a list of values propogated over the propogation function chossen.
    
    Raises
        All arguments needed to be filled before the function works
    
    Example
        A example of values inserted in the function
        def propogate_function(a,b,c):
            y = (a+b)*c
            return y
        Sampels = 10_000 
        Input = [["normal", 10.4, 1.1], [poisson, 6], ["empirical", 4, 22, 33.5, 23.5, 11.7, 1.8, 2.7]] 
        function = propogate_function 
        Parameters = ["a", "b", "c"]
        seed = 93242
        propagate(10_000, [["normal", 10.4, 1.1], ["poisson", 6], ["empirical", 4, 22, 33.5, 23.5, 11.7, 1.8, 2.7]], propogate_function, ["a", "b", "c"], 93242)
        The function will spitt out [346.1394058307931, 403.72431998896207, ..., 348.75319191064284]
    '''
    #Saves the random generate coomand with the given seed
    rng = np.random.default_rng(Seed)
    #Defining a function in the function, the function is used for making the asked distribution
    #It first uses if statments to check if the distribution needs to be normal, poisson, constant or empirical
    #It when uses the values given in the list with what distribution it is, to generate the distribution
    def distribute(Input_list : list, N_sampels : int) -> list:
        #Making empty list for the Distribution
        Distribution_list = []
        if Input_list[0] =="normal":
            #Generate the normal distribution
            Distribution_list = rng.normal(loc = Input_list[1], scale = Input_list[2], size = N_sampels)
            #Converting the numpy array to a list
            Distribution_list = Distribution_list.tolist()

        if Input_list[0] == "poisson":
            #Generate the poissin distribution
            Distribution_list = rng.poisson(lam = Input_list[1], size = N_sampels)
            Distribution_list = Distribution_list.tolist()

        if Input_list[0] == "constant":
            #Making a array full of all the constant values
            temporary_array = np.ones(N_sampels) * Input_list[1]
            Distribution_list = temporary_array.tolist()

        if Input_list[0] == "empirical":
            #Makes a list of all the values that can be generated, which is from 1 to the last value in the list
            empirical_list = Input_list[1:]
            Distribution_list = rng.choice(empirical_list, size = N_sampels)
            Distribution_list = Distribution_list.tolist()

        if Input_list[0] == "uniform":
            #Generate a uniform distribution between to numbers
            Distribution_list = rng.uniform(low = Input_list[1], high = Input_list[2], size = N_sampels)
            Distribution_list = Distribution_list.tolist()
        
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