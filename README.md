# Artie3000 Path Generator

This projects takes in an image and outputs it as a efficient path for the Artie3000 robot to draw. 

<img src=artie3000.png alt='Artie3000 Robot' style='width: 500px; margin: auto; display: block;'>

### Process for converting image to Artie3000 instructions

Input Image -> High Contrast Grayscale -> Canny Edge Detection -> Contours -> Generate Graph -> 
Greedy Rural Postman Problem -> Artie3000 Instructions

## Rural Postman Problem (RPP) Algorithm

I have written my own algorithm for solving RPP which utilizes features from other common graph algorithms that I have learned about in my Data Structures and Algorithms course at Texas A&M. 

### Data Structures

This algorithm uses 2 simple data structures:
1. A map that stores the degrees of each vertex in the graph
2. A list that stores the vertices on our current path

### Pseudocode

```
// initialize data structures
Let G(V, E) be a graph
Let M be a map: vertex -> degree
    M contains the degrees of every vertex in G
Let L be a list of verticies

L = G.E.pop()

// main loop
while G has edges > 0:
    v = closest vertex to and end vertex on path
    e = pop edge of G containing v
    union(L, e)
    reduce degrees of e

return L
```