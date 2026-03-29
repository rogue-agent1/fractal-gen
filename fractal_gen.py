#!/usr/bin/env python3
"""Generate fractals: Mandelbrot, Julia, Sierpinski, Koch, Barnsley fern."""
import sys, math

def mandelbrot(w=80, h=40, max_iter=50, xmin=-2.5, xmax=1, ymin=-1.2, ymax=1.2):
    chars = " .:-=+*#%@"
    for py in range(h):
        row = ""
        for px in range(w):
            x0 = xmin + (xmax-xmin)*px/w; y0 = ymin + (ymax-ymin)*py/h
            x, y, i = 0, 0, 0
            while x*x+y*y <= 4 and i < max_iter:
                x, y = x*x-y*y+x0, 2*x*y+y0; i += 1
            row += chars[min(i*len(chars)//max_iter, len(chars)-1)]
        print(row)

def julia(w=80, h=40, cx=-0.7, cy=0.27015, max_iter=50):
    chars = " .:-=+*#%@"
    for py in range(h):
        row = ""
        for px in range(w):
            x = -1.5 + 3.0*px/w; y = -1.2 + 2.4*py/h; i = 0
            while x*x+y*y <= 4 and i < max_iter:
                x, y = x*x-y*y+cx, 2*x*y+cy; i += 1
            row += chars[min(i*len(chars)//max_iter, len(chars)-1)]
        print(row)

def sierpinski(n=5):
    size = 2**n
    for y in range(size):
        row = " " * (size - y - 1)
        for x in range(y + 1):
            row += "▲ " if (x & y) == 0 else "  "
        print(row)

def koch_snowflake(iterations=4):
    def koch(p1, p2, depth):
        if depth == 0: return [p1]
        dx, dy = p2[0]-p1[0], p2[1]-p1[1]
        a = (p1[0]+dx/3, p1[1]+dy/3)
        c = (p1[0]+2*dx/3, p1[1]+2*dy/3)
        b = (a[0]+dx/6-dy*math.sqrt(3)/6, a[1]+dy/6+dx*math.sqrt(3)/6)
        return koch(p1,a,depth-1) + koch(a,b,depth-1) + koch(b,c,depth-1) + koch(c,p2,depth-1)
    size = 60; points = []
    corners = [(10,45),(50,45),(30,45-40*math.sqrt(3)/2)]
    for i in range(3):
        points.extend(koch(corners[i], corners[(i+1)%3], iterations))
    grid = [[" "]*size for _ in range(50)]
    for x, y in points:
        ix, iy = int(x), int(y)
        if 0 <= ix < size and 0 <= iy < 50: grid[iy][ix] = "*"
    for row in grid: print("".join(row))

def barnsley_fern(n=5000, w=40, h=60):
    import random
    x, y = 0, 0; grid = [[" "]*w for _ in range(h)]
    for _ in range(n):
        r = random.random()
        if r < 0.01: x, y = 0, 0.16*y
        elif r < 0.86: x, y = 0.85*x+0.04*y, -0.04*x+0.85*y+1.6
        elif r < 0.93: x, y = 0.2*x-0.26*y, 0.23*x+0.22*y+1.6
        else: x, y = -0.15*x+0.28*y, 0.26*x+0.24*y+0.44
        px = int((x+3)*w/6); py = h - 1 - int(y*h/12)
        if 0 <= px < w and 0 <= py < h: grid[py][px] = "█"
    for row in grid: print("".join(row))

def main():
    import argparse
    p = argparse.ArgumentParser(description="Fractal generator")
    p.add_argument("fractal", nargs="?", default="mandelbrot", choices=["mandelbrot","julia","sierpinski","koch","fern"])
    args = p.parse_args()
    print(f"=== {args.fractal.title()} ===\n")
    {"mandelbrot": mandelbrot, "julia": julia, "sierpinski": sierpinski, "koch": koch_snowflake, "fern": barnsley_fern}[args.fractal]()

if __name__ == "__main__": main()
