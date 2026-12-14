class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum = 0
        best_ans = nums[0]
        max_sum = nums[0]
        for i in range(1 , len(nums)) :
            v1 = nums[i]
            v2 = best_ans + nums[i]
            best_ans = max(v1 , v2)
            max_sum = max(best_ans , max_sum)
        return max_sum