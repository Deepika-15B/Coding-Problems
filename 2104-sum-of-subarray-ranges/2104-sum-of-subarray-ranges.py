class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        sum = 0
        for i in range(len(nums)):
            maxi = nums[i]
            mini = nums[i]
            for j in range(i,len(nums)):
                maxi = max(maxi,nums[j])
                mini = min(mini,nums[j])
                sum+= maxi - mini
        return sum


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna