
class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        current = 0
        total = 0

        for i, ch in enumerate(s):
            current += i - last.get(ch, -1)
            last[ch] = i
            total += current

        return total
