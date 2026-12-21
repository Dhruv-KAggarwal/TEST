UNIT = "Unit 8 - Heap and Priority Queue"

ITEMS = [
    dict(
        lc=215, slug="kth-largest-element-in-an-array", level="Medium",
        unit=UNIT, topic="Min heap of size k",
        title="Kth Largest Element in an Array",
        question='''
Given an integer array nums and an integer k, return the k-th largest element
in the array. Note that it is the k-th largest in sorted order, not the k-th
distinct element.
Keep a min-heap holding only the k largest values seen so far. Push every
element and pop the smallest whenever the heap grows past k, so the root ends
up being the answer. That is O(n log k) instead of sorting at O(n log n).
Input Format:
First line contains n and k.
Second line contains n space separated integers.
Output Format:
Print the k-th largest element.
Sample Input
6 2
3 2 1 5 6 4
Sample Output
5
Constraints:
1 <= k <= n <= 10^5
Expected Time Complexity: O(n log k)
''',
        solution='''
class Solution {
    public int findKthLargest(int[] nums, int k) {
        PriorityQueue<Integer> smallest = new PriorityQueue<>();
        for (int value : nums) {
            smallest.offer(value);
            if (smallest.size() > k) {
                smallest.poll();
            }
        }
        return smallest.peek();
    }
}
''',
    ),
    dict(
        lc=703, slug="kth-largest-element-in-a-stream", level="Easy", unit=UNIT,
        topic="Streaming heap", title="Kth Largest Element in a Stream",
        question='''
Design a class to find the k-th largest element in a stream of numbers. Note
that it is the k-th largest in sorted order, not the k-th distinct element.
Implement KthLargest with a constructor taking k and an initial array, and an
add(val) method returning the k-th largest element after the insertion.
Hold a min-heap capped at size k. Its root is always the current k-th largest,
so add is O(log k) and the answer is a peek.
Input Format:
First line contains k, the size of the initial array and the number of calls.
Second line contains the initial values.
Third line contains the values passed to add, in order.
Output Format:
Print the result of each add call, separated by spaces.
Sample Input
3 4 5
4 5 8 2
3 5 10 9 4
Sample Output
4 5 5 8 8
Constraints:
1 <= k <= 10^4
At most 10^4 calls will be made to add.
Expected Time Complexity: O(log k) per call
''',
        solution='''
class KthLargest {
    private PriorityQueue<Integer> smallest = new PriorityQueue<>();
    private int k;

    public KthLargest(int k, int[] nums) {
        this.k = k;
        for (int value : nums) {
            add(value);
        }
    }

    public int add(int val) {
        smallest.offer(val);
        if (smallest.size() > k) {
            smallest.poll();
        }
        return smallest.peek();
    }
}
''',
    ),
    dict(
        lc=295, slug="find-median-from-data-stream", level="Hard", unit=UNIT,
        topic="Two heaps", title="Find Median from Data Stream",
        question='''
The median is the middle value in an ordered list, or the mean of the two
middle values when the list has an even length. Design a data structure that
supports addNum(num) to add an integer from a stream and findMedian() to return
the median of all the values so far.
Keep two heaps: a max-heap for the lower half and a min-heap for the upper
half. Rebalance after every insertion so their sizes differ by at most one.
The median is then the root of the larger heap, or the mean of both roots.
Input Format:
First line contains an integer q, the number of operations.
Each of the next q lines contains addNum x or findMedian.
Output Format:
Print the result of each findMedian call on a new line.
Sample Input
4
addNum 1
addNum 2
findMedian
addNum 3
Sample Output
1.50000
Constraints:
At most 5 * 10^4 calls will be made.
Expected Time Complexity: O(log n) per insertion, O(1) per query
''',
        solution='''
class MedianFinder {
    private PriorityQueue<Integer> lower = new PriorityQueue<>(Collections.reverseOrder());
    private PriorityQueue<Integer> upper = new PriorityQueue<>();

    public void addNum(int num) {
        lower.offer(num);
        upper.offer(lower.poll());
        if (upper.size() > lower.size()) {
            lower.offer(upper.poll());
        }
    }

    public double findMedian() {
        if (lower.size() > upper.size()) {
            return lower.peek();
        }
        return (lower.peek() + upper.peek()) / 2.0;
    }
}
''',
    ),
    dict(
        lc=973, slug="k-closest-points-to-origin", level="Medium", unit=UNIT,
        topic="Max heap of size k", title="K Closest Points to Origin",
        question='''
Given an array of points on the plane, where points[i] = [x, y], and an integer
k, return the k closest points to the origin. The distance is the usual
Euclidean distance, and the answer may be returned in any order.
Compare squared distances so no square root is ever needed. Keep a max-heap of
size k ordered by that squared distance, evicting the farthest point whenever
the heap overflows.
Input Format:
First line contains n and k.
Next n lines each contain x and y.
Output Format:
Print each of the k closest points on its own line.
Sample Input
2 1
1 3
-2 2
Sample Output
-2 2
Constraints:
1 <= k <= n <= 10^4
Expected Time Complexity: O(n log k)
''',
        solution='''
class Solution {
    public int[][] kClosest(int[][] points, int k) {
        PriorityQueue<int[]> farthest = new PriorityQueue<>(
                (a, b) -> Long.compare(squared(b), squared(a)));
        for (int[] point : points) {
            farthest.offer(point);
            if (farthest.size() > k) {
                farthest.poll();
            }
        }
        int[][] result = new int[k][2];
        for (int i = 0; i < k; i++) {
            result[i] = farthest.poll();
        }
        return result;
    }

    private static long squared(int[] point) {
        return (long) point[0] * point[0] + (long) point[1] * point[1];
    }
}
''',
    ),
    dict(
        lc=1046, slug="last-stone-weight", level="Easy", unit=UNIT,
        topic="Max heap simulation", title="Last Stone Weight",
        question='''
You are given an array of stones where stones[i] is the weight of the i-th
stone. On each turn the two heaviest stones are smashed together. If they are
equal both are destroyed; otherwise the lighter one is destroyed and the
heavier one is left with the difference in weight. Return the weight of the
last remaining stone, or 0 if none is left.
A max-heap gives the two heaviest stones in O(log n) per turn, and the
leftover difference is pushed back in.
Input Format:
First line contains an integer n.
Second line contains n space separated stone weights.
Output Format:
Print the weight of the last stone, or 0.
Sample Input
6
2 7 4 1 8 1
Sample Output
1
Constraints:
1 <= n <= 30
1 <= stones[i] <= 1000
Expected Time Complexity: O(n log n)
''',
        solution='''
class Solution {
    public int lastStoneWeight(int[] stones) {
        PriorityQueue<Integer> heaviest = new PriorityQueue<>(Collections.reverseOrder());
        for (int stone : stones) {
            heaviest.offer(stone);
        }
        while (heaviest.size() > 1) {
            int first = heaviest.poll();
            int second = heaviest.poll();
            if (first != second) {
                heaviest.offer(first - second);
            }
        }
        return heaviest.isEmpty() ? 0 : heaviest.peek();
    }
}
''',
    ),
    dict(
        lc=767, slug="reorganize-string", level="Medium", unit=UNIT,
        topic="Greedy with a heap", title="Reorganize String",
        question='''
Given a string s, rearrange its characters so that no two adjacent characters
are the same. Return any valid rearrangement, or the empty string if none
exists.
Count the letters and keep them in a max-heap by frequency. Repeatedly take the
most frequent letter that is not the one just placed, append it and push it
back with one fewer occurrence. If any letter occurs more than
(length + 1) / 2 times, no arrangement exists.
Input Format:
A single line containing the string s.
Output Format:
Print a valid rearrangement, or an empty line if there is none.
Sample Input
aab
Sample Output
aba
Constraints:
1 <= s.length <= 500
s consists of lowercase English letters.
Expected Time Complexity: O(n log 26)
''',
        solution='''
class Solution {
    public String reorganizeString(String s) {
        int[] count = new int[26];
        for (char c : s.toCharArray()) {
            count[c - 'a']++;
        }
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> b[1] - a[1]);
        for (int i = 0; i < 26; i++) {
            if (count[i] > 0) {
                if (count[i] > (s.length() + 1) / 2) {
                    return "";
                }
                heap.offer(new int[] { i, count[i] });
            }
        }
        StringBuilder sb = new StringBuilder();
        int[] held = null;
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            sb.append((char) ('a' + top[0]));
            top[1]--;
            if (held != null && held[1] > 0) {
                heap.offer(held);
            }
            held = top;
        }
        return sb.toString();
    }
}
''',
    ),
    dict(
        lc=632, slug="smallest-range-covering-elements-from-k-lists",
        level="Hard", unit=UNIT, topic="K-way merge with a heap",
        title="Smallest Range Covering Elements from K Lists",
        question='''
You have k lists of sorted integers. Find the smallest range that includes at
least one number from each of the k lists. A range [a, b] is smaller than
[c, d] if b - a is smaller, or if the widths are equal and a is smaller.
Run a k-way merge: a min-heap holds one pointer into each list, and you also
track the largest value currently in the heap. The window from the heap
minimum to that maximum always covers every list, so record it and advance the
list that produced the minimum.
Input Format:
First line contains k.
Next k lines each contain a sorted list, values separated by spaces.
Output Format:
Print the smallest range as two space separated integers.
Sample Input
3
4 10 15 24 26
0 9 12 20
5 18 22 30
Sample Output
20 24
Constraints:
1 <= k <= 3500
Expected Time Complexity: O(n log k)
''',
        solution='''
class Solution {
    public int[] smallestRange(List<List<Integer>> nums) {
        // heap entries are { value, listIndex, positionInList }
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        int currentMax = Integer.MIN_VALUE;
        for (int i = 0; i < nums.size(); i++) {
            int first = nums.get(i).get(0);
            heap.offer(new int[] { first, i, 0 });
            currentMax = Math.max(currentMax, first);
        }
        int bestStart = heap.peek()[0], bestEnd = currentMax;
        while (heap.size() == nums.size()) {
            int[] smallest = heap.poll();
            if (currentMax - smallest[0] < bestEnd - bestStart) {
                bestStart = smallest[0];
                bestEnd = currentMax;
            }
            List<Integer> list = nums.get(smallest[1]);
            int next = smallest[2] + 1;
            if (next < list.size()) {
                int value = list.get(next);
                heap.offer(new int[] { value, smallest[1], next });
                currentMax = Math.max(currentMax, value);
            }
        }
        return new int[] { bestStart, bestEnd };
    }
}
''',
    ),
    # Top K Frequent Elements (347) is listed under both hashing and heap in
    # the roadmap. The full entry lives in u5_hashing.py.
    dict(
        lc=347, slug="top-k-frequent-elements", level="Medium", unit=UNIT,
        topic="Heap", title="Top K Frequent Elements",
        question="see Unit 5", solution="class Solution { }",
    ),
]
