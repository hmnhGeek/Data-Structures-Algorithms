// Problem link - https://www.geeksforgeeks.org/problems/find-smallest-range-containing-elements-from-k-lists/1
// Solution - https://www.youtube.com/watch?v=0IqFMBatlhU


package PracticeSet1.Heap.Problem11;

import java.util.Arrays;
import java.util.List;

public class Solution {
    public static void main(String[] args) {
        System.out.println(
                getSmallestRange(
                        Arrays.asList(
                                Arrays.asList(4, 7, 9, 12, 15),
                                Arrays.asList(0, 8, 10, 14, 20),
                                Arrays.asList(6, 12, 16, 30, 50)
                        )
                )
        );

        System.out.println(
                getSmallestRange(
                        Arrays.asList(
                                Arrays.asList(1, 3, 5, 7, 9),
                                Arrays.asList(0, 2, 4, 6, 8),
                                Arrays.asList(2, 3, 5, 7, 11)
                        )
                )
        );

        System.out.println(
                getSmallestRange(
                        Arrays.asList(
                                Arrays.asList(2, 4),
                                Arrays.asList(1, 7),
                                Arrays.asList(20, 40)
                        )
                )
        );
    }

    public static List<Integer> getSmallestRange(List<List<Integer>> mtx) {
        /*
            Time complexity is O(n * log(k)) and space complexity is O(k).
         */
        MinHeap<Element> pq = new MinHeap<>();
        Integer maxVal = Integer.MIN_VALUE;
        Integer minVal = Integer.MAX_VALUE;
        List<Integer> range = Arrays.asList(-100000, 100000);
        maxVal = initHeap(mtx, pq, maxVal);
        while (!pq.isEmpty()) {
            Element element = pq.pop();
            minVal = element.data;
            if (maxVal - minVal < range.getLast() - range.getFirst()) {
                range = Arrays.asList(minVal, maxVal);
            }
            if (element.j + 1 < mtx.get(element.i).size()) {
                pq.insert(new Element(mtx.get(element.i).get(element.j + 1), element.i, element.j + 1));
                maxVal = Math.max(maxVal, mtx.get(element.i).get(element.j + 1));
            } else {
                break;
            }
        }
        return range;
    }

    private static Integer initHeap(List<List<Integer>> mtx, MinHeap<Element> pq, Integer maxVal) {
        for (int i = 0; i < mtx.size(); i += 1) {
            pq.insert(new Element(mtx.get(i).getFirst(), i, 0));
            maxVal = Math.max(maxVal, mtx.get(i).getFirst());
        }
        return maxVal;
    }
}
