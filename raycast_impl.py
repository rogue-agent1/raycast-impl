#!/usr/bin/env python3
"""Wolfenstein-style 2D raycasting renderer."""
import sys, math

def raycast(grid, px, py, angle, fov=60, rays=60, max_dist=20):
    h, w = len(grid), len(grid[0]); result = []
    for i in range(rays):
        ray_angle = angle - fov/2 + fov*i/rays
        rad = math.radians(ray_angle)
        dx, dy = math.cos(rad), math.sin(rad)
        dist = 0
        while dist < max_dist:
            dist += 0.05
            mx, my = int(px+dx*dist), int(py+dy*dist)
            if 0<=mx<w and 0<=my<h and grid[my][mx]:
                dist *= math.cos(math.radians(ray_angle-angle))
                break
        result.append(min(dist, max_dist))
    return result

def render(distances, screen_h=15):
    chars = "█▓▒░·"
    for y in range(screen_h):
        row = ""
        for dist in distances:
            wall_h = min(screen_h, int(screen_h/max(dist,0.1)))
            top = (screen_h-wall_h)//2
            if top <= y < top+wall_h:
                shade = min(int(dist/4), len(chars)-1)
                row += chars[shade]
            elif y < screen_h//2: row += " "
            else: row += "."
        print(row)

def main():
    grid = [[1]*15]; grid += [[1]+[0]*13+[1] for _ in range(13)]; grid += [[1]*15]
    grid[3][3]=grid[3][4]=grid[7][8]=grid[7][9]=grid[10][5]=1
    dists = raycast(grid, 7.5, 7.5, 45, rays=50)
    render(dists, 12)
    print(f"Player at (7.5,7.5), facing 45°")

if __name__ == "__main__": main()
