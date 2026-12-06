class Solution(object):
    def isValid(self, s):
        stack = []
        for i in s:
            if i=='(' or i=='[' or i=='{' :
                stack.append(i)
            else:
                if not stack:
                    return False
                top = stack.pop()
                if i==')' and top!='(' or i==']' and top!='[' or i=='}' and top!='{':
                    return False

        return len(stack)==0


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna