// Problem link - https://www.spoj.com/problems/EKO/


package SearchingAndSorting.Problem26;

import java.util.Arrays;
import java.util.Collections;
import java.util.List;

public class Solution {
    public static void main(String[] args) {
        System.out.println(getMaxHeight(Arrays.asList(20, 15, 10, 17), 7));
        System.out.println(getMaxHeight(Arrays.asList(4, 42, 40, 26, 46), 20));
    }

    public static Integer getMaxHeight(List<Integer> arr, Integer woodAmt) {
        /*
            Time complexity is O(n * log(max)) and space complexity is O(1).
         */
        if (woodAmt < 0) return null;
        int low = 0;
        int high = Collections.max(arr);
        while (low <= high) {
            int mid = (low + (high - low)/2);
            int collected = getCollectedWoodAmount(arr, mid);
            if (collected >= woodAmt) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return high;
    }

    private static int getCollectedWoodAmount(List<Integer> arr, int mid) {
        int res = 0;
        for (int i = 0; i < arr.size(); i += 1) {
            if (arr.get(i) > mid) {
                res += (arr.get(i) - mid);
            }
        }
        return res;
    }
}
