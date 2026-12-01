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
    fn = os.path.join(PATH, 'day01', 'input.txt')
    l = read_txt(fn)
    freq = collections.Counter(l).most_common(3)
    # solution 2 [-3]
    res = 1
    for k, _ in freq:
        if k:
            res *= int(k)
    
    print(res)

solution()

