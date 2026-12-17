
from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]

        left = [1] * (n - 1)
        right = [1] * (n - 1)

        for i in range(1, n - 1):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 3, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        ans = 2

        # Without replacement
        ans = max(ans, max(left) + 1)

        # Replace first or last element
        ans = max(ans, max(right[1:]) + 2)
        ans = max(ans, max(left[:-1]) + 2)

        # Replace an element in the middle
        for k in range(1, n - 1):
            d = nums[k + 1] - nums[k - 1]

            if d % 2 != 0:
                continue

            d //= 2

            l = 0
            r = 0

            if k >= 2 and diff[k - 2] == d:
                l = left[k - 2]

            if k + 1 < n - 1 and diff[k + 1] == d:
                r = right[k + 1]

            ans = max(ans, l + r + 3)

        return ans
