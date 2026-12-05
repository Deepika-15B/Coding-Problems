class Solution(object):
    def removeAnagrams(self, words):
        res = []

        for i in words:
            key = "".join(sorted(i))

            if not res:
                res.append(i)
            else:
                prev = "".join(sorted(res[-1]))

                if key != prev:
                    res.append(i)

        return res


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna