#! /usr/bin/env python3
# -*- coding: utf-8 -*-
# vim:fenc=utf-8
#
# Copyright © 2026 liangliang <liangliang@Liangliangs-Air.home>
#
# Distributed under terms of the MIT license.

import os
import collections 

PATH = '/Users/liangliang/Desktop/adventofcode2026'

def read_txt(filename):
    with open(filename) as file:
        lines = file.read().split('\n')

    return lines

def bfs(s_x, s_y, e_x, e_y, l, m, n):
    # this will return the shortest path to the end point
    q = collections.deque([(s_x, s_y, 0)])
    visited = set((s_x, s_y))
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    step = 100000 
    while q:
        x, y, s = q.popleft()

        for (dx, dy) in directions:
            
            nx = x + dx
            ny = y + dy
            if 0 <= nx < m and 0 <= ny < n and (nx, ny) not in visited:
                if l[nx][ny] == '.':
                    visited.add((nx, ny))
                    q.append((nx, ny, s+1))
                elif nx == e_x and ny == e_y:
                    return s+1
    
    return step


def bfs2(robot_coors, l, m, n):
    # this will return the shortest path to the end point
    q = collections.deque([(robot_coors, '')])
    visited = {tuple(robot_coors)}
    directions = {
            'D': (1, 0), 
            "U": (-1, 0), 
            "R": (0, 1),
            "L": (0, -1)
    }


    while q:
        curr_robot_coors, path = q.popleft()
        
        # only if all reach S at the same time
        if all(l[x][y] == 'S' for x,y in curr_robot_coors):
            return path
        

        for p, (dx,dy) in directions.items():
            new_coors = []
            
            for (x, y) in curr_robot_coors:
                nx = x + dx
                ny = y + dy
            
                # it's never going to reach outside as # surraround 
                if l[nx][ny] == '#':
                    new_coors.append((x, y))
                else:
                    new_coors.append((nx, ny))

            if tuple(new_coors) not in visited:
                visited.add(tuple(new_coors))
                q.append((new_coors, path+p))
             
    return None


def solution():
    fn = os.path.join(PATH, 'day10', 'input.txt')
    l = read_txt(fn)
    l = [list(li) for li in l]
    regions, region = [], []
    for li in l:
        if li:
            region.append(li)
        else:
            regions.append(region)
            region = []

    steps = [] 

    for l in regions:
        m, n = len(l), len(l[0])
        robot_coors = []
        shelter_coors = []
        # find all the robot:
        for x in range(m):
            for y in range(n):
                if l[x][y] == 'S':
                    shelter_coors.append((x, y))
                elif l[x][y] == '@':
                    robot_coors.append((x,y))
    
        taken = set()
        shortests = []
        for (x, y) in robot_coors:
            step = 100000000 
            shortest_coor = (-1, -1)
            for (dx, dy) in shelter_coors:
                curr_step = bfs(x, y, dx, dy, l, m, n)
                if curr_step < step:
                    step = curr_step
            taken.add(shortest_coor)
            shortests.append(step)
        
        steps.append(sum(shortests))
    
    res = 1 
    for s in steps:
        res *= s

    print(res)


def solution2():
    fn = os.path.join(PATH, 'day10', 'input.txt')
    l = read_txt(fn)
    l = [list(li) for li in l]
    regions, region = [], []
    for li in l:
        if li:
            region.append(li)
        else:
            regions.append(region)
            region = []

    steps = [] 
    
    for l in regions[1:2]:
        m, n = len(l), len(l[0])
        robot_coors = []
        # find all the robot:
        for x in range(m):
            for y in range(n):
                if l[x][y] == '@':
                    robot_coors.append((x,y))
    
        s = bfs2(robot_coors,  l, m, n)
        
        steps.append(len(s))

    res = 1 
    for s in steps:
        res *= s

    print(res)


solution2()

