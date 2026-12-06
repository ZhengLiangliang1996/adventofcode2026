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

def bfs(node, grid):
    visited = {node}
    q = collections.deque([(node, 0)])
    step = 0

    while q:
        current, distance = q.popleft()
        step = max(step, distance) 
        for g in grid[current]:
            if g not in visited:
                visited.add(g)
                q.append((g, distance + 1))
    return step 

def bfs_coordinate_reconstruct(middle, grid):
    # initialize 4 points 
    neigbors = list(grid[middle])
    left = neigbors[0]
    pos = {middle: (0, 0)}
    pos[left] = (-1, 0)
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    for g in neigbors[1:]:
        common = grid[g] & grid[left]

        # if common is middle, then assign right coordinate 
        if common == {middle}:
            pos[g] = (1, 0)
        elif (0, 1) not in pos.values():
            pos[g] = (0, 1)
        else:
            pos[g] = (0, -1)
    
    q = collections.deque(pos.keys())
    ocupied = set(pos.values())

    while q:
        cur = q.popleft()

        for g in grid[cur]:
            if g in pos:
                continue 
            
            # assign based on neigbor coordinate 
            known = grid[g] & pos.keys()
            candidates = []
            for k in known: 
                x, y = pos[k]
                possible = {(x+dx, y+dy) for dx, dy in directions}
                candidates.append(possible)

            valid = set.intersection(*candidates) - ocupied

            if len(valid) == 1:
                coor = valid.pop()
                pos[g] = coor
                ocupied.add(coor)
                q.append(g)

    return pos 


def solution():
    fn = os.path.join(PATH, 'day06', 'input.txt')
    l = read_txt(fn)
    grid = collections.defaultdict(set)
    for li in l:
        if li:
            # parse 
            li_parsed = li.split("-")
            a = li_parsed[1].split(",")
            combined = [li_parsed[0]] + li_parsed[1].split(",")
            for i in range(1, len(combined)):
                grid[combined[0]].add(combined[i])
                grid[combined[i]].add(combined[0])
    
    #bfs to get the node travel with least step is the middle  
    shortest = 1000000
    middle = -1 
    for k in grid.keys():
        s = bfs(k, grid)
        if s < shortest:
            shortest = s
            middle = k

    print(middle, grid[middle])


def solution2():
    fn = os.path.join(PATH, 'day06', 'input.txt')
    l = read_txt(fn)
    grid = collections.defaultdict(set)
    for li in l:
        if li:
            # parse 
            li_parsed = li.split("-")
            a = li_parsed[1].split(",")
            combined = [li_parsed[0]] + li_parsed[1].split(",")
            for i in range(1, len(combined)):
                grid[combined[0]].add(combined[i])
                grid[combined[i]].add(combined[0])
    #bfs to get the node travel with least step is the middle  
    shortest = 1000000
    middle = -1 
    for k in grid.keys():
        s = bfs(k, grid)
        if s < shortest:
            shortest = s
            middle = k

    pos = bfs_coordinate_reconstruct(middle, grid)
    
    ground_truth = {'1': (47, 30), '2': (29, 59), '3':(56, 35)}

    # transform based on light 1,2,3
    transformation = [
            lambda x, y : (x, y),
            lambda x, y : (-x, y),
            lambda x, y : (x, -y),
            lambda x, y : (-x, -y),
            lambda x, y : (y, x),
            lambda x, y : (-y, x),
            lambda x, y : (y, -x),
            lambda x, y : (-y, -x)
    ]
    
    # search for the right transformation 
    for t in transformation:
        x, y = t(*pos['1'])

        dx = ground_truth['1'][0] - x
        dy = ground_truth['1'][1] - y

        new_pos = {}

        for n, (x, y) in pos.items():
            tx, ty = t(x, y)
            new_pos[n] = (tx + dx, ty + dy)

        if all(new_pos[k] == ground_truth[k] for k in ground_truth.keys()):
            print(new_pos['2026'])

solution2()

