class Solution(object):
    def isSumEqual(self, firstWord, secondWord, targetWord):
        num1 = ""
        num2 = ""
        num3 = ""
        for i in range(len(firstWord)):
            num1+= str(ord(firstWord[i])-ord('a'))
        
        for i in range(len(secondWord)):
            num2+=str(ord(secondWord[i])-ord('a'))
        
        for i in range(len(targetWord)):
            num3+=str(ord(targetWord[i])-ord('a'))
    
        if int(num1)+int(num2)==int(num3):
            return True
        else:
            return False
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna