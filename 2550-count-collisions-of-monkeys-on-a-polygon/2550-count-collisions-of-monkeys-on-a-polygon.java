
class Solution {
    public int monkeyMove(int n) {

        long MOD = 1000000007;
        long result = 1;
        long base = 2;

        while (n > 0) {

            if (n % 2 == 1) {
                result = (result * base) % MOD;
            }

            base = (base * base) % MOD;
            n = n / 2;
        }

        return (int)((result - 2 + MOD) % MOD);
    }
}


// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna