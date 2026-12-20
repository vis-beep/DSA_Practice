
class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def calculate(is_max):
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (
                    i == n or
                    (nums[stack[-1]] < nums[i] if is_max
                     else nums[stack[-1]] > nums[i])
                ):
                    mid = stack.pop()

                    left = stack[-1] if stack else -1
                    right = i

                    count = (mid - left) * (right - mid)

                    total += nums[mid] * count

                if i < n:
                    stack.append(i)

            return total

        return calculate(True) - calculate(False)
