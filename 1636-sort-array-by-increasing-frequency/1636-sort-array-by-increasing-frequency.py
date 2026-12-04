class Solution(object):
    def frequencySort(self, nums):
        d = {}
        for i in nums:
            d[i] = d.get(i,0)+1
        
        sort_value = sorted(d.keys(), key=lambda x:(d[x],-x) )

        res = []

        for i in sort_value:
            for j in range (d[i]):
                res.append(i)

        return res

            
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna