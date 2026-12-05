class Solution:
    def climbStairs(self, n: int) -> int:

        if n <= 2:
            return n
        
        two_steps_back_ways = 1
        one_steps_back_ways = 2

        for step in range (3, n + 1):
            current_ways = one_steps_back_ways + two_steps_back_ways
            two_steps_back_ways = one_steps_back_ways
            one_steps_back_ways = current_ways
        
        return one_steps_back_ways
