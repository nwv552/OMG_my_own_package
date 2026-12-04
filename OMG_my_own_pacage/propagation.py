#def propagate(Sampels : int, function :str, Normal= : list in list, Poisson : int, constant : int, empirical : ?? ) -> list:

def 
    for outer_list in Input:
        for inner_list in outer_list:
            Normal_list = []
            Poisson_list = []
            costant_list = []
            empirical_list = []
            if inner_list =="normal":
                Normal_list.append([outer_list[1],outer_list[2]])

            if inner_list == "poisson":
                Poisson_list.append(outer_list[1])

            if inner_list == "constant":
                costant_list.append(outer_list[1])

            if inner_list == "empirical":
                empirical_list.append(for i in range(1, len(outer_list)))


def propagate(Sampels : int, Input : list[list], function : Callable, Parameters : list, Seed : int) -> list:
    rng = np.random.default_rng(Seed)

   for outer_list in Input:
        for inner_list in outer_list:



    def distribute(Input_list : list) -> list:
        for inner_list in Input_list:
            Normal_list = []
            Poisson_list = []
            costant_list = []
            empirical_list = []
            if inner_list =="normal":
                Normal_list.append([Input_list[1],Input_list[2]])

            if inner_list == "poisson":
                Poisson_list.append(Input_list[1])

            if inner_list == "constant":
                costant_list.append(Input_list[1])

            if inner_list == "empirical":
                empirical_list.append(Input_list[1:])
    
    
    for outer_list in Normal_list:
        for 
    rng.normal(loc = )
    
    f_values = []
    for par in zip(*Parameters):
        y = function(*par)
        f_values.append(y)
return f_values