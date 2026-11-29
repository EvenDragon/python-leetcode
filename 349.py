class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        return list(set(nums1) & set(nums2))

# Сложность: O(n + m) по времени, O(n + m) по памяти
