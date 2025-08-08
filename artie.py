from graphs import Graph
from algorithm import drawing
from vector import vec2, length2, normalize
from helper import get_angle
from math import sqrt

class Instruction():
    
    def __init__(self, rotate: float, move: float, pen: bool=None) -> None:
        self.rotate = f'artie.left({rotate})' if rotate >= 0 else f'artie.right({-rotate})'
        self.move = move
        
        if pen is not None: self.pen = 'artie.penup()\n' if pen else 'artie.pendown()\n'
        else: self.pen = ''
        
    def __repr__(self) -> str: return str(self)
    def __str__(self) -> str:
        return f'{self.rotate}\n{self.pen}artie.forward({self.move})\n'

def write(graph: Graph, path, file_name: str, scale: float=1) -> None:
    """
    Writes drawing path to a file that Artie3000 can read
    """
    # get graph lines segments
    heading = vec2(0, -1) # artie starts facing directly up
    location = vec2(0, 0)
    index = -1
    pen_down = False
    
    instructions = []
    
    while path:
        # get all information about destination
        next_index = path.pop(0)
        next_location = graph.vertices[next_index]
        
        # get information about line
        line_vec = next_location - location
        distance = sqrt(length2(line_vec))
        
        direction = normalize(line_vec)
        angle = get_angle(heading, direction)
        
        is_line = (index, next_index) in graph.lines or (next_index, index) in graph.lines
        
        # determine if pen command is needed
        pen_up = None
        if is_line != pen_down: pen_up = not is_line
        pen_down = is_line
        
        # add instruction to list
        instructions.append(Instruction(angle, scale * distance, pen_up))
        
        # increment for next iteration
        index = next_index
        heading = direction
        location = next_location
        
        if heading == vec2(0, 0): print("Error zero heading")
    
    # write all instructions to the file
    with open(f'output/{file_name}.txt', 'w') as file:
        file.write('from artie import Artie\n\nartie = Artie()\nartie.penup()\n\n')
        
        for instruction in instructions: file.write(str(instruction))