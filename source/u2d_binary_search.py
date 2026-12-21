UNIT = "Unit 2 - Arrays and Strings"
TOPIC = "Binary search"

ITEMS = [
    dict(
        lc=704, slug="binary-search", level="Easy", unit=UNIT, topic=TOPIC,
        title="Binary Search",
        question='''
Given an array of integers nums sorted in ascending order and an integer
target, write a function to search target in nums. If it exists return its
index, otherwise return -1. You must write an algorithm with O(log n) runtime.
Halve the search range each step: compare the middle element with the target
and discard the half that cannot contain it.
Input Format:
First line contains n and target.
Second line contains n space separated integers in sorted order.
Output Format:
Print the index of target, or -1 if it is absent.
Sample Input
6 9
-1 0 3 5 9 12
Sample Output
4
Constraints:
1 <= n <= 10^4
All values of nums are unique.
Expected Time Complexity: O(log n)
''',
        solution='''
class Solution {
    public int search(int[] nums, int target) {
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) {
                return mid;
            } else if (nums[mid] < target) {
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return -1;
    }
}
''',
    ),
    dict(
        lc=35, slug="search-insert-position", level="Easy", unit=UNIT,
        topic=TOPIC, title="Search Insert Position",
        question='''
Given a sorted array of distinct integers and a target value, return the index
if the target is found. If not, return the index where it would be inserted in
order. You must write an algorithm with O(log n) runtime complexity.
This is the lower bound: the first position whose value is not less than the
target. When the loop ends, lo is exactly that position.
Input Format:
First line contains n and target.
Second line contains n space separated integers in sorted order.
Output Format:
Print the index where target is or should be inserted.
Sample Input
4 5
1 3 5 6
Sample Output
2
Constraints:
1 <= n <= 10^4
Expected Time Complexity: O(log n)
''',
        solution='''
class Solution {
    public int searchInsert(int[] nums, int target) {
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) {
                return mid;
            } else if (nums[mid] < target) {
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return lo;
    }
}
''',
    ),
    dict(
        lc=33, slug="search-in-rotated-sorted-array", level="Medium", unit=UNIT,
        topic=TOPIC, title="Search in Rotated Sorted Array",
        question='''
There is an integer array nums sorted in ascending order with distinct values,
which has been rotated at some unknown pivot. Given the array after the
rotation and an integer target, return the index of target if it is in nums, or
-1 if it is not. You must write an algorithm with O(log n) runtime complexity.
At every step one of the two halves is guaranteed to be sorted. Work out which
one it is, test whether the target lies inside that sorted half, and discard
the other half.
Input Format:
First line contains n and target.
Second line contains n space separated integers, the rotated array.
Output Format:
Print the index of target, or -1.
Sample Input
7 0
4 5 6 7 0 1 2
Sample Output
4
Constraints:
1 <= n <= 5000
All values are unique.
Expected Time Complexity: O(log n)
''',
        solution='''
class Solution {
    public int search(int[] nums, int target) {
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) {
                return mid;
            }
            if (nums[lo] <= nums[mid]) {
                if (nums[lo] <= target && target < nums[mid]) {
                    hi = mid - 1;
                } else {
                    lo = mid + 1;
                }
            } else {
                if (nums[mid] < target && target <= nums[hi]) {
                    lo = mid + 1;
                } else {
                    hi = mid - 1;
                }
            }
        }
        return -1;
    }
}
''',
    ),
    dict(
        lc=153, slug="find-minimum-in-rotated-sorted-array", level="Medium",
        unit=UNIT, topic=TOPIC, title="Find Minimum in Rotated Sorted Array",
        question='''
Suppose an array of length n sorted in ascending order with unique elements is
rotated between 1 and n times. Given the rotated array, return the minimum
element. You must write an algorithm that runs in O(log n) time.
Compare the middle element with the last element. If nums[mid] is greater, the
minimum must lie strictly to the right of mid, otherwise mid itself could still
be the answer.
Input Format:
First line contains an integer n.
Second line contains n space separated integers, the rotated array.
Output Format:
Print the minimum element.
Sample Input
5
3 4 5 1 2
Sample Output
1
Constraints:
1 <= n <= 5000
All values are unique.
Expected Time Complexity: O(log n)
''',
        solution='''
class Solution {
    public int findMin(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return nums[lo];
    }
}
''',
    ),
    dict(
        lc=875, slug="koko-eating-bananas", level="Medium", unit=UNIT,
        topic="Binary search on answer", title="Koko Eating Bananas",
        question='''
Koko has n piles of bananas, where the i-th pile has piles[i] bananas, and the
guards return in h hours. Koko decides an eating speed of k bananas per hour.
Each hour she picks one pile and eats k bananas from it; if the pile has fewer
than k left she eats all of it and does not continue that hour. Return the
minimum integer k such that she finishes all the bananas within h hours.
The answer is monotone: if speed k works then every larger speed works too, so
binary search k between 1 and the largest pile. For a candidate speed the hours
needed are the sum of ceil(pile / k).
Input Format:
First line contains n and h.
Second line contains n space separated integers, the pile sizes.
Output Format:
Print the minimum eating speed.
Sample Input
4 8
30 11 23 4 20
Sample Output
23
Constraints:
1 <= n <= 10^4
n <= h <= 10^9
Expected Time Complexity: O(n log m) where m is the largest pile
''',
        solution='''
class Solution {
    public int minEatingSpeed(int[] piles, int h) {
        int lo = 1, hi = 0;
        for (int pile : piles) {
            hi = Math.max(hi, pile);
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (hoursNeeded(piles, mid) <= h) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }

    private long hoursNeeded(int[] piles, int speed) {
        long hours = 0;
        for (int pile : piles) {
            hours += (pile + speed - 1) / speed;
        }
        return hours;
    }
}
''',
    ),
    dict(
        lc=1011, slug="capacity-to-ship-packages-within-d-days", level="Medium",
        unit=UNIT, topic="Binary search on answer",
        title="Capacity to Ship Packages Within D Days",
        question='''
A conveyor belt has packages that must be shipped within days days. The i-th
package has weight weights[i]. Each day the ship loads packages in the given
order without exceeding its capacity. Return the least weight capacity of the
ship that will let all the packages be shipped within days days.
Binary search the capacity. The lowest it can ever be is the heaviest single
package, the highest is the total weight. For each candidate, greedily fill
days and count how many are needed.
Input Format:
First line contains n and days.
Second line contains n space separated integers, the weights.
Output Format:
Print the minimum capacity.
Sample Input
10 5
1 2 3 4 5 6 7 8 9 10
Sample Output
15
Constraints:
1 <= days <= n <= 5 * 10^4
1 <= weights[i] <= 500
Expected Time Complexity: O(n log(total weight))
''',
        solution='''
class Solution {
    public int shipWithinDays(int[] weights, int days) {
        int lo = 0, hi = 0;
        for (int w : weights) {
            lo = Math.max(lo, w);
            hi += w;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (daysNeeded(weights, mid) <= days) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }

    private int daysNeeded(int[] weights, int capacity) {
        int days = 1, load = 0;
        for (int w : weights) {
            if (load + w > capacity) {
                days++;
                load = 0;
            }
            load += w;
        }
        return days;
    }
}
''',
    ),
    dict(
        lc=4, slug="median-of-two-sorted-arrays", level="Hard", unit=UNIT,
        topic=TOPIC, title="Median of Two Sorted Arrays",
        question='''
Given two sorted arrays nums1 and nums2 of size m and n respectively, return
the median of the two sorted arrays. The overall run time complexity should be
O(log(m + n)).
Binary search the split point in the smaller array. A split is correct when
every element on the left of the combined partition is not greater than every
element on the right. The median then comes from the boundary values.
Input Format:
First line contains m and n.
Second line contains m space separated integers, sorted.
Third line contains n space separated integers, sorted.
Output Format:
Print the median value.
Sample Input
2 1
1 3
2
Sample Output
2.00000
Constraints:
0 <= m, n <= 1000
1 <= m + n <= 2000
Expected Time Complexity: O(log(min(m, n)))
''',
        solution='''
class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {
        if (nums1.length > nums2.length) {
            return findMedianSortedArrays(nums2, nums1);
        }
        int m = nums1.length, n = nums2.length;
        int half = (m + n + 1) / 2;
        int lo = 0, hi = m;
        while (lo <= hi) {
            int cut1 = lo + (hi - lo) / 2;
            int cut2 = half - cut1;
            int left1 = (cut1 == 0) ? Integer.MIN_VALUE : nums1[cut1 - 1];
            int right1 = (cut1 == m) ? Integer.MAX_VALUE : nums1[cut1];
            int left2 = (cut2 == 0) ? Integer.MIN_VALUE : nums2[cut2 - 1];
            int right2 = (cut2 == n) ? Integer.MAX_VALUE : nums2[cut2];
            if (left1 <= right2 && left2 <= right1) {
                if (((m + n) & 1) == 1) {
                    return Math.max(left1, left2);
                }
                return (Math.max(left1, left2) + Math.min(right1, right2)) / 2.0;
            } else if (left1 > right2) {
                hi = cut1 - 1;
            } else {
                lo = cut1 + 1;
            }
        }
        return 0.0;
    }
}
''',
    ),
]
