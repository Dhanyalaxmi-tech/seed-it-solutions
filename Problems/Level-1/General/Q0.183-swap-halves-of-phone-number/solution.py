"""
Problem: Q0.183 - Swap Halves of Phone Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    n=input()
    if len(n)==12:
      n=n[2:]
    mid=len(n)//2
    first=n[:mid]
    second=n[mid:]
    print(second+first)
    
      
    pass

if __name__ == '__main__':
    main()
