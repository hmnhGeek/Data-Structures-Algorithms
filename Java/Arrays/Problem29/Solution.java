// Problem link - https://www.geeksforgeeks.org/problems/trapping-rain-water-1587115621/1
// Solution - https://www.youtube.com/watch?v=1_5VuquLbXg


package Arrays.Problem29;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Solution {
    public static void main(String[] args) {
        System.out.println("Better solution...");
        System.out.println(trapRainwater(
                List.of(3, 0, 1, 0, 4, 0, 2)));

        System.out.println(trapRainwater(
                List.of(3, 0, 2, 0, 4)));

        System.out.println(trapRainwater(
                List.of(1, 2, 3, 4)));

        System.out.println(trapRainwater(
                List.of(2, 1, 5, 3, 1, 0, 4)));

        System.out.println(trapRainwater(
                List.of(0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1)));

        System.out.println(trapRainwater(
                List.of(4, 2, 0, 3, 2, 5)));
        System.out.println();

        System.out.println("Optimal Solution...");

        System.out.println(OptimalSolution.trapRainwater(
                List.of(3, 0, 1, 0, 4, 0, 2)));

        System.out.println(OptimalSolution.trapRainwater(
                List.of(3, 0, 2, 0, 4)));

        System.out.println(OptimalSolution.trapRainwater(
                List.of(1, 2, 3, 4)));

        System.out.println(OptimalSolution.trapRainwater(
                List.of(2, 1, 5, 3, 1, 0, 4)));

        System.out.println(OptimalSolution.trapRainwater(
                List.of(0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1)));

        System.out.println(OptimalSolution.trapRainwater(
                List.of(4, 2, 0, 3, 2, 5)));
    }

    public static Integer trapRainwater(List<Integer> arr) {
        /*
            Time complexity is O(n) and space complexity is O(n).
         */
        List<Integer> leftSwap = new ArrayList<>();
        List<Integer> rightSwap = new ArrayList<>();
        updateSwap(arr, leftSwap, 0);
        updateSwap(arr, rightSwap, 1);
        Collections.reverse(rightSwap);
        List<Integer> waterHold = getActualHoldingWater(leftSwap, rightSwap);
        return getTotalAmntOfWaterStored(waterHold);
    }

    private static Integer getTotalAmntOfWaterStored(List<Integer> waterHold) {
        int sum = 0;
        for (int i = 0; i < waterHold.size(); i += 1) {
            sum += waterHold.get(i);
        }
        return sum;
    }

    private static List<Integer> getActualHoldingWater(List<Integer> leftSwap, List<Integer> rightSwap) {
        int n = leftSwap.size();
        List<Integer> result = new ArrayList<>();
        for (int i = 0; i < n; i += 1) {
            result.add(Math.min(leftSwap.get(i), rightSwap.get(i)));
        }
        return result;
    }

    private static void updateSwap(List<Integer> arr, List<Integer> swap, int swapDirection) {
        int currMax = 0;
        if (swapDirection == 0) {
            // left to right swap
            for (int i = 0; i < arr.size(); i += 1) {
                if (arr.get(i) > currMax) {
                    swap.add(0);
                    currMax = arr.get(i);
                } else {
                    swap.add(currMax - arr.get(i));
                }
            }
        } else {
            // right to left swap
            for (int i = arr.size() - 1; i >= 0; i -= 1) {
                if (arr.get(i) > currMax) {
                    swap.add(0);
                    currMax = arr.get(i);
                } else {
                    swap.add(currMax - arr.get(i));
                }
            }
        }
    }
}
