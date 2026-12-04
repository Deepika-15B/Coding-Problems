class Solution(object):
    def sortPeople(self, names, heights):
        dict = {}
        for i in range(len(names)):
           dict[heights[i]] = names[i]
        
        sort_key = sorted(dict.keys(), reverse = True)

        result = []
        for i in sort_key:
            result.append(dict[i])
        
        return result
        
            

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna