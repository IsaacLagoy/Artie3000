from graphs import Graph, vec2


# debug global
PRINT = False

class PriorityQueue():
    def __init__(self, graph: Graph) -> None:
        # generate indegrees from graph
        self.indegrees = {v : 0 for v in range(len(graph.vertices))}
        for line in graph.lines:
            self.indegrees[line[0]] += 1
            self.indegrees[line[1]] += 1
            
        self.graph = graph
        self.lines = graph.lines[:]
        self.chain = list(self.lines.pop())
        
        # reduce indegrees of vertices a and b
        self.reduce_indegrees(*self.chain)
    
    def top(self) -> tuple[int, int, int]: # connection vertex index, line index, end index
        a = self.chain[0]
        b = self.chain[-1]
        
        # find nearest vertex
        best = (-1, -1, -1)
        for v, i in self.indegrees.items():
            
            da2 = self.graph[a][v]
            db2 = self.graph[b][v]
            
            cur = (a, da2, v) if da2 < db2 else (b, db2, v)
            
            if best[1] < 0 or best[1] > cur[1]: best = cur
            
        assert best[0] != -1, f'PriorityQueue top function could not find nearest vertex'
            
        # find nearest line connecting to vertex
        ind = -1
        for i, line in enumerate(self.lines):
            if line[0] != best[2] and line[1] != best[2]: continue
            ind = i
            break
        
        assert ind != -1, f'PriorityQueue top function could not find line containing vertex index: {best[0]}'
        
        return best[2], ind, best[0]
    
    def reduce_indegree(self, v: int) -> None:
        self.indegrees[v] -= 1
        if self.indegrees[v] == 0:
            del self.indegrees[v]
            
    def reduce_indegrees(self, v1: int, v2: int) -> None:
        self.reduce_indegree(v1)
        self.reduce_indegree(v2)
    
    def __bool__(self) -> bool: return len(self) != 0
    def __len__(self) -> int: return len(self.lines)
    
    def union(self, connect: int, ind: int, end: int) -> None:
        line = self.lines[ind][:] # deepcopy for safety
        
        # determine if line needs to be reversed
        if end == self.chain[-1]: # b
            # connection should be first index
            if line[0] != connect: line = (line[1], line[0])
            
        else: # a
            # connection should be last index
            if line[1] != connect: line = (line[1], line[0])
            
        self.reduce_indegrees(line[0], line[1])
            
        if end == self.chain[0]: # a
            if line[1] == end: line = [line[0]]
            self.chain = list(line) + self.chain
        else: # b
            if line[0] == end: line = [line[1]]
            self.chain = self.chain + list(line)
            
        # remove the line from the list
        self.lines.pop(ind)
            
def drawing(graph: Graph) -> list[int]:
    pq = PriorityQueue(graph)
    
    while pq:
        print('Path Length:', len(pq.chain), '\tFloating Edges:', len(pq.lines))
        v, ind, end = pq.top()
        pq.union(v, ind, end)
            
    return pq.chain