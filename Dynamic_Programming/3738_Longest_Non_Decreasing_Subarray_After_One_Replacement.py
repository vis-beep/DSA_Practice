
class Solution:
    def longestSubarray(self, nums):
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Calculate non-decreasing lengths from left
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Calculate non-decreasing lengths from right
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        # Try replacing each element
        for i in range(n):

            l = left[i - 1] if i > 0 else 0
            r = right[i + 1] if i < n - 1 else 0

            # Replace with a value that extends either side
            ans = max(ans, l + 1, r + 1)

            # Check whether both sides can be connected
            if i > 0 and i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, l + 1 + r)

        return ans
