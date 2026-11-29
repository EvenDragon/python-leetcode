class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        s = 0
        for i in nums:
            s ^= i
        return s
#funny one xD

# Сложность: O(n) по времени, O(1) по памяти
