package StacksAndQueues.Problem25;

import java.util.ArrayList;
import java.util.List;

public class CircularQueue<T> {
    private List<T> arr;
    private Integer capacity;
    private Integer front;
    private Integer size;

    public CircularQueue(Integer capacity) {
        this.capacity = capacity;
        this.arr = new ArrayList<>();
        this.front = 0;
        this.size = 0;

        for (int i = 0; i < this.capacity; i += 1) {
            this.arr.add(null);
        }
    }

    public void enqueue(T x) {
        if (isFull()) {
            System.out.println("The queue is full.");
            return;
        }
        int idx = this.front + this.size;
        idx = idx % this.capacity;
        this.arr.set(idx, x);
        this.size += 1;
    }

    private boolean isFull() {
        return this.size >= this.capacity;
    }

    public T dequeue() {
        if (isEmpty()) {
            System.out.println("Nothing to dequeue, the queue is empty.");
            return null;
        }
        T item = this.arr.get(this.front);
        this.arr.set(this.front, null);
        this.front += 1;
        this.front = this.front % this.capacity;
        this.size -= 1;
        return item;
    }

    private boolean isEmpty() {
        return this.size.equals(0);
    }

    public T rear() {
        if (isEmpty()) {
            System.out.println("Nothing at rear end, the queue is empty.");
            return null;
        }
        return this.arr.get((this.front + this.size - 1) % this.capacity);
    }

    public T front() {
        if (isEmpty()) {
            System.out.println("Nothing at front, the queue is empty.");
            return null;
        }
        return this.arr.get(this.front);
    }
}
