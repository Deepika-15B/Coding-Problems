class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        map  = {}
        s = "abcdefghijklmnopqrstuvwxyz"
        i = 0
        for ch in key:
            if ch!=' ' and ch not in map:
                map[ch] = s[i]
                i+=1
        
        res = ""
        for ch in message:
            if ch==" ":
                res+=" "
            else:
                res+=map[ch]
        
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna