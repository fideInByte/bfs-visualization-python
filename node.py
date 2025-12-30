from __future__ import annotations

class Node:
    """
    Node in a state-space search tree.

    Attributes:
        state: State identifier
        cost: Path cost from the start node
        parent: Parent node that led us to this node
        estimation: cost + heuristic value
    """
    __slots__ =  (
    "state",
    "cost",
    "estimation",
    "parent" #Node
    )

    def __init__(self, s: str, c: int, p: None | Node = None, e: int | None = None):
        #you can only have one constructor
        self.state = s
        self.cost = int(c)
        self.parent = p

        self.estimation = int(c) if e is None else int(e)
        

    def __str__(self):
        return f"{self.state}({self.cost}, {self.estimation}, p: {None if self.parent is None else self.parent.state})"

    def __repr__(self):
        return self.__str__()
