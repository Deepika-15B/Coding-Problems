
import java.util.*;

class Solution {
    public int minStoneSum(int[] piles, int k) {

        PriorityQueue<Integer> pq =
            new PriorityQueue<>(Collections.reverseOrder());

        int sum = 0;

        // Add elements to max heap
        for (int i = 0; i < piles.length; i++) {
            pq.add(piles[i]);
            sum += piles[i];
        }

        for (int i = 0; i < k; i++) {

            int maxi = pq.poll();

            int removed = maxi / 2;

            int remaining = maxi - removed;

            sum -= removed;

            pq.add(remaining);
        }

        return sum;
    }
}


// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna