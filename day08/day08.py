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
    fn = os.path.join(PATH, 'day08', 'input.txt')
    l = read_txt(fn)
    seed = l[0].split(" ")[1]
    start = int(l[1].split(" ")[2])
    ps_len = int(l[2].split(" ")[2])
    
    pos = 0
    while len(seed) < start + ps_len: 
        rev = seed[pos:pos+pos+1][::-1]
        seed += rev 
        pos += 1
        #print(seed, pos, len(seed), 5 + pos*(pos+1)//2)
    print(seed[start-1:start-1+ps_len])

def binary_search(start, seed_len):
    left = 0
    right = start 

    while left < right:
        mid = (left + right) >> 1
        
        total_length = seed_len + mid*(mid+1)//2
        
        # [left, right]
        if total_length > start:
            right = mid
        else:
            left = mid + 1

    return left 

def solution2():
    fn = os.path.join(PATH, 'day08', 'input.txt')
    l = read_txt(fn)
    seed = l[0].split(" ")[1]
    big_num = 100000000000000
    start = int(l[1].split(" ")[2]) + big_num
    ps_len = int(l[2].split(" ")[2]) 
    
    # finding the right iteration 
    # len(seed) + n*(n-1)/2 <= start < len(seed) + n*(n+1)/2 -> find n  
    n = binary_search(start, len(seed))
    
    # map n with original seed chars 
    # print(start, ps_len)
    # print(len(seed), n*(n+1)//2)
    
    # n = 4 
    # len(seed) = 5
    # L = 5 + 4*5//2 = 15
    # start = 5 + n(n-1) =  5 + 3*4//2 =  11  
    # end = start + n - 1 = 
    # a b c d e a c b e d c | c a e d 
    # 0 1 2 3 4 5 6         | 6 5 4 3 
    #                       | 0 1 2 3
    #                       | 11 12 13 14 
    
    # 11->6->2->c 
    # 14 - 11 = 3 
    # starting = 3 -> n - 1
    # p = 3 + 3 = 6 
    res = '' 
    for s in range(start-1, start + ps_len-1):
        p = s 

        while p >= len(seed):
            n = binary_search(p, len(seed))

            start_idx = len(seed) + n*(n-1)//2 
            end_idx= start_idx + n - 1 
            d = end_idx - p
            original_start = n - 1 

            # reverse 
            p = original_start + d
        
        res += seed[p]
    print(res, len(res))

solution2()

