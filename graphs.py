from vector import vec2, length2
from typing import Any

class AdjList():
    def __init__(self, graph: Any, key: vec2) -> None:
        self.graph = graph
        self.key = key
        
    def __getitem__(self, key: int) -> None: 
        return length2(self.key - self.graph.vertices[key])

class Graph():
    def __init__(self, vertices: list[vec2], lines: list[tuple[int, int]]) -> None:
        self.vertices = vertices
        self.lines = lines
        
    def __getitem__(self, key: int) -> None: 
        return AdjList(self, self.vertices[key])