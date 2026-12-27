class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        step = 0
        for i in range(len(commands)):
            if commands[i]=="DOWN":
                step+=n
            elif commands[i] =="RIGHT":
                step+=1
            elif commands[i] == "LEFT":
                step-=1
            elif commands[i]=="UP":
                step-=n
        return step

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna