// Problem link - https://www.geeksforgeeks.org/dsa/introduction-to-circular-queue/


package StacksAndQueues.Problem25;

public class Solution {
    public static void main(String[] args) {
        CircularQueue<Integer> queue = new CircularQueue<>(5);
        queue.enqueue(10);
        queue.enqueue(20);
        queue.enqueue(30);
        System.out.println(String.format("Front: %d, Rear: %d", queue.front(), queue.rear()));
        queue.dequeue();
        System.out.println(String.format("Front: %d, Rear: %d", queue.front(), queue.rear()));
        queue.enqueue(40);
        System.out.println(String.format("Front: %d, Rear: %d", queue.front(), queue.rear()));
    }
}
