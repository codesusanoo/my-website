import math
import os
import random
import time

WIDTH = 80
HEIGHT = 28
CHARS = " .:-=+*#%@"
COLORS = [
    "\033[91m",  # red
    "\033[95m",  # pink
    "\033[93m",  # yellow
    "\033[96m",  # cyan
]
RESET = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def heart_point(t):
    x = 16 * math.sin(t) ** 3
    y = (
        13 * math.cos(t)
        - 5 * math.cos(2 * t)
        - 2 * math.cos(3 * t)
        - math.cos(4 * t)
    )
    return x, y

particles = []

for i in range(700):
    t = random.uniform(0, math.tau)
    x, y = heart_point(t)
    particles.append([
        WIDTH / 2 + x * 1.4,
        HEIGHT / 2 - y * 0.7,
        random.uniform(-0.15, 0.15),
        random.uniform(-0.08, 0.08),
        random.choice(COLORS)
    ])

while True:
    screen