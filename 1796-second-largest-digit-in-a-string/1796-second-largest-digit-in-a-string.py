class Solution:
    def secondHighest(self, s: str) -> int:
        t = set()
        for i in s:
            if i.isdigit():
                t.add(i)
        sorted_t = sorted(t, reverse = True)

        l = list(sorted_t)
        if len(l)<2:
            return -1

        res = l[1]
        return int(res)


        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna