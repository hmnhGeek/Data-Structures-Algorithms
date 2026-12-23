package LinkedLists.Problem35;


class Node<T> {
    public T data;
    public Node<T> next;

    public Node(T data) {
        this.data = data;
        this.next = null;
    }
}


public class LinkedList<T> {
    public Node<T> head, tail;
    public Integer length;

    public LinkedList(T...args) {
        this.head = this.tail = null;
        this.length = 0;
        for (T x : args) {
            push(x);
        }
    }

    private void push(T x) {
        Node<T> node = new Node<>(x);
        if (this.length.equals(0)) {
            this.head = this.tail = node;
        } else {
            this.tail.next = node;
            this.tail = node;
        }
        this.length += 1;
    }

    @Override
    public String toString() {
        if (this.length.equals(0)) return "[]";
        Node<T> curr = this.head;
        StringBuilder sb = new StringBuilder("[");
        while (curr != this.tail) {
            sb.append(String.format("%s, ", curr.data));
            curr = curr.next;
        }
        sb.append(String.format("%s]", this.tail.data));
        return sb.toString();
    }
}
