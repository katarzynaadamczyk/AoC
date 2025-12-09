'''
Advent of Code 
2025 day 8
my solution to tasks


task 1 - brute force :) 
task 2 - 

'''

from collections import namedtuple
from typing import Generator
from math import sqrt
from functools import reduce
import time


def time_it(func):
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        print(f'time taken by {func.__name__} is {round(time.time()-start, 4)}')

        return result
    return wrapper

Point = namedtuple("Point", ['x', 'y'])

class Solution:
    def __init__(self, filename: str) -> None:
        '''
        initialize Solution
        '''
        self.filename = filename

    def get_data(self) -> Generator[Point, None, None]:
        '''
        parse data
        '''
        with open(self.filename, 'r') as my_file:
            for line in my_file:
                yield Point(*tuple(int(x) for x in line.strip().split(',')))

    @staticmethod
    def _count_field(point1: Point, point2: Point) -> int:
        return (abs(point1[0] - point2[0]) + 1) * (abs(point1[1] - point2[1]) + 1)

    @time_it
    def solution_1(self) -> int:
        '''
        get result for task 1
        '''
        max_result_so_far = 0
        seen_points = set()
        for point1 in self.get_data():
            for point2 in seen_points:
                field = self._count_field(point1, point2)
                max_result_so_far = max(max_result_so_far, field)
            seen_points.add(point1)


        return max_result_so_far


    @time_it
    def solution_2(self) -> int:
        '''
        get result for task 2
        '''

        return -1


def main():
    print('TEST 1')
    sol = Solution('2025/Day_9/test.txt')
    print('TEST 1')
    print('test 1:', sol.solution_1(), 'should equal 50')
 #   print('test 2:', sol.solution_2(), 'should equal 25272')
    print('SOLUTION')
    sol = Solution('2025/Day_9/task.txt')
    print('SOLUTION')
    print('Solution 1:', sol.solution_1())
 #   print('Solution 2:', sol.solution_2())
   


if __name__ == '__main__':
    main()

