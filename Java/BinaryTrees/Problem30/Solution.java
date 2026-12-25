// Problem link - https://www.geeksforgeeks.org/dsa/print-k-sum-paths-binary-tree/
// Solution - https://www.youtube.com/watch?v=_Ng486jJu80


package BinaryTrees.Problem30;


import java.util.ArrayList;
import java.util.List;

class Node {
    public Integer data;
    public Node left, right;

    public Node(Integer data) {
        this.data = data;
        this.left = this.right = null;
    }
}


public class Solution {
    public static void printKSumPaths(Node root, Integer k) {
        /*
            Time complexity is O(n^2) and space complexity is O(n).
         */
        List<Integer> paths = new ArrayList<>();
        solve(root, paths, k);
    }

    private static void solve(Node root, List<Integer> paths, Integer k) {
        if (root == null) return;
        paths.add(root.data);
        solve(root.left, paths, k);
        solve(root.right, paths, k);

        int f = 0;
        for (int i = paths.size() - 1; i >= 0; i -= 1) {
            f += paths.get(i);
            if (f == k) {
                for (int j = i; j <= paths.size() - 1; j += 1) {
                    System.out.printf("%d ", paths.get(j));
                }
                System.out.println();
            }
        }
        paths.removeLast();
    }

    public static void main(String[] args) {
    /*
              1
            /   \
           3     -1
          / \    / \
         2   1  4   5
            /  / \   \
           1  1   2   6
    */

        Node root = new Node(1);

        root.left = new Node(3);
        root.right = new Node(-1);

        root.left.left = new Node(2);
        root.left.right = new Node(1);

        root.left.right.left = new Node(1);

        root.right.left = new Node(4);
        root.right.right = new Node(5);

        root.right.left.left = new Node(1);
        root.right.left.right = new Node(2);

        root.right.right.right = new Node(6);

        int k = 5;

        System.out.println("Paths with sum " + k + ":");
        printKSumPaths(root, k);
    }
}
