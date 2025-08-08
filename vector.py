from typing import Callable
from math import sqrt, hypot

# trick type hinting into code highlighting
class vec2():
    x: float
    y: float

class vec2():
    
    def __init__(self, x: float, y: float=None) -> None:
        self.x = x
        self.y = y if y is not None else x
        
        # create vec2 math functions
        def add(v1: vec2, v2: vec2) -> vec2: return vec2(v1.x + v2.x, v1.y + v2.y)
        def dot(v1: vec2, v2: vec2) -> vec2: return vec2(v1.x * v2.x, v1.y * v2.y)
        def sub(v1: vec2, v2: vec2) -> vec2: return vec2(v1.x - v2.x, v1.y - v2.y)
        def div(v1: vec2, v2: vec2) -> vec2: return vec2(v1.x / v2.x, v1.y / v2.y)
        
        self.add = add
        self.mul = dot
        self.sub = sub
        self.div = div
        
    # higher order function to apply a function to two vectors
    def apply(self, fun: Callable, v1: vec2 | float | int, v2: vec2 | float | int) -> vec2: 
        # convert scalar to vector
        if not isinstance(v1, vec2): v1 = vec2(v1)
        if not isinstance(v2, vec2): v2 = vec2(v2)
        return fun(v1, v2)
    
    # same as self.apply but with guaranteed rhs and no return value
    def iapply(self, fun: Callable, rhs: vec2 | float | int) -> None:
        if not isinstance(rhs, vec2): rhs = vec2(rhs)
        v = fun(self, rhs)
        self.x, self.y = v.x, v.y
        
    # arithmetic functions
    def __add__(self,  rhs: vec2 | float | int) -> vec2: return self.apply(self.add,  self, rhs)
    def __radd__(self, rhs: vec2 | float | int) -> vec2: return self.apply(self.add,  rhs, self)
    def __iadd__(self, rhs: vec2 | float | int) -> vec2:        self.iapply(self.add, rhs)
        
    def __mul__(self,  rhs: vec2 | float | int) -> vec2: return self.apply(self.mul,  self, rhs)
    def __rmul__(self, rhs: vec2 | float | int) -> vec2: return self.apply(self.mul,  rhs, self)
    def __imul__(self, rhs: vec2 | float | int) -> vec2:        self.iapply(self.mul, rhs)
    
    def __sub__(self,  rhs: vec2 | float | int) -> vec2: return self.apply(self.sub,  self, rhs)
    def __rsub__(self, rhs: vec2 | float | int) -> vec2: return self.apply(self.sub,  rhs, self)
    def __isub__(self, rhs: vec2 | float | int) -> vec2:        self.iapply(self.sub, rhs)
    
    def __div__(self,  rhs: vec2 | float | int) -> vec2: return self.apply(self.div,  self, rhs)
    def __rdiv__(self, rhs: vec2 | float | int) -> vec2: return self.apply(self.div,  rhs, self)
    def __idiv__(self, rhs: vec2 | float | int) -> vec2:        self.iapply(self.div, rhs)
    
    # functions for determining uniqueness
    def __eq__(self, rhs: vec2) -> bool: return self.x == rhs.x and self.y == rhs.y
    def __hash__(self) -> int: return hash(f'{self.x}{self.y}')
    
    # printing for debugging
    def __repr__(self) -> str: return f'<{self.x}, {self.y}>'
    
# vector length function
def length2(v: vec2) -> float: return sqrt(v.x ** 2 + v.y ** 2)

def normalize(v: vec2) -> vec2:
    l = hypot(v.x, v.y)
    if l < 1e-8:
        return vec2(0.0, 0.0)
    return vec2(v.x / l, v.y / l)

