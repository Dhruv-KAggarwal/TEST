UNIT = "Unit 2 - Arrays and Strings"

ITEMS = [
    dict(
        lc=1, slug="two-sum", level="Easy", unit=UNIT, topic="Hashing",
        title="Two Sum",
        question='''
Given an array of integers nums and an integer target, return the indices of
the two numbers such that they add up to target. Each input has exactly one
solution, and you may not use the same element twice. The answer may be
returned in any order.
Store every value you have already seen in a hash map together with its index.
For the current element, look up target - nums[i] in the map.
Input Format:
First line contains an integer n, the size of the array.
Second line contains n space separated integers.
Third line contains the integer target.
Output Format:
Print the two indices separated by a space.
Sample Input
4
2 7 11 15
9
Sample Output
0 1
Constraints:
2 <= n <= 10^4
-10^9 <= nums[i] <= 10^9
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> seen = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            int need = target - nums[i];
            if (seen.containsKey(need)) {
                return new int[] { seen.get(need), i };
            }
            seen.put(nums[i], i);
        }
        return new int[] {};
    }
}
''',
    ),
    dict(
        lc=121, slug="best-time-to-buy-and-sell-stock", level="Easy", unit=UNIT,
        topic="Prefix minimum", title="Best Time to Buy and Sell Stock",
        question='''
You are given an array prices where prices[i] is the price of a given stock on
the i-th day. You want to maximise your profit by choosing a single day to buy
one stock and a different day in the future to sell it. Return the maximum
profit you can achieve. If no profit is possible, return 0.
Sweep once, keeping the smallest price seen so far and the best profit
obtainable by selling on the current day.
Input Format:
First line contains an integer n.
Second line contains n space separated integers, the prices.
Output Format:
Print the maximum profit.
Sample Input
6
7 1 5 3 6 4
Sample Output
5
Constraints:
1 <= n <= 10^5
0 <= prices[i] <= 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int maxProfit(int[] prices) {
        int best = 0;
        int minSoFar = Integer.MAX_VALUE;
        for (int price : prices) {
            if (price < minSoFar) {
                minSoFar = price;
            } else if (price - minSoFar > best) {
                best = price - minSoFar;
            }
        }
        return best;
    }
}
''',
    ),
    dict(
        lc=53, slug="maximum-subarray", level="Medium", unit=UNIT,
        topic="Kadane / DP", title="Maximum Subarray",
        question='''
Given an integer array nums, find the contiguous subarray containing at least
one number which has the largest sum, and return that sum.
Use Kadane's algorithm: at each index either extend the previous subarray or
start a fresh one at the current element, whichever is larger.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print the maximum subarray sum.
Sample Input
9
-2 1 -3 4 -1 2 1 -5 4
Sample Output
6
Constraints:
1 <= n <= 10^5
-10^4 <= nums[i] <= 10^4
Expected Time Complexity: O(n)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public int maxSubArray(int[] nums) {
        int best = nums[0];
        int running = nums[0];
        for (int i = 1; i < nums.length; i++) {
            running = Math.max(nums[i], running + nums[i]);
            best = Math.max(best, running);
        }
        return best;
    }
}
''',
    ),
    dict(
        lc=238, slug="product-of-array-except-self", level="Medium", unit=UNIT,
        topic="Prefix and suffix products", title="Product of Array Except Self",
        question='''
Given an integer array nums, return an array answer such that answer[i] is
equal to the product of all the elements of nums except nums[i]. You must write
an algorithm that runs in O(n) time and without using the division operation.
Build the prefix product in one left-to-right pass, then multiply by the suffix
product in a right-to-left pass using a single running variable.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print the n values of the answer array separated by spaces.
Sample Input
4
1 2 3 4
Sample Output
24 12 8 6
Constraints:
2 <= n <= 10^5
The product of any prefix or suffix fits in a 32-bit integer.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int[] productExceptSelf(int[] nums) {
        int n = nums.length;
        int[] answer = new int[n];
        answer[0] = 1;
        for (int i = 1; i < n; i++) {
            answer[i] = answer[i - 1] * nums[i - 1];
        }
        int suffix = 1;
        for (int i = n - 1; i >= 0; i--) {
            answer[i] *= suffix;
            suffix *= nums[i];
        }
        return answer;
    }
}
''',
    ),
    dict(
        lc=1480, slug="running-sum-of-1d-array", level="Easy", unit=UNIT,
        topic="Prefix sum", title="Running Sum of 1d Array",
        question='''
Given an array nums, the running sum of nums is defined as
runningSum[i] = sum of nums[0] to nums[i]. Return the running sum of nums.
This is the prefix sum array, the building block for every range-sum query.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print the running sums separated by spaces.
Sample Input
4
1 2 3 4
Sample Output
1 3 6 10
Constraints:
1 <= n <= 1000
-10^6 <= nums[i] <= 10^6
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int[] runningSum(int[] nums) {
        for (int i = 1; i < nums.length; i++) {
            nums[i] += nums[i - 1];
        }
        return nums;
    }
}
''',
    ),
    dict(
        lc=303, slug="range-sum-query-immutable", level="Easy", unit=UNIT,
        topic="Prefix sum", title="Range Sum Query - Immutable",
        question='''
Given an integer array nums, handle multiple queries of the following type:
calculate the sum of the elements of nums between indices left and right
inclusive. Implement the NumArray class with a constructor that takes the array
and a method sumRange(left, right).
Precompute a prefix array where prefix[i] is the sum of the first i elements,
so each query is answered in O(1) as prefix[right + 1] - prefix[left].
Input Format:
First line contains n and q.
Second line contains n space separated integers.
Each of the next q lines contains two integers left and right.
Output Format:
For each query print the range sum on a new line.
Sample Input
6 3
-2 0 3 -5 2 -1
0 2
2 5
0 5
Sample Output
1
-1
-3
Constraints:
1 <= n <= 10^4
0 <= left <= right < n
Expected Time Complexity: O(1) per query
''',
        solution='''
class NumArray {
    private long[] prefix;

    public NumArray(int[] nums) {
        prefix = new long[nums.length + 1];
        for (int i = 0; i < nums.length; i++) {
            prefix[i + 1] = prefix[i] + nums[i];
        }
    }

    public int sumRange(int left, int right) {
        return (int) (prefix[right + 1] - prefix[left]);
    }
}
''',
    ),
    dict(
        lc=1109, slug="corporate-flight-bookings", level="Medium", unit=UNIT,
        topic="Difference array", title="Corporate Flight Bookings",
        question='''
There are n flights labelled from 1 to n. You are given an array bookings where
bookings[i] = [first, last, seats] means that seats seats were booked on every
flight from first to last inclusive. Return an array of length n where
answer[i] is the total number of seats reserved for flight i + 1.
Do not loop over each range. Use a difference array: add seats at index
first - 1, subtract seats at index last, then take the prefix sum.
Input Format:
First line contains n and m, the number of flights and bookings.
Next m lines each contain first, last and seats.
Output Format:
Print the n totals separated by spaces.
Sample Input
5 3
1 2 10
2 3 20
2 5 25
Sample Output
10 55 45 25 25
Constraints:
1 <= n <= 2 * 10^4
1 <= first <= last <= n
Expected Time Complexity: O(n + m)
''',
        solution='''
class Solution {
    public int[] corpFlightBookings(int[][] bookings, int n) {
        int[] diff = new int[n + 1];
        for (int[] b : bookings) {
            diff[b[0] - 1] += b[2];
            diff[b[1]] -= b[2];
        }
        int[] answer = new int[n];
        int running = 0;
        for (int i = 0; i < n; i++) {
            running += diff[i];
            answer[i] = running;
        }
        return answer;
    }
}
''',
    ),
    dict(
        lc=370, slug="range-addition", level="Medium", unit=UNIT,
        topic="Difference array", title="Range Addition",
        question='''
You are given an integer length and an array updates where
updates[i] = [startIndex, endIndex, inc]. You have an array arr of size length
with all zeros. For each update you must add inc to every element from
startIndex to endIndex inclusive. Return arr after all the updates are applied.
The naive approach is O(length * updates). The difference array does it in
O(length + updates): record +inc at startIndex and -inc at endIndex + 1, then
prefix sum the whole array once.
Input Format:
First line contains length and m, the number of updates.
Next m lines each contain startIndex, endIndex and inc.
Output Format:
Print the final array separated by spaces.
Sample Input
5 3
1 3 2
2 4 3
0 2 -2
Sample Output
-2 0 3 5 3
Constraints:
1 <= length <= 10^5
0 <= startIndex <= endIndex < length
Expected Time Complexity: O(length + m)
''',
        solution='''
class Solution {
    public int[] getModifiedArray(int length, int[][] updates) {
        int[] diff = new int[length + 1];
        for (int[] u : updates) {
            diff[u[0]] += u[2];
            diff[u[1] + 1] -= u[2];
        }
        int[] arr = new int[length];
        int running = 0;
        for (int i = 0; i < length; i++) {
            running += diff[i];
            arr[i] = running;
        }
        return arr;
    }
}
''',
    ),
    dict(
        lc=189, slug="rotate-array", level="Medium", unit=UNIT,
        topic="Array rotation by reversal", title="Rotate Array",
        question='''
Given an integer array nums, rotate the array to the right by k steps, where k
is non-negative. Do it in place with O(1) extra space.
Use the reversal trick: reverse the whole array, then reverse the first k
elements, then reverse the remaining n - k elements. Remember to reduce k
modulo n first.
Input Format:
First line contains n and k.
Second line contains n space separated integers.
Output Format:
Print the rotated array separated by spaces.
Sample Input
7 3
1 2 3 4 5 6 7
Sample Output
5 6 7 1 2 3 4
Constraints:
1 <= n <= 10^5
0 <= k <= 10^5
Expected Time Complexity: O(n)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public void rotate(int[] nums, int k) {
        int n = nums.length;
        k %= n;
        reverse(nums, 0, n - 1);
        reverse(nums, 0, k - 1);
        reverse(nums, k, n - 1);
    }

    private void reverse(int[] nums, int i, int j) {
        while (i < j) {
            int temp = nums[i];
            nums[i] = nums[j];
            nums[j] = temp;
            i++;
            j--;
        }
    }
}
''',
    ),
    dict(
        lc=75, slug="sort-colors", level="Medium", unit=UNIT,
        topic="Dutch national flag partition", title="Sort Colors",
        question='''
Given an array nums with n objects coloured red, white or blue, represented by
the integers 0, 1 and 2, sort them in place so that objects of the same colour
are adjacent, in the order 0, 1, 2. You must not use the library sort, and you
should solve it in one pass.
This is the Dutch national flag partition: keep a low pointer for the end of
the zeros, a high pointer for the start of the twos, and scan with mid.
Input Format:
First line contains an integer n.
Second line contains n space separated integers, each 0, 1 or 2.
Output Format:
Print the sorted array separated by spaces.
Sample Input
6
2 0 2 1 1 0
Sample Output
0 0 1 1 2 2
Constraints:
1 <= n <= 300
Expected Time Complexity: O(n) in a single pass
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public void sortColors(int[] nums) {
        int low = 0, mid = 0, high = nums.length - 1;
        while (mid <= high) {
            if (nums[mid] == 0) {
                swap(nums, low, mid);
                low++;
                mid++;
            } else if (nums[mid] == 1) {
                mid++;
            } else {
                swap(nums, mid, high);
                high--;
            }
        }
    }

    private void swap(int[] nums, int i, int j) {
        int temp = nums[i];
        nums[i] = nums[j];
        nums[j] = temp;
    }
}
''',
    ),
    dict(
        lc=88, slug="merge-sorted-array", level="Easy", unit=UNIT,
        topic="Two pointers from the back", title="Merge Sorted Array",
        question='''
You are given two integer arrays nums1 and nums2, sorted in non-decreasing
order, and two integers m and n, the number of real elements in each. nums1 has
a length of m + n, where the last n slots are zeros and should be ignored.
Merge nums2 into nums1 so that nums1 becomes one sorted array.
Fill from the back so that no element is overwritten before it is copied.
Input Format:
First line contains m and n.
Second line contains m + n integers, the contents of nums1.
Third line contains n integers, the contents of nums2.
Output Format:
Print the merged array separated by spaces.
Sample Input
3 3
1 2 3 0 0 0
2 5 6
Sample Output
1 2 2 3 5 6
Constraints:
0 <= m, n <= 200
Expected Time Complexity: O(m + n)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public void merge(int[] nums1, int m, int[] nums2, int n) {
        int i = m - 1, j = n - 1, k = m + n - 1;
        while (j >= 0) {
            if (i >= 0 && nums1[i] > nums2[j]) {
                nums1[k--] = nums1[i--];
            } else {
                nums1[k--] = nums2[j--];
            }
        }
    }
}
''',
    ),
]
