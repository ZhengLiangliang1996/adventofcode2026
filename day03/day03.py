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


def solution():
    fn = os.path.join(PATH, 'day03', 'input.txt')
    l = read_txt(fn)
    m, n = len(l[0]), len(l)-1
    n_square = 0
    # allocate  
    for i in range(m):
        for j in range(n):
            if l[i][j] == '#':
                # search
                right_pos = []
                down_pos = []
                if i < m:
                    right_pos = [x-j for x in range(j+1, n) if l[i][x] == '#']
                   
                if j < n:
                    down_pos = [y-i for y in range(i+1, m) if l[y][j] == '#']
                
                possible_sets = list(set(right_pos).intersection(down_pos))
                # infer diagnal 
                for s in possible_sets:
                    if l[i+s][j+s] == '#':
                        #print((i, j), (i+s, j), (i, j+s), (i+s, j+s))
                        n_square += 1
    print(n_square)

def solution2():
    fn = os.path.join(PATH, 'day03', 'input.txt')
    l = read_txt(fn)
    m, n = len(l[0]), len(l)-1
    n_square = 0
    # search for normal square
    for i in range(m):
        for j in range(n):
            if l[i][j] == '#':
                # search
                right_pos = []
                down_pos = []
                if i < m:
                    right_pos = [x-j for x in range(j+1, n) if l[i][x] == '#']
                   
                if j < n:
                    down_pos = [y-i for y in range(i+1, m) if l[y][j] == '#']
                
                possible_sets = list(set(right_pos).intersection(down_pos))
                # infer diagnal 
                for s in possible_sets:
                    if l[i+s][j+s] == '#':
                        #print((i, j), (i+s, j), (i, j+s), (i+s, j+s))
                        n_square += 1
    print(n_square)

    # search for rotated square
    for i in range(m):
        for j in range(n):
            if l[i][j] == '#':
                # brute force search right
                for x in range(i+1, m):
                    for y in range(j+1, n):
                        if l[x][y] == '#':
                            slo_x, slo_y = x-i, y-j
                            # check for other 2 points 
                            x1, y1 = i+slo_y, j-slo_x
                            x2, y2 = x+slo_y, y-slo_x
                            if 0 <= x1 < m and 0 <= x2 < m and 0 <= y1 <n and 0 <= y2 <n and l[x1][y1] == '#' and l[x2][y2] == '#':
                                n_square += 1
    print(n_square)

solution2()

