from typing import List

class Solution:
    def minBulbs(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark coverage of existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1
                diff[r + 1] -= 1

        ans = 0
        coverage = 0
        i = 0

        while i < n:
            coverage += diff[i]

            if coverage > 0:
                i += 1
            else:
                ans += 1

                # Place additional bulb at i + 1
                pos = min(n - 1, i + 1)

                l = max(0, pos - 1)
                r = min(n - 1, pos + 1)

                diff[l] += 1
                diff[r + 1] -= 1

                # Update coverage for current position
                coverage += 1
                i += 1

        return ans
