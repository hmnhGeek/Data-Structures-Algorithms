package PracticeSet1.Heap.Problem11;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class MinHeap<T extends Comparable<T>> implements Heap<T> {
    public List<T> heap;

    public MinHeap() {
        this.heap = new ArrayList<>();
    }

    @Override
    public List<T> getHeap() {
        return this.heap;
    }

    @Override
    public void heapifyUp(Integer startIndex) {
        if (startIndex == 0) return;
        Integer pi = getPi(startIndex);
        Integer lci = getLci(pi), rci = getRci(pi);
        Integer mci = getChildIndex(lci, rci);
        if (mci != null) {
            if (getHeap().get(pi).compareTo(getHeap().get(mci)) > 0) {
                Collections.swap(getHeap(), pi, mci);
            }
            heapifyUp(pi);
        }
    }

    @Override
    public void heapifyDown(Integer pi) {
        Integer lci = getLci(pi), rci = getRci(pi);
        Integer mci = getChildIndex(lci, rci);
        if (mci != null) {
            if (getHeap().get(pi).compareTo(getHeap().get(mci)) > 0) {
                Collections.swap(getHeap(), pi, mci);
            }
            heapifyDown(mci);
        }
    }

    @Override
    public Integer getChildIndex(Integer lci, Integer rci) {
        if (lci == null && rci == null) return null;
        if (lci == null) return rci;
        if (rci == null) return lci;
        Integer mci = lci;
        if (getHeap().get(rci).compareTo(getHeap().get(mci)) < 0) {
            mci = rci;
        }
        return mci;
    }
}
