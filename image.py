import cv2
from graphs import Graph
from vector import vec2
import numpy as np

def load_image(file_path, bg_color):
    # Load with alpha
    image = cv2.imread(file_path, cv2.IMREAD_UNCHANGED)

    if image.shape[2] == 4:  # Has alpha channel
        b, g, r, a = cv2.split(image)
        alpha = a.astype(float) / 255.0
        background = np.ones_like(image[:, :, :3], dtype=np.uint8) * np.array(bg_color, dtype=np.uint8)
        foreground = cv2.merge((b, g, r))
        blended = cv2.convertScaleAbs(foreground * alpha[..., None] + background * (1 - alpha[..., None]))
    else: blended = image

    return blended

def canny_image(file_name: str, low: int=50, high: int=150, sigma: float=1, bg_color=(255, 255, 255)):
    img = load_image(file_name, bg_color)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # increase contrast
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    img = clahe.apply(img)
    
    # apply gaussian blur
    kernel_size = int(2 * round(3 * sigma) + 1)
    blurred = cv2.GaussianBlur(img, (kernel_size, kernel_size), sigmaX=sigma)
    
    # apply canny
    edge = cv2.Canny(blurred, low, high)
    return edge

def get_contours(edge, epsilon: float=2.0):
    contours, _ = cv2.findContours(edge, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    paths = []
    
    for c in contours:
        # need at least 3 points to simplify
        if len(c) >= 3: c = cv2.approxPolyDP(c, epsilon=epsilon, closed=False)
        paths.append(c.squeeze())
        
    return paths

def get_segments(contours):
    segments = []
    for contour in contours:
        if contour.ndim != 2 or len(contour) < 2: continue # skip degenerate paths
        for i in range(len(contour) - 1):
            pt1 = tuple(contour[i])
            pt2 = tuple(contour[i + 1])
            segments.append(((int(pt1[0]), int(pt1[1])), (int(pt2[0]), int(pt2[1]))))
    return segments

def get_data(segments: list[tuple[tuple[int, int], tuple[int, int]]]) -> tuple[list[vec2], list[tuple[int, int]]]:
    vertices = []
    lines = []
    
    for s in segments:
        s0 = vec2(s[0][0], s[0][1])
        s1 = vec2(s[1][0], s[1][1])
        
        if s0 not in vertices: vertices.append(s0)
        if s1 not in vertices: vertices.append(s1)
        
        i0 = vertices.index(s0)
        i1 = vertices.index(s1)
        
        lines.append((i0, i1))
        
    return vertices, lines

def purify_lines(lines: list[tuple[int, int]]) -> tuple[list[vec2], list[tuple[int, int]]]:
    new_lines = []
    
    for l in lines:
        if l in new_lines or (l[1], l[0]) in new_lines: continue
        new_lines.append(l)
        
    return new_lines

def load(file_name: str, low: int=50, high: int=150, sigma: float=1, bg_color=(255, 255, 255)) -> Graph:
    edge = canny_image(file_name, low, high, sigma, bg_color)
    contours = get_contours(edge, epsilon=2.0)
    segments = get_segments(contours)
    vertices, lines = get_data(segments)
    lines = purify_lines(lines)
    
    for line in lines:
        if line[0] == line[1]: print('0 line')
        
    print(lines)
    
    return Graph(vertices, lines)