class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        maxi = ""

        for i in range(len(number)):
            if number[i] == digit:
                s = number[:i] + number[i+1:]

                if s > maxi:
                    maxi = s

        return maxi