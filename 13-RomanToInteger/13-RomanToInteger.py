# Last updated: 12/29/2026, 2:43:56 PM
class Solution(object):
    def romanToInt(self, s):
        # добавляем вспомогательный массив который будет хранить числа
        nums = []
        for item in s:
            # "переводим" римские числа
            match item:
                case "I":
                    nums.append(1)
                case "V":
                    nums.append(5)
                case "X":
                    nums.append(10)
                case "L":
                    nums.append(50)
                case "C":
                    nums.append(100)
                case "D":
                    nums.append(500)
                case "M":
                    nums.append(1000)

        result = 0
        # для каждого переведённого числа проверяем есть ли следующее и больше оно или меньше
        for i in range(len(nums)):
            if i + 1 < len(nums) and nums[i] < nums[i + 1]:
                result -= nums[i]
            else:
                result += nums[i]

        return result

