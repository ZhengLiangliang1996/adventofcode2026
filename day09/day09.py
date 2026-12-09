#! /usr/bin/env python3
# -*- coding: utf-8 -*-
# vim:fenc=utf-8
#
# Copyright © 2026 liangliang <liangliang@Liangliangs-Air.home>
#
# Distributed under terms of the MIT license.

import os
import copy
import collections 

PATH = '/Users/liangliang/Desktop/adventofcode2026'

def read_txt(filename):
    with open(filename) as file:
        lines = file.read().split('\n')

    return lines


def bfs(coor1, coor2, l, m, n):
    q = collections.deque([(coor1, coor2)])
    visited = set()
    # infer based on 
    status = []
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    while q:
        (x, y) = q.popleft()
        if l[x][y] == '.':
             
            visited.add((x, y))
            
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n:
                    status.append(l[nx][ny])
                else:
                    status.append('#')

            up, down, left, right = status

            # connected scenario
            up_connected = up in ('F', '7', '|')
            down_connected = down in ('L', 'J', '|')
            left_connected = left in ('F', 'L', '-')
            right_connected = right in ('7', 'J', '-')

             # block scenario 
            up_blocked = up in ('#', 'L', 'J', '-')
            down_blocked = down in ('#', 'F', '7', '-')
            left_blocked = left in ('#', '7', 'J', '|')
            right_blocked = right in ('#', 'F', 'L', '|')
           
            if (up_blocked and left_blocked) or (
                down_connected and right_connected
            ):
                l[x][y] = 'F'
                continue

            if (up_blocked and right_blocked) or (
                down_connected and left_connected
            ):
                l[x][y] = '7'
                continue

            if (down_blocked and right_blocked) or (
                up_connected and left_connected
            ):
                l[x][y] = 'J'
                continue

            if (down_blocked and left_blocked) or (
                up_connected and right_connected
            ):
                l[x][y] = 'L'
                continue

            if (up_blocked and down_blocked) or (
                left_connected and right_connected
            ):
                l[x][y] = '-'
                continue

            if (left_blocked and right_blocked) or (
                up_connected and down_connected
            ):
                l[x][y] = '|'
                continue

                    
def solution():
    fn = os.path.join(PATH, 'day09', 'input.txt')
    l = read_txt(fn)[:-1]
    l = [list(row) for row in l]
    m, n = len(l), len(l[0])
    
    
    # rescan and infer after new ones are present until map is not updated
    l_pre = None 
    while l != l_pre:
        l_pre = copy.deepcopy(l)

        for x in range(len(l)):
            for y in range(len(l[0])):
                bfs(x, y, l, len(l), len(l[0]))

    ms = {
            '|':2,
            '-':3,
            'F':5,
            '7':7,
            'L':11,
            'J':13
        }
    
    res = 0
    for x in range(len(l)):
        for y in range(len(l[0])):
            if l[x][y] in ms.keys():
                res += ms[l[x][y]] * (1 + x + 1000* y)

    print(res)

# not working yet! 
def solution2():
    fn = os.path.join(PATH, 'day09', 'test.txt')
    l = read_txt(fn)[:-1]
    l = [list(row) for row in l]
    m, n = len(l), len(l[0])
    
    
    # rescan and infer after new ones are present until map is not updated
    l_pre = None 
    while l != l_pre:
        l_pre = copy.deepcopy(l)

        for x in range(len(l)):
            for y in range(len(l[0])):
                bfs(x, y, l, len(l), len(l[0]))

    # repair by brute search 
    ms = {
            '|':2,
            '-':3,
            'F':5,
            '7':7,
            'L':11,
            'J':13
        }

    original = copy.deepcopy(l)
    for m in ms.keys():
        l_pre = None
        l = original
        while l != l_pre:
            l_pre = copy.deepcopy(l)

            for x in range(len(l)):
                for y in range(len(l[0])):
                    if l[x][y] == '.':
                        l[x][y] = m
                        bfs(x, y, l, len(l), len(l[0]))
        
        # check if the graph is full
        if all(cell != '.' for row in l for cell in row):
            for li in l:
                print(li)
            break
    
    res = 0
    for x in range(len(l)):
        for y in range(len(l[0])):
            if l[x][y] in ms.keys():
                res += ms[l[x][y]] * (1 + x + 1000* y)

    print(res)

solution()

