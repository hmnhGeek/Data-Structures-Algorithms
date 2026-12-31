package PracticeSet1.Heap.Problem11;

public class Element implements Comparable<Element> {
    public Integer data;
    public Integer i, j;

    public Element(Integer data, Integer i, Integer j) {
        this.data = data;
        this.i = i;
        this.j = j;
    }

    @Override
    public int compareTo(Element o) {
        return this.data.compareTo(o.data);
    }
}
