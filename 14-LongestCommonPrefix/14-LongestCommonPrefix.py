# Last updated: 12/29/2026, 5:01:55 PM
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        sr = strs[0]
        for word in strs:
            while sr != "":
                if  word.startswith(sr) == False:
                    sr = sr[:-1]
                else: 
                    break
        return sr