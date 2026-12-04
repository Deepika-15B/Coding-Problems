class Solution(object):
    def divideArray(self, nums):
        d = {}
        for i in nums:
            d[i] = d.get(i,0)+1
        
        for i in d.values():
            if i%2 != 0:
                return False
            
        return True
        
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna