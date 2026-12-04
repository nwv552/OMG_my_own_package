import numpy as np
from typing import Callable
#def propagate(Sampels : int, function :str, Normal= : list in list, Poisson : int, constant : int, empirical : ?? ) -> list:



# def distribute(Input_list : list, N_sampels : int) -> list:
#         Distribution_list = []
#         Normal_list = []
#         Poisson_list = []
#         costant_list = []
#         empirical_list = []
#         if Input_list[0] =="normal":
#             Normal_list.append(Input_list[1],Input_list[2])
#             Distribution_list = rng.normal(loc = Normal_list[0], scale = Normal_list[1], size = N_sampels)
#             Distribution_list = Distribution_list.tolist()

#         if Input_list[0] == "poisson":
#             Poisson_list.append(Input_list[1])
#             Distribution_list = rng.poisson(lam = Poisson_list[0], size = N_sampels)
#             Distribution_list = Distribution_list.tolist()

#         if Input_list[0] == "constant":
#             costant_list.append(Input_list[1])
#             temporary_array = np.ones(N_sampels) * costant_list[0]
#             Distribution_list = temporary_array.tolist

#             # for i in range(N_sampels):
#             #     Distribution_list.append(temporary_array[i])

#         if Input_list[0] == "empirical":
#             empirical_list.append(Input_list[1:])
#             Distribution_list = rng.choice(empirical_list, size = N_sampels)
#             Distribution_list = Distribution_list.tolist()

#         return Distribution_list

#     for i in range(len(Parameters)):
#        Parameters[i] = distribute(Input[i], Sampels)
  
    
#     f_values = []
#     for par in zip(*Parameters):
#         y = function(*par)
#         f_values.append(y)
#     return f_values



# def 
#     for outer_list in Input:
#         for inner_list in outer_list:
#             Normal_list = []
#             Poisson_list = []
#             costant_list = []
#             empirical_list = []
#             if inner_list =="normal":
#                 Normal_list.append([outer_list[1],outer_list[2]])

#             if inner_list == "poisson":
#                 Poisson_list.append(outer_list[1])

#             if inner_list == "constant":
#                 costant_list.append(outer_list[1])

#             if inner_list == "empirical":
#                 empirical_list.append(for i in range(1, len(outer_list)))


def propagate(Sampels : int, Input : list[list], function : Callable, Parameters : list, Seed : int) -> list:
    rng = np.random.default_rng(Seed)

#    for outer_list in Input:
#         for inner_list in outer_list:

    def distribute(Input_list : list, N_sampels : int) -> list:
        Distribution_list = []
        if Input_list[0] =="normal":
            Distribution_list = rng.normal(loc = Input_list[1], scale = Input_list[2], size = N_sampels)
            Distribution_list = Distribution_list.tolist()

        if Input_list[0] == "poisson":
            Distribution_list = rng.poisson(lam = Input_list[1], size = N_sampels)
            Distribution_list = Distribution_list.tolist()

        if Input_list[0] == "constant":
            temporary_array = np.ones(N_sampels) * Input_list[1]
            Distribution_list = temporary_array.tolist()

            # for i in range(N_sampels):
            #     Distribution_list.append(temporary_array[i])

        if Input_list[0] == "empirical":
            empirical_list = Input_list[1:]
            Distribution_list = rng.choice(empirical_list, size = N_sampels)
            Distribution_list = Distribution_list.tolist()

        return Distribution_list

    for i in range(len(Parameters)):
       Parameters[i] = distribute(Input[i], Sampels)
  
    
    f_values = []
    for par in zip(*Parameters):
        y = function(*par)
        f_values.append(y)
    return f_values