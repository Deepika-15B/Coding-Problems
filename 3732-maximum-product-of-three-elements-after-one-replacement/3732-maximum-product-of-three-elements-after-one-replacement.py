class Solution(object):
    def maxProduct(self, nums):
        if len(nums) == 3 and nums.count(0) >= 2:
            return 0
        fm = max(nums, key = abs)
        nums.remove(fm)
        sm = max(nums,key = abs)
        nums.remove(sm)
        tm = max(nums,key = abs)
        nums.remove(tm) 
        pr = fm * sm
        if(pr>0):
            res = pr*100000
        else:
            res = pr * -100000

        return res      


        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna