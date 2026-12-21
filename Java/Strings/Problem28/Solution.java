// Problem link - https://www.geeksforgeeks.org/problems/min-number-of-flips3210/1
// Solution - https://www.youtube.com/watch?v=YB4oUR2Skfk


package Strings.Problem28;

public class Solution {
    public static Integer getMinOpsToConvert(String string) {
        /*
            Time complexity is O(n) and space complexity is O(1).
         */
        int startWithZero = 0;
        int startWithOne = 0;
        for (int i = 0; i < string.length(); i += 1) {
            if (string.charAt(i) == '0') {
                if (i % 2 == 0) {
                    startWithOne += 1;
                } else {
                    startWithZero += 1;
                }
            } else {
                if (i % 2 == 0) {
                    startWithZero += 1;
                } else {
                    startWithOne += 1;
                }
            }
        }
        return Math.min(startWithZero, startWithOne);
    }

    public static void main(String[] args) {
        System.out.println(getMinOpsToConvert("001"));
        System.out.println(getMinOpsToConvert("0001"));
        System.out.println(getMinOpsToConvert("0000"));
        System.out.println(getMinOpsToConvert("0001010111"));
    }
}
