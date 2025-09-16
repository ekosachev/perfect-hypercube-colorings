from itertools import product

type Vertex = int
type Edge = tuple[Vertex, Vertex]

class Hypercube:
    dimension: int
    vertices: list = []
    edges: list[Edge] = []

    def __init__(self, dimension: int):
        self.dimension = dimension
        self.vertices = [n for n in range(2 ** dimension)]
        
        for v1, v2 in product(self.vertices, repeat=2):
            b1 = bin(v1)[2:].zfill(self.dimension)
            b2 = bin(v2)[2:].zfill(self.dimension)

            if len([i for i in range(self.dimension) if b1[i] != b2[i]]) == 1:
                self.edges.append((v1, v2) if v1 < v2 else (v2, v1))
