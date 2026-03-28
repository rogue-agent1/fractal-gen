#!/usr/bin/env python3
"""Fractal generator: Mandelbrot, Julia, Sierpinski."""
import sys,struct
def mandelbrot(w,h,x_range=(-2.5,1),y_range=(-1.25,1.25),max_iter=100):
    pixels=[]
    for py in range(h):
        for px in range(w):
            x0=x_range[0]+px*(x_range[1]-x_range[0])/w
            y0=y_range[0]+py*(y_range[1]-y_range[0])/h
            x,y,i=0,0,0
            while x*x+y*y<=4 and i<max_iter:
                x,y=x*x-y*y+x0,2*x*y+y0;i+=1
            if i==max_iter: pixels.append((0,0,0))
            else:
                r=int(i/max_iter*255);g=int(i*5%256);b=int(i*13%256)
                pixels.append((r,g,b))
    return pixels
def julia(w,h,c=(-0.7,0.27015),max_iter=100):
    pixels=[]
    for py in range(h):
        for px in range(w):
            x=-1.5+3*px/w;y=-1.5+3*py/h;i=0
            while x*x+y*y<=4 and i<max_iter:
                x,y=x*x-y*y+c[0],2*x*y+c[1];i+=1
            if i==max_iter: pixels.append((0,0,0))
            else:
                t=i/max_iter;pixels.append((int(t*255),int(t*128),int((1-t)*255)))
    return pixels
def save_ppm(filename,pixels,w,h):
    with open(filename,'wb') as f:
        f.write(f"P6\n{w} {h}\n255\n".encode())
        for r,g,b in pixels: f.write(bytes([r,g,b]))
def main():
    w,h=256,256
    for name,gen in [("mandelbrot",lambda:mandelbrot(w,h)),("julia",lambda:julia(w,h))]:
        pixels=gen()
        fn=f"/tmp/{name}.ppm"
        save_ppm(fn,pixels,w,h)
        print(f"Generated {fn} ({w}x{h})")
if __name__=="__main__": main()
