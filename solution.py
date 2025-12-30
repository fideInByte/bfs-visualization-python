import sys
from bfsAlgorithm import bfs_algorithm
from node import Node

global algorithm
global pocStanje

ciljna_stanja: set[str] = set()
prostor_stanja: dict[str, dict[str, int]] = {}
heurist_fja: dict[str, int] = {}

def get_total_cost_from_path(path_arg: list[Node]):
    result: float = 0.0
    
    while len(path_arg) > 1:
        result += prostor_stanja[path_arg[0].state][path_arg[1].state]
        path_arg.pop(0)

    return result


def find_path_from_tree(tree_arg: list[Node]):
    #print("tree: ")
    #print(tree_arg)
    final_path: list[Node]=[]

    tree_arg.reverse()
    while len(tree_arg) != 0:
    
        final_path.append(tree_arg[0])
        curr_state = tree_arg[0].parent.state if tree_arg[0].parent is not None else None
        if curr_state is None:
            break

        #print(f"dodali {final_path[len(final_path) - 1]}")
        #print(f"Trazimo roditelja {curr_state}")
        

        while tree_arg[0].state is not curr_state:
            tree_arg.pop(0)

    final_path.reverse() #modifies list in place and returns None!!!
    return final_path

if __name__=="__main__":

    prostor_stanja_file = ""
    heurist_fja_file = ""
    check_optimistic = False
    check_heuristic = False
    algorithm = ""

    pocStanje = ""
    ciljna_stanja: set[str]

    arguments = sys.argv
    for i in range(len(sys.argv)):
        if arguments[i] == "--alg":
            algorithm = arguments[i+1]

        elif arguments[i] == "--ss":
            prostor_stanja_file = arguments[i+1]

        elif arguments[i] == "--h":
            heurist_fja_file = arguments[i+1]

        elif arguments[i] == "--check-optimistic":
            check_optimistic = True

        elif arguments[i] == "--check-consistent":
            check_heuristic = True

        
    #print('algorithm var='+algorithm)

    #reading prostorStanja file
    with open(prostor_stanja_file, 'r') as file:
        for line in file:
            line = line.strip()

            if '#' in line:
                continue
            elif len(pocStanje) == 0:          
                pocStanje = line
                continue
            elif len(ciljna_stanja) == 0:
                stanja = line.split()
                for stanje in stanja:
                    ciljna_stanja.add(stanje.strip())
                continue
        

            words = line.split()
            state = words[0].removesuffix(':')
            succ = {}

            for word in words[1:]: #skips the fist one, the state
                nextState, costVal = word.split(',')
                succ[nextState] = int(costVal)

            #creating list of all next states for each state
            prostor_stanja[state] = succ

    #reading prostor_stanja file

    '''
    #test
    print('printing prostor_stanja:')
    for state, innerDir in prostor_stanja.items():
        print(state + ':')
        for nextState, value in innerDir.items():
            print('   '+nextState+':'+str(value))
    print()
    #test

    #test
    print('printing ciljna_stanja('+str(len(ciljna_stanja))+'):')
    
    print(repr(ciljna_stanja))
    print()
    #test
    '''

    #reading heurist_fja file
    if len(heurist_fja_file) != 0:
        with open(heurist_fja_file, 'r') as file:
            for line in file:
                line = line.strip()

                if '#' in line:
                    continue
            

                words = line.split()
                state = words[0].removesuffix(':')
                value = int(words[1])
                #dir of values for each state
                heurist_fja[state] = value

    #reading heurist_fja file

    '''
    #test
    print('printing heurist_fja:')
    for state, value in heurist_fja.items():
        print(state + ': '+str(value))
        
    print()
    #test
    '''

    if algorithm == "bfs":
        print("# BFS")
        tree = bfs_algorithm(pocStanje, ciljna_stanja, prostor_stanja)
        #print('vracen name je tree='+str(tree))
        if tree is None:
            print("[FOUND_SOLUTION]: no")
        else:
            print("[FOUND_SOLUTION]: yes")
            #print("TREE: ")
            print("[STATES_VISITED]: "+str(len(tree)))
            path: list[Node]
            cost: float
            path = find_path_from_tree(tree)
            print("[PATH_LENGTH]: "+str(len(path)))
            print("[TOTAL_COST]: "+str(get_total_cost_from_path(path)))

            print("[PATH]: ", end='')
            
            print(" => ".join(elem.state for elem in path))
            
