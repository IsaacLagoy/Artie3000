from plot import Plot
from algorithm import drawing
import image
import artie

PLOT = 1
SCALE = 5
FILE_NAME = 'foce'

graph = image.load(
    f'input/{FILE_NAME}.png', 
    low = 30,
    high = 100,
    sigma = 1,
    bg_color = (255, 255, 255)
)

path = drawing(graph)

if PLOT:
    plot = Plot(graph)
    plot.display(path)

artie.write(graph, path, FILE_NAME, scale=SCALE)