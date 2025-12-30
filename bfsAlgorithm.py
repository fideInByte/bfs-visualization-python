"""
Breadth-first search (BFS) implementation for state-space search.
"""

from collections import deque
from node import Node

def bfs_algorithm(poc_stanje: str, ciljna_stanja: set[str], prostor_stanja: dict[str, dict[str, int]]):
    tree: list[Node] = []
    visited_states: set[str] = set()
    open_q: deque[Node] = deque()
    open_q.append(Node(poc_stanje, 0, None)) #enqueue

    def insert_open_back():
        if not head.state in prostor_stanja:
            print('insertOpenBack: there are no next states for given state')
            return False

        for child in prostor_stanja[head.state]:
            open_q.append(Node(child, head.cost + 1, head))

        return True

    while len(open_q) != 0:
        '''
        #print
        print(counter)
        print('printing open')
        print(list(openQ))
        print()

        print('printing tree')
        print(tree)
        print()
        #print
        '''

        head = open_q.popleft() #dequeue
        if head.state.strip() in ciljna_stanja:
            tree.append(head)
            return tree
        elif head.state not in visited_states:
            visited_states.add(head.state)
            tree.append(head)
            insert_open_back()
            continue
        else:
            continue




    return None
    #needs to return tree if solution found, if not then None
