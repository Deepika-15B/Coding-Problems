class Solution(object):
    def groupAnagrams(self, strs):
        d = {}
        for i in strs:
            key = "".join(sorted(i))

            if key not in d:
                d[key] = []
            
            d[key].append(i) 

        return list(d.values())
        
        

# class Solution(object):
#     def groupAnagrams(self, strs):
#         d = {}

#         for i in strs:
#             key = "".join(sorted(i))

#             if key not in d:
#                 d[key] = []

#             d[key].append(i)

#         return list(d.values())


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna