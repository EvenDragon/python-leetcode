class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return(len(nums)-len(set(nums))>0)

# Сложность: O(n) по времени, O(n) по памяти
