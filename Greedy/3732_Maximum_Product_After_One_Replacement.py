
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        n = len(nums)

        return max(
            100000 * nums[-1] * nums[-2],
            100000 * nums[0] * nums[1],
            -100000 * nums[0] * nums[-1],
            nums[-1] * nums[-2] * nums[-3],
            nums[0] * nums[1] * nums[-1]
        )
