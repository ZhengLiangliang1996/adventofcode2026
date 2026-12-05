#! /usr/bin/env python3
# -*- coding: utf-8 -*-
# vim:fenc=utf-8
#
# Copyright © 2026 liangliang <liangliang@Liangliangs-Air.home>
#
# Distributed under terms of the MIT license.

import os
import collections
from itertools import product 

PATH = '/Users/liangliang/Desktop/adventofcode2026'

def read_txt(filename):
    with open(filename) as file:
        lines = file.read().split('\n')

    return lines

def operation_act(l):
    res = 0
    for li in l:
        if '*' in li:
            res *= int(li[2])
        elif '/' in li:
            res //= int(li[2])
        elif '->' in li:
            res = int(str(res).replace(li[1], li[4]))
        elif 'oct' in li:
            if res == 0:
                continue
            else:
                res = int(oct(res)[2:])
        elif 'bksp' in li:
            if res == 0:
                continue
            elif len(str(res)) == 1:
                res = 0
            else:
                res = int(str(res)[:-1])
        else:
            if res == 0:
                res = int(li[1])
            else:
                res = int(str(res)+(li[1]))

    return res

def operation_act2(res, li):
    xres = 0
    if '*' in li:
        xres = res * int(li[2])
    elif '/' in li:
        xres = res // int(li[2])
    elif '->' in li:
        xres = int(str(res).replace(li[1], li[4]))
    elif 'oct' in li:
        if res != 0:
            xres = int(oct(res)[2:])
    elif 'bksp' in li:
        xres = res // 10 
    else:
        xres = res*10 + int(li[1])

    if xres > 9999:
        return res 

    return xres

def solution():
    fn = os.path.join(PATH, 'day05', 'input.txt')
    l = read_txt(fn)[0]
    opers = l.split(' ')
    print(opers)
    res1 = set()
    for t in range(1, 4):
        for cb in product(opers, repeat=t):
            res1.add(operation_act(cb))
    print(sum(res1))
    #print(sum(list(res1)))

def solution2():
    fn = os.path.join(PATH, 'day05', 'input.txt')
    l = read_txt(fn)[0]
    opers = l.split(' ')
    print(opers)
    res1 = set()
    # bfs 
    q = [0]
    visited = {0}

    while q:
        current = q.pop()

        for li in opers:
            next_node = operation_act2(current, li)

            if next_node not in visited:
                visited.add(next_node)
                q.append(next_node)

        #print(res1)
    print(sum(visited))
    #print(sum(list(res1)))

solution2()
