import math
from vector import vec2

def get_angle(v1: vec2, v2: vec2) -> float:
    """
    Returns signed angle from v1 to v2 in degrees.
    Positive = CCW, Negative = CW.
    """
    dot = v1.x * v2.x + v1.y * v2.y
    det = v1.x * v2.y - v1.y * v2.x  # 2D cross product
    return math.degrees(math.atan2(det, dot))
