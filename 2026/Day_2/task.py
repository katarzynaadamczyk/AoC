'''
Advent of Code 
2026 day 2
my solution to tasks

task 1&2 - circle


'''
from collections import Counter

import time

def time_it(func):
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        print(f'time taken by {func.__name__} is {round(time.time()-start, 4)}')

        return result
    return wrapper


class Solution:
    __slots__ = ["_actual_state", "command", "waypoints", "length"]

    def __init__(self, filename: str) -> None:
        '''
        initialize Solution
        '''
        self.waypoints = "roygbv"
        self.length = len(self.waypoints)
        self.command = self.get_data(filename)
        self._actual_state = 0

    def get_data(self, filename: str) -> str:
        with open(filename, 'r') as my_file:
            return my_file.readline().strip()

    @time_it
    def solution_1(self) -> int:
        '''
        get result for task 1
        '''
        result = 0
        for char in self.command:
            new_state = self.waypoints.find(char)
            if new_state == self._actual_state:
                result += self.length
            elif new_state > self._actual_state:
                result += (new_state - self._actual_state)
            else: # new_state > self._actual_state
                result += new_state + (self.length - self._actual_state)
            self._actual_state = new_state
        return result


    @time_it
    def solution_2(self) -> int:
        '''
        get result for task 2
        '''
        c = Counter(self.command)
        self._actual_state = 0
        multiplier = self.length
        result = 0
        while c:
            while (char := self.waypoints[self._actual_state]) not in c:
                multiplier -= 1
                self._actual_state = (self._actual_state - 1) % self.length
            result += (c[char] - 1) * self.length + multiplier
            multiplier = self.length
            del c[char]


        return result

def main():
    print('TEST')
    sol = Solution('2026/Day_2/test_1.txt')
    print('test 1:', sol.solution_1(), 'should equal 16')
    sol = Solution('2026/Day_2/test_2.txt')
    print('test 2:', sol.solution_1(), 'should equal 11')
    sol = Solution('2026/Day_2/test_3.txt')
    print('test 3:', sol.solution_1(), 'should equal 30')
    sol = Solution('2026/Day_2/test_4.txt')
    print('test 4:', sol.solution_1(), 'should equal 35')
  #  print('test 2:', sol.solution_2(), 'should equal 193050')
    print('SOLUTION')
    sol = Solution('2026/Day_2/task.txt')
    print('SOLUTION')
    print('Solution 1:', sol.solution_1())
    print('Solution 2:', sol.solution_2())
   


if __name__ == '__main__':
    main()
