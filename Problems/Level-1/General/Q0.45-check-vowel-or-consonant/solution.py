"""
Problem: Q0.45 - Check Vowel or Consonant
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-19
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    ch=input().lower()
    if ch in "aeiou":
      print("Vowel")
    else:
      print("Consonant")
    pass

if __name__ == '__main__':
    main()
