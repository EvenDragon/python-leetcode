from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = defaultdict(list)
        for i in strs:
            c = ''.join(sorted(i))
            d[c].append(i)
        return list(d.values())

# Сложность: O(n * L * log L) по времени, O(n * L) по памяти
