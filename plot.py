import matplotlib.pyplot as plt
import matplotlib.cm as cm
from graphs import Graph, vec2
from algorithm import drawing

return_type = list[tuple[tuple[float, float], tuple[float, float]]]

class Plot():
    
    def __init__(self, graph: Graph) -> None:
        self.graph = graph
        
    def get_segments(self, vecs: list[vec2]) -> return_type:
        return [((vecs[i].x, vecs[i].y), (vecs[i + 1].x, vecs[i + 1].y)) for i in range(len(vecs) - 1)]
        
    def get_graph_segments(self) -> return_type:
        return [tuple(map(lambda i: (self.vertices[i].x, self.vertices[i].y), line)) for line in self.lines]
    
    def get_complete(self) -> return_type:
        segments = []
        for i, v1 in enumerate(self.vertices):
            for v2 in self.vertices[i + 1:]:
                segments.append(((v1.x, v1.y), (v2.x, v2.y)))
        return segments
    
    def get_traveled(self, path) -> return_type:
        path = list(map(lambda v: self.graph.vertices[v], path))
        return self.get_segments(path)
    
    def display(self, path) -> None:
        fig, ax = plt.subplots()

        # Plot the main graph segments in black
        for (x1, y1), (x2, y2) in self.get_graph_segments():
            ax.plot([x1, x2], [y1, y2], color='black', linewidth=5)

        # Get the segments that have been traveled
        traveled_segments = self.get_traveled(path)

        num_segments = len(traveled_segments)
        if num_segments > 0:
            cmap = cm.get_cmap('viridis')

            for i, ((x1, y1), (x2, y2)) in enumerate(traveled_segments):
                color_value = i / (num_segments - 1) if num_segments > 1 else 0
                segment_color = cmap(color_value)
                ax.plot([x1, x2], [y1, y2], color=segment_color, linewidth=2)

        ax.set_axis_off()
        ax.set_aspect('equal')

        plt.gca().invert_yaxis()
        plt.show()
        
    @property
    def vertices(self) -> list[vec2]: return self.graph.vertices

    @property
    def lines(self) -> list[tuple[int, int]]: return self.graph.lines

