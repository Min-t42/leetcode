# Last updated: 1/2/2027, 4:55:00 PM
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0
        i = 1
        while i < len(nums):
            if nums[k] == nums[i]:
                nums.pop(k)
                continue
            i += 1
            k += 1
        return len(nums)
