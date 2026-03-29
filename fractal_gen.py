#!/usr/bin/env python3
"""fractal_gen - Mandelbrot, Julia, Sierpinski, Koch, L-systems."""
import sys, argparse, math

def mandelbrot(w=80, h=40, max_iter=50, xr=(-2.5,1), yr=(-1,1)):
    chars = " .:-=+*#%@"
    lines = []
    for row in range(h):
        line = ""
        for col in range(w):
            x0 = xr[0] + col*(xr[1]-xr[0])/w
            y0 = yr[0] + row*(yr[1]-yr[0])/h
            x, y, i = 0, 0, 0
            while x*x+y*y <= 4 and i < max_iter:
                x, y = x*x-y*y+x0, 2*x*y+y0; i += 1
            line += chars[i % len(chars)]
        lines.append(line)
    return "\n".join(lines)

def julia(c=(-0.7, 0.27015), w=80, h=40, max_iter=50):
    chars = " .:-=+*#%@"
    lines = []
    for row in range(h):
        line = ""
        for col in range(w):
            x = -1.5 + col*3/w; y = -1 + row*2/h
            i = 0
            while x*x+y*y <= 4 and i < max_iter:
                x, y = x*x-y*y+c[0], 2*x*y+c[1]; i += 1
            line += chars[i % len(chars)]
        lines.append(line)
    return "\n".join(lines)

def sierpinski(order=5):
    size = 2**order; lines = []
    for y in range(size):
        line = " "*(size-y-1)
        for x in range(y+1):
            line += "▲ " if (x & y) == 0 else "  "
        lines.append(line)
    return "\n".join(lines)

def lsystem(axiom, rules, iterations):
    s = axiom
    for _ in range(iterations):
        s = "".join(rules.get(c, c) for c in s)
    return s

def draw_lsystem(instructions, angle_deg=60, step=1):
    x, y, a = 0, 0, 0; stack = []; points = [(x,y)]
    for c in instructions:
        if c == "F": x += step*math.cos(math.radians(a)); y += step*math.sin(math.radians(a)); points.append((x,y))
        elif c == "+": a += angle_deg
        elif c == "-": a -= angle_deg
        elif c == "[": stack.append((x,y,a))
        elif c == "]": x,y,a = stack.pop(); points.append((x,y))
    return points

def main():
    p = argparse.ArgumentParser(description="Fractal generators")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("mandelbrot")
    j = sub.add_parser("julia"); j.add_argument("--cr",type=float,default=-0.7); j.add_argument("--ci",type=float,default=0.27015)
    s = sub.add_parser("sierpinski"); s.add_argument("-o","--order",type=int,default=5)
    sub.add_parser("demo")
    args = p.parse_args()
    if args.cmd == "mandelbrot": print(mandelbrot())
    elif args.cmd == "julia": print(julia((args.cr, args.ci)))
    elif args.cmd == "sierpinski": print(sierpinski(args.order))
    elif args.cmd == "demo":
        print("=== Mandelbrot ==="); print(mandelbrot(60, 25))
        print("\n=== Sierpinski (order 4) ==="); print(sierpinski(4))
        print("\n=== Koch curve (L-system) ===")
        koch = lsystem("F", {"F": "F+F-F-F+F"}, 3)
        pts = draw_lsystem(koch, 90)
        print(f"Koch curve: {len(pts)} segments")
    else: p.print_help()
if __name__ == "__main__": main()
