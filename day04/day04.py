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

def shortest_period(s):
    n = len(s)
    
    # number of possible period
    for m in range(1, n+1):
        pt = ['?']*m
        valid = True 

        # loop over s
        for i in range(n):
            if s[i] == '?':
                continue 
            
            if pt[i%m] == '?':
                pt[i%m] = s[i]
            elif pt[i%m] != s[i]:
                valid = False
                break

        if valid:
            return m

    return 0
        

def solution():
    fn = os.path.join(PATH, 'day04', 'input.txt')
    l = read_txt(fn)
    step = 0
    for e in l:
        if e:
            step += shortest_period(e)

    print(step)

def solution2():
    fn = os.path.join(PATH, 'day04', 'input.txt')
    l = read_txt(fn)
    step = 0
    s = ''
    for e in l:
        if e:
            s += e
    step += shortest_period(s)

    print(step)

solution2()

