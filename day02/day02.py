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
    fn = os.path.join(PATH, 'day02', 'input.txt')
    l = read_txt(fn)[0]
    mp = 'roygbv'
    search_region = 'roygbv'
    step = 0
    for s in l:
        pos = search_region.index(s)
        # prevent finding the current one
        if pos == 0:
            pos = 6
        step += pos
        search_region = search_region[pos:]+mp

    print(step)

def solution2():
    fn = os.path.join(PATH, 'day02', 'input.txt')
    l = read_txt(fn)[0]
    # rearrange 
    freq = collections.Counter(l)
    longest_order = 'rvbgyo'
    l = ''
    for lo in longest_order:
        l += freq[lo]*lo

    # walk
    mp = 'roygbv'
    search_region = 'roygbv'
    step = 0
    for s in l:
        pos = search_region.index(s)
        # prevent finding the current one
        if pos == 0:
            pos = 6
        step += pos
        search_region = search_region[pos:]+mp

    print(step)

solution2()

