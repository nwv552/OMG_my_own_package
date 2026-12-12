import numpy as np
from collections.abc import Callable

#Defining the function and its inputs
def propagate(Sampels : int, Input : list[list], function : Callable, Parameters : list[str], Seed : int) -> list[float]:
    #Saves the random generate coomand with the given seed
    rng = np.random.default_rng(Seed)
    
    '''
    Duckstring comming soon



    '''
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