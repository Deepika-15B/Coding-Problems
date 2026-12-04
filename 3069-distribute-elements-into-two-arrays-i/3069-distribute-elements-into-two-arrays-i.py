class Solution(object):
    def resultArray(self, nums):
        l1 = []
        l2 = []
        l1.append(nums[0])
        l2.append(nums[1])
        
        for i in range(2,len(nums)):
            if l1[-1]>l2[-1]:
                l1.append(nums[i])
            else:
                l2.append(nums[i])

        return l1+l2
            
        

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna