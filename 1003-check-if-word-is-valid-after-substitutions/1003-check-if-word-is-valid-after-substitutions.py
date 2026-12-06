class Solution(object):
    def isValid(self, s):
        stack = []
        for i in s:
            stack.append(i)
            if len(stack)>=3 and stack[-3:]==['a','b','c']:
                stack.pop()
                stack.pop()
                stack.pop()

        return len(stack)==0

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna