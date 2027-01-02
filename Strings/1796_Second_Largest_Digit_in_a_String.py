
class Solution:
    def secondHighest(self, s: str) -> int:
        digits = sorted(set(int(ch) for ch in s if ch.isdigit()), reverse=True)

        if len(digits) < 2:
            return -1

        return digits[1]
