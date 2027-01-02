# Last updated: 1/2/2027, 4:16:33 PM
class Solution:
    def mySqrt(self, x: int) -> int:
        i = 0
        while True:
            if i * i <= x and (i + 1) * (i + 1) > x:
                return i
            i += 1