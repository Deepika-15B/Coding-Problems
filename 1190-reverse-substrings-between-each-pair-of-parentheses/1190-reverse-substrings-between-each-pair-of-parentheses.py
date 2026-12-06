class Solution(object):
    def reverseParentheses(self, s):
        stack = []
    
        for i in s:
            if i!=')':
                stack.append(i)

            if i==')':
                l = []
                while stack[-1]!='(':
                    l.append(stack.pop())
                stack.pop()
               
                for j in l:
                    stack.append(j)

        return "".join(stack)


       

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna