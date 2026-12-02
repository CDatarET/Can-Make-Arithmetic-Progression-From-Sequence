class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        s = sorted(arr)
        gap = s[1] - s[0]
        for i in range(1, len(s) - 1):
            if s[i + 1] - s[i] != gap:
                return False
        
        return True
