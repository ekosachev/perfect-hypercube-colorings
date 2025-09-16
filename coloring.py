from hypercube import Hypercube, Vertex


type Color = int

class Coloring:
    graph: Hypercube
    color_classes: dict[Color, list[Vertex]]
    
    def __init__(self, dim: int, color_classes: dict[Color, list[Vertex]]):
        self.graph = Hypercube(dim)
        self.color_classes = color_classes

