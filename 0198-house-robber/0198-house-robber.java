class Solution {
    public int rob(int[] nums) {
        if(nums.length==1) return nums[0];

        int a = nums[0];
        int b = Math.max(nums[0],nums[1]);
        int c = 0;

        for(int i=2;i<nums.length;i++)
        {
            c  = Math.max(a+nums[i],b);
            a = b;
            b = c;
        }
        return b;
    }
}

// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna