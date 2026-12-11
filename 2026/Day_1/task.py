'''
Advent of Code 
2026 day 1
my solution to tasks

task 1&2 - collections.Counter + functools.reduce


'''
from typing import Generator

from collections import Counter
from functools import reduce
import time

def time_it(func):
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        print(f'time taken by {func.__name__} is {round(time.time()-start, 4)}')

        return result
    return wrapper


class Solution:

    def __init__(self, filename: str) -> None:
        '''
        initialize Solution
        '''
        self.filename = filename

    def get_data(self) -> Generator[tuple[str, str], None, None]:
        '''
        parse data
        '''
        with open(self.filename, 'r') as my_file:
            for line in my_file:
                yield int(line.strip())

    @time_it
    def solution_1(self) -> int:
        '''
        get result for task 1
        '''
        c = Counter(self.get_data())


        return reduce(lambda a, b: a * b, (x[0] for x in c.most_common(3)))


    @time_it
    def solution_2(self) -> int:
        '''
        get result for task 2
        '''
        c = Counter(self.get_data())
                
        
        return reduce(lambda a, b: a * b, (x[0] for x in c.most_common()[-3:]))

def main():
    print('TEST 1')
    sol = Solution('2026/Day_1/test.txt')
    print('TEST 1')
    print('test 1:', sol.solution_1(), 'should equal 186276')
    print('test 2:', sol.solution_2(), 'should equal 193050')
    print('SOLUTION')
    sol = Solution('2026/Day_1/task.txt')
    print('SOLUTION')
    print('Solution 1:', sol.solution_1())
    print('Solution 2:', sol.solution_2())
   


if __name__ == '__main__':
    main()
