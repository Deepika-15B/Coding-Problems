import math
class Solution(object):
    def pickGifts(self, gifts, k):
        for i in range(k):
            idx = gifts.index(max(gifts))
            gifts[idx] = int(math.sqrt(max(gifts)))
        
        s = sum(gifts)
        return s

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna