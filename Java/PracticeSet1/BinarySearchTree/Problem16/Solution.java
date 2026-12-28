// Problem link - https://www.geeksforgeeks.org/problems/count-bst-nodes-that-lie-in-a-given-range/1


package PracticeSet1.BinarySearchTree.Problem16;

import java.util.Arrays;
import java.util.List;

public class Solution {
    public static void main(String[] args) {
        // Example 1
        test(5, 45, 10, 5, 50, 1, 40, 100);
        test(10, 100, 10, 5, 50, 1, 40, 100);

        // Example 2
        test(23, 95, 1, 2, 3);

        // Example 3
        test(7, 15, 10, 5, 15, 3, 7, 18);

        // Example 4
        test(6, 10, 10, 5, 15, 3, 7, 13, 18, 1, 6);
    }

    public static void test(int low, int high, Integer...args) {
        BinarySearchTree<Integer> bst = new BinarySearchTree<>(args);
        System.out.println(getCountOfNodesInRange(bst, low, high));
    }

    public static Integer getCountOfNodesInRange(BinarySearchTree<Integer> bst, int low, int high) {
        /*
            Time complexity is O(n) and space complexity is O(log(n)).
         */
        if (bst.root == null) return null;
        List<Integer> count = Arrays.asList(0);
        solve(bst.root, low, high, count);
        return count.getFirst();
    }

    private static void solve(Node<Integer> root, int low, int high, List<Integer> count) {
        if (root == null) return;
        if (low > high) return;
        if (root.data >= low && root.data <= high) {
            count.set(0, count.getFirst() + 1);
        }
        solve(root.left, low, Math.min(root.data, high), count);
        solve(root.right, Math.max(root.data, low), high, count);
    }
}
