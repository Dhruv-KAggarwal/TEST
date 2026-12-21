UNIT = "Unit 5 - Hashing and Mapping"

ITEMS = [
    dict(
        lc=217, slug="contains-duplicate", level="Easy", unit=UNIT,
        topic="Hash set", title="Contains Duplicate",
        question='''
Given an integer array nums, return true if any value appears at least twice in
the array, and false if every element is distinct.
Insert each value into a hash set. The first insertion that fails means the
value was already present.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print true or false.
Sample Input
4
1 2 3 1
Sample Output
true
Constraints:
1 <= n <= 10^5
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public boolean containsDuplicate(int[] nums) {
        Set<Integer> seen = new HashSet<>();
        for (int value : nums) {
            if (!seen.add(value)) {
                return true;
            }
        }
        return false;
    }
}
''',
    ),
    dict(
        lc=49, slug="group-anagrams", level="Medium", unit=UNIT,
        topic="Hash map with a canonical key", title="Group Anagrams",
        question='''
Given an array of strings strs, group the anagrams together. You may return the
answer in any order.
Two words are anagrams exactly when their letter counts match, so build a
canonical key for each word: either the sorted characters, or the 26 counts
joined into a string. Words sharing a key go into the same bucket of a hash
map.
Input Format:
First line contains an integer n.
Second line contains n space separated words.
Output Format:
Print each group on its own line, words separated by spaces.
Sample Input
6
eat tea tan ate nat bat
Sample Output
eat tea ate
tan nat
bat
Constraints:
1 <= n <= 10^4
Expected Time Complexity: O(n * k) where k is the word length
''',
        solution='''
class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String, List<String>> groups = new HashMap<>();
        for (String word : strs) {
            int[] count = new int[26];
            for (char c : word.toCharArray()) {
                count[c - 'a']++;
            }
            StringBuilder key = new StringBuilder();
            for (int c : count) {
                key.append('#').append(c);
            }
            groups.computeIfAbsent(key.toString(), k -> new ArrayList<>()).add(word);
        }
        return new ArrayList<>(groups.values());
    }
}
''',
    ),
    dict(
        lc=347, slug="top-k-frequent-elements", level="Medium", unit=UNIT,
        topic="Hash map + bucket sort", title="Top K Frequent Elements",
        question='''
Given an integer array nums and an integer k, return the k most frequent
elements. You may return the answer in any order.
Count every value with a hash map. A frequency can never exceed n, so you can
bucket the values by frequency into an array of n + 1 lists and read the
buckets from the back. That gives O(n) overall instead of O(n log n).
Input Format:
First line contains n and k.
Second line contains n space separated integers.
Output Format:
Print the k most frequent values separated by spaces.
Sample Input
6 2
1 1 1 2 2 3
Sample Output
1 2
Constraints:
1 <= n <= 10^5
1 <= k <= number of distinct values
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int value : nums) {
            freq.put(value, freq.getOrDefault(value, 0) + 1);
        }
        List<Integer>[] buckets = new List[nums.length + 1];
        for (Map.Entry<Integer, Integer> e : freq.entrySet()) {
            int count = e.getValue();
            if (buckets[count] == null) {
                buckets[count] = new ArrayList<>();
            }
            buckets[count].add(e.getKey());
        }
        int[] answer = new int[k];
        int filled = 0;
        for (int count = buckets.length - 1; count >= 1 && filled < k; count--) {
            if (buckets[count] == null) {
                continue;
            }
            for (int value : buckets[count]) {
                if (filled < k) {
                    answer[filled++] = value;
                }
            }
        }
        return answer;
    }
}
''',
    ),
    dict(
        lc=128, slug="longest-consecutive-sequence", level="Medium", unit=UNIT,
        topic="Hash set", title="Longest Consecutive Sequence",
        question='''
Given an unsorted array of integers nums, return the length of the longest
consecutive elements sequence. You must write an algorithm that runs in O(n)
time.
Put everything in a hash set. Only start counting from a value whose predecessor
is absent, because that value begins a run. Each run is then walked exactly
once, so the total work stays linear.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print the length of the longest consecutive run.
Sample Input
6
100 4 200 1 3 2
Sample Output
4
Constraints:
0 <= n <= 10^5
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int longestConsecutive(int[] nums) {
        Set<Integer> set = new HashSet<>();
        for (int value : nums) {
            set.add(value);
        }
        int best = 0;
        for (int value : set) {
            if (set.contains(value - 1)) {
                continue;
            }
            int length = 1;
            while (set.contains(value + length)) {
                length++;
            }
            best = Math.max(best, length);
        }
        return best;
    }
}
''',
    ),
    dict(
        lc=560, slug="subarray-sum-equals-k", level="Medium", unit=UNIT,
        topic="Prefix sum + hash map", title="Subarray Sum Equals K",
        question='''
Given an array of integers nums and an integer k, return the total number of
contiguous subarrays whose sum equals k. Values may be negative, so a sliding
window will not work.
A subarray (i, j] sums to k exactly when prefix[j] - prefix[i] = k. Sweep once
keeping a running prefix sum and a map from prefix value to how many times it
has occurred; at each step add the count of prefix - k. Seed the map with
0 mapped to 1 so that subarrays starting at index 0 are counted.
Input Format:
First line contains n and k.
Second line contains n space separated integers.
Output Format:
Print the number of subarrays summing to k.
Sample Input
3 2
1 1 1
Sample Output
2
Constraints:
1 <= n <= 2 * 10^4
-1000 <= nums[i] <= 1000
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int subarraySum(int[] nums, int k) {
        Map<Integer, Integer> seen = new HashMap<>();
        seen.put(0, 1);
        int prefix = 0, count = 0;
        for (int value : nums) {
            prefix += value;
            count += seen.getOrDefault(prefix - k, 0);
            seen.put(prefix, seen.getOrDefault(prefix, 0) + 1);
        }
        return count;
    }
}
''',
    ),
    dict(
        lc=523, slug="continuous-subarray-sum", level="Medium", unit=UNIT,
        topic="Prefix sum modulo", title="Continuous Subarray Sum",
        question='''
Given an integer array nums and an integer k, return true if nums has a
contiguous subarray of length at least two whose sum is a multiple of k.
Two prefix sums with the same remainder modulo k enclose a subarray whose sum
is divisible by k. Store the earliest index at which each remainder was seen,
and require the gap between the two indices to be at least two.
Input Format:
First line contains n and k.
Second line contains n space separated integers.
Output Format:
Print true or false.
Sample Input
4 6
23 2 4 6
Sample Output
true
Constraints:
1 <= n <= 10^5
1 <= k <= 2^31 - 1
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public boolean checkSubarraySum(int[] nums, int k) {
        Map<Integer, Integer> firstIndex = new HashMap<>();
        firstIndex.put(0, -1);
        int prefix = 0;
        for (int i = 0; i < nums.length; i++) {
            prefix = (prefix + nums[i]) % k;
            if (firstIndex.containsKey(prefix)) {
                if (i - firstIndex.get(prefix) >= 2) {
                    return true;
                }
            } else {
                firstIndex.put(prefix, i);
            }
        }
        return false;
    }
}
''',
    ),
    dict(
        lc=525, slug="contiguous-array", level="Medium", unit=UNIT,
        topic="Prefix sum + hash map", title="Contiguous Array",
        question='''
Given a binary array nums, return the maximum length of a contiguous subarray
with an equal number of 0 and 1.
Treat every 0 as -1. Then a balanced subarray is one that sums to zero, so two
equal running sums mark its ends. Keep the earliest index of each running sum
in a map and take the widest gap.
Input Format:
First line contains an integer n.
Second line contains n space separated values, each 0 or 1.
Output Format:
Print the maximum length of a balanced subarray.
Sample Input
4
0 1 0 1
Sample Output
4
Constraints:
1 <= n <= 10^5
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int findMaxLength(int[] nums) {
        Map<Integer, Integer> firstIndex = new HashMap<>();
        firstIndex.put(0, -1);
        int running = 0, best = 0;
        for (int i = 0; i < nums.length; i++) {
            running += (nums[i] == 1) ? 1 : -1;
            if (firstIndex.containsKey(running)) {
                best = Math.max(best, i - firstIndex.get(running));
            } else {
                firstIndex.put(running, i);
            }
        }
        return best;
    }
}
''',
    ),
    dict(
        lc=454, slug="4sum-ii", level="Medium", unit=UNIT,
        topic="Meet in the middle with a hash map", title="4Sum II",
        question='''
Given four integer arrays nums1, nums2, nums3 and nums4, all of length n,
return the number of tuples (i, j, k, l) such that
nums1[i] + nums2[j] + nums3[k] + nums4[l] == 0.
The brute force is O(n^4). Split the four arrays into two halves: tally every
sum of the first pair in a hash map, then for every sum of the second pair add
the number of times its negation was recorded. That is O(n^2).
Input Format:
First line contains an integer n.
Next four lines each contain n space separated integers.
Output Format:
Print the number of tuples.
Sample Input
2
1 2
-2 -1
-1 2
0 2
Sample Output
2
Constraints:
1 <= n <= 200
Expected Time Complexity: O(n^2)
''',
        solution='''
class Solution {
    public int fourSumCount(int[] nums1, int[] nums2, int[] nums3, int[] nums4) {
        Map<Integer, Integer> sums = new HashMap<>();
        for (int a : nums1) {
            for (int b : nums2) {
                sums.put(a + b, sums.getOrDefault(a + b, 0) + 1);
            }
        }
        int count = 0;
        for (int c : nums3) {
            for (int d : nums4) {
                count += sums.getOrDefault(-(c + d), 0);
            }
        }
        return count;
    }
}
''',
    ),
    dict(
        lc=974, slug="subarray-sums-divisible-by-k", level="Medium", unit=UNIT,
        topic="Prefix sum modulo", title="Subarray Sums Divisible by K",
        question='''
Given an integer array nums and an integer k, return the number of contiguous
subarrays whose sum is divisible by k.
Count the running prefix sums by remainder. Any two prefixes with the same
remainder bound a subarray divisible by k, so if a remainder has been seen c
times it contributes c new subarrays when it is seen again. Java's % can return
a negative value, so normalise it by adding k.
Input Format:
First line contains n and k.
Second line contains n space separated integers.
Output Format:
Print the number of subarrays divisible by k.
Sample Input
6 5
4 5 0 -2 -3 1
Sample Output
7
Constraints:
1 <= n <= 3 * 10^4
2 <= k <= 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int subarraysDivByK(int[] nums, int k) {
        int[] countByRemainder = new int[k];
        countByRemainder[0] = 1;
        int prefix = 0, answer = 0;
        for (int value : nums) {
            prefix = ((prefix + value) % k + k) % k;
            answer += countByRemainder[prefix];
            countByRemainder[prefix]++;
        }
        return answer;
    }
}
''',
    ),
    dict(
        lc=1331, slug="rank-transform-of-an-array", level="Easy", unit=UNIT,
        topic="Coordinate compression", title="Rank Transform of an Array",
        question='''
Given an array of integers arr, replace each element with its rank. The rank is
an integer starting at 1; the larger the element the larger the rank, and equal
elements must receive the same rank.
This is coordinate compression: sort the distinct values, map each to its
position in that sorted order, then rewrite the array through the map.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print the ranks separated by spaces.
Sample Input
4
40 10 20 30
Sample Output
4 1 2 3
Constraints:
0 <= n <= 10^5
Expected Time Complexity: O(n log n)
''',
        solution='''
class Solution {
    public int[] arrayRankTransform(int[] arr) {
        int[] sorted = arr.clone();
        Arrays.sort(sorted);
        Map<Integer, Integer> rank = new HashMap<>();
        for (int value : sorted) {
            if (!rank.containsKey(value)) {
                rank.put(value, rank.size() + 1);
            }
        }
        int[] answer = new int[arr.length];
        for (int i = 0; i < arr.length; i++) {
            answer[i] = rank.get(arr[i]);
        }
        return answer;
    }
}
''',
    ),
    dict(
        lc=380, slug="insert-delete-getrandom-o1", level="Medium", unit=UNIT,
        topic="Hash map + array", title="Insert Delete GetRandom O(1)",
        question='''
Implement the RandomizedSet class supporting insert(val), remove(val) and
getRandom(), each in average O(1) time. getRandom must return a uniformly
random element currently in the set.
An array gives O(1) random access but O(n) removal; a hash map gives O(1)
removal but no indexing. Combine them: the array stores the values, the map
stores each value's index. To remove, swap the victim with the last element,
drop the last slot, and fix the moved element's index in the map.
Input Format:
First line contains an integer q, the number of operations.
Each of the next q lines contains insert x, remove x or getRandom.
Output Format:
Print the result of each operation on a new line.
Sample Input
4
insert 1
remove 2
insert 2
getRandom
Sample Output
true
false
true
1
Constraints:
At most 2 * 10^5 calls will be made.
Expected Time Complexity: O(1) average per operation
''',
        solution='''
class RandomizedSet {
    private List<Integer> values = new ArrayList<>();
    private Map<Integer, Integer> indexOf = new HashMap<>();
    private Random random = new Random();

    public boolean insert(int val) {
        if (indexOf.containsKey(val)) {
            return false;
        }
        indexOf.put(val, values.size());
        values.add(val);
        return true;
    }

    public boolean remove(int val) {
        Integer index = indexOf.remove(val);
        if (index == null) {
            return false;
        }
        int last = values.get(values.size() - 1);
        values.set(index, last);
        if (last != val) {
            indexOf.put(last, index);
        }
        values.remove(values.size() - 1);
        return true;
    }

    public int getRandom() {
        return values.get(random.nextInt(values.size()));
    }
}
''',
    ),
    dict(
        lc=706, slug="design-hashmap", level="Easy", unit=UNIT,
        topic="Collision handling by chaining", title="Design HashMap",
        question='''
Design a HashMap without using any built-in hash table library. Implement
put(key, value), get(key) which returns -1 if the key is absent, and
remove(key).
Use an array of buckets and resolve collisions by chaining: each bucket holds a
linked list of entries that hashed to the same index. The bucket index is the
key modulo the number of buckets.
Input Format:
First line contains an integer q, the number of operations.
Each of the next q lines contains put k v, get k or remove k.
Output Format:
Print the result of each get on a new line.
Sample Input
5
put 1 1
put 2 2
get 1
get 3
remove 2
Sample Output
1
-1
Constraints:
0 <= key, value <= 10^6
At most 10^4 calls will be made.
Expected Time Complexity: O(1) average per operation
''',
        solution='''
class MyHashMap {
    private static final int BUCKETS = 1009;

    private static class Node {
        int key;
        int value;
        Node next;

        Node(int key, int value, Node next) {
            this.key = key;
            this.value = value;
            this.next = next;
        }
    }

    private Node[] table = new Node[BUCKETS];

    public void put(int key, int value) {
        int index = key % BUCKETS;
        for (Node node = table[index]; node != null; node = node.next) {
            if (node.key == key) {
                node.value = value;
                return;
            }
        }
        table[index] = new Node(key, value, table[index]);
    }

    public int get(int key) {
        int index = key % BUCKETS;
        for (Node node = table[index]; node != null; node = node.next) {
            if (node.key == key) {
                return node.value;
            }
        }
        return -1;
    }

    public void remove(int key) {
        int index = key % BUCKETS;
        Node previous = null;
        for (Node node = table[index]; node != null; node = node.next) {
            if (node.key == key) {
                if (previous == null) {
                    table[index] = node.next;
                } else {
                    previous.next = node.next;
                }
                return;
            }
            previous = node;
        }
    }
}
''',
    ),
]
