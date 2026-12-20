package Arrays.Problem29;

import java.util.List;

public class OptimalSolution {
    public static Integer trapRainwater(List<Integer> arr) {
        /*
            Time complexity is O(n) and space complexity is O(1).
         */
        int leftMax = 0, rightMax = 0, total = 0, i = 0, j = arr.size() - 1;
        while (i < j) {
            // increasing height?
            if (arr.get(i) <= arr.get(j)) {
                // check if on left side we have a taller building than arr[i]? That's given by leftMax.
                if (leftMax > arr.get(i)) {
                    total += (leftMax - arr.get(i));
                } else {
                    leftMax = arr.get(i);
                }
                i += 1;
            } else {
                // decreasing height?
                // check if on right side we have a taller building than arr[j]? That's given by rightMax.
                if (rightMax > arr.get(j)) {
                    total += (rightMax - arr.get(j));
                } else {
                    rightMax = arr.get(j);
                }
                j -= 1;
            }
        }
        return total;
    }
}
