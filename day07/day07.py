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


def dfs(node, graph, known):
    if node in known:
        return known[node]

    info = graph[node]
    tp = info[0]
    
    if tp == 'at':
        _, x, y = info
    elif tp == 'from':
        _, dx, dy, refer = info 
        r_x, r_y = dfs(refer, graph, known)
        x, y = dx + r_x, dy+r_y
    elif tp == 'between':
        _, between_a, between_b = info
        a_x, a_y = dfs(between_a, graph, known)
        b_x, b_y = dfs(between_b, graph, known)

        x, y = (a_x + b_x) // 2, (a_y + b_y) // 2
    
    known[node] = (x, y)
    return x, y

# add backtracking
def dfs1(node, graph, known, visiting=None):
    if visiting is None:
        visiting = set()

    if node in known:
        return known[node]
    
    # save it as variables instead of return as None 
    if node not in graph:
        return {f'{node}_x':1, '{node}_y':1}
    
    visiting.add(node)
    
    for info  in graph[node]:

        tp = info[0]
    
        if tp == 'at':
            _, x, y = info
        elif tp == 'from':
            _, dx, dy, refer = info 
            r_x, r_y = dfs1(refer, graph, known, visiting)
            if r_x == None:
                continue
            x, y = dx + r_x, dy+r_y
        elif tp == 'between':
            _, between_a, between_b = info
            a_x, a_y = dfs1(between_a, graph, known, visiting)
            if a_x == None:
                continue 
            b_x, b_y = dfs1(between_b, graph, known, visiting)
            if b_x == None:
                continue

            x, y = (a_x + b_x) // 2, (a_y + b_y) // 2
        else:
            continue

        known[node] = (x, y)
        visiting.remove(node)
        return x, y

    visiting.remove(node)
    return None, None 

def solution():
    fn = os.path.join(PATH, 'day07', 'input.txt')
    l = read_txt(fn)
    graph = {}
    for li in l:
        if li:
            if 'is at' in li:
                li_splitted = li.split(' ')
                coors = tuple(map(int,li_splitted[-1].split(',')))
                graph[li_splitted[0]] = ('at', coors[0], coors[1])
            elif 'between' in li:
                li_splitted = li.split(' ')
                graph[li_splitted[0]] = ('between', li_splitted[-3], li_splitted[-1])
            elif 'from' in li:
                li_splitted = li.split(' ')
                coor = tuple(map(int, li_splitted[2].split(',')))
                graph[li_splitted[0]] = ('from', coor[0], coor[1], li_splitted[-1])

    
    x, y = dfs('X', graph, {})
    print(x, y)

def solution2():
    fn = os.path.join(PATH, 'day07', 'input.txt')
    l = read_txt(fn)
    graph = collections.defaultdict(list)
    for li in l:
        if li:
            if 'is at' in li:
                li_splitted = li.split(' ')
                coors = tuple(map(int,li_splitted[-1].split(',')))
                graph[li_splitted[0]].append(('at', coors[0], coors[1]))
            elif 'between' in li:
                li_splitted = li.split(' ')
                graph[li_splitted[0]].append(('between', li_splitted[-3], li_splitted[-1]))
            elif 'from' in li:
                li_splitted = li.split(' ')
                coor = tuple(map(int, li_splitted[2].split(',')))
                graph[li_splitted[0]].append(('from', coor[0], coor[1], li_splitted[-1]))

    # backtracking in case of dead end
    x, y = dfs1('X', graph, {})
    print(x, y)

solution2()

