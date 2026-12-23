// Problem link - https://www.geeksforgeeks.org/problems/nth-node-from-end-of-linked-list/1


package LinkedLists.Problem35;

public class Solution {
    public static void main(String[] args) {
        test(2, 1, 2, 3, 4, 5, 6, 7, 8, 9);
        test(3, 10, 20, 30, 40, 50, 60);
    }

    private static void test(Integer k, Integer...args) {
        LinkedList<Integer> linkedList = new LinkedList<>(args);
        System.out.println(getKthFromEnd(linkedList, k));
    }

    public static Integer getKthFromEnd(LinkedList<Integer> linkedList, Integer k) {
        /*
            Time complexity is O(n) and space complexity is O(1).
         */
        int n = linkedList.length;
        if (k > n) return null;
        int i = n - k + 1;
        Node<Integer> curr = linkedList.head;
        int counter = 0;
        while (counter != i - 1) {
            curr = curr.next;
            counter += 1;
        }
        return curr.data;
    }
}
