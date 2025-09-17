from hypercube import Hypercube, Vertex


type Color = int

class Coloring:
    graph: Hypercube
    color_classes: list[list[Vertex]]
    vertex_colors: list[Color]
    is_antipodal: int  # -1 -- minus-antipodal, 0 -- mixed, 1 -- plus-antipodall
    
    def __init__(self, dim: int, color_classes: list[list[Vertex]]):
        self.graph = Hypercube(dim)
        self.color_classes = color_classes
        self.vertex_colors = self.fill_vertex_colors()

        self.is_antipodal = self.check_antipodality()

    def fill_vertex_colors(self) -> list[Color]:
        vertex_colors = [0] * len(self.graph.vertices)
        for color, color_class in enumerate(self.color_classes):
            for v in color_class:
                vertex_colors[v] = color

        return vertex_colors

    
    def check_antipodality(self) -> int:
        plus_counter = 0
        minus_counter = 0
        for vertex in self.graph.vertices:
            antipodal_vertex: Vertex = len(self.vertex_colors) - 1 - vertex

            if self.vertex_colors[vertex] == self.vertex_colors[antipodal_vertex]:
                plus_counter += 1
            else:
                minus_counter += 1

        if plus_counter == len(self.vertex_colors):
            return 1

        if minus_counter == len(self.vertex_colors):
            return -1

        return 0
            

