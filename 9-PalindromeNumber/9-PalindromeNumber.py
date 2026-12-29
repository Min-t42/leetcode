# Last updated: 12/29/2026, 5:11:47 PM
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            result = False
        else:
            revers = str(x)[::-1]
            if x == int(revers):
                result = True
            else: 
                result = False
        return result
