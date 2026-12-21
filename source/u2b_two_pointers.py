UNIT = "Unit 2 - Arrays and Strings"
TOPIC = "Two pointers"

ITEMS = [
    dict(
        lc=125, slug="valid-palindrome", level="Easy", unit=UNIT, topic=TOPIC,
        title="Valid Palindrome",
        question='''
A phrase is a palindrome if, after converting all uppercase letters to
lowercase and removing every character that is not a letter or a digit, it
reads the same forwards and backwards. Given a string s, return true if it is a
palindrome, otherwise false.
Walk a pointer in from each end, skipping any character that is not
alphanumeric, and compare the two characters in lowercase.
Input Format:
First line contains an integer T, the number of test cases.
Each of the next T lines contains a string s.
Output Format:
For each test case print true or false on a new line.
Sample Input
2
A man, a plan, a canal: Panama
race a car
Sample Output
true
false
Constraints:
1 <= s.length <= 2 * 10^5
Expected Time Complexity: O(n)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public boolean isPalindrome(String s) {
        int i = 0, j = s.length() - 1;
        while (i < j) {
            while (i < j && !Character.isLetterOrDigit(s.charAt(i))) {
                i++;
            }
            while (i < j && !Character.isLetterOrDigit(s.charAt(j))) {
                j--;
            }
            if (Character.toLowerCase(s.charAt(i)) != Character.toLowerCase(s.charAt(j))) {
                return false;
            }
            i++;
            j--;
        }
        return true;
    }
}
''',
    ),
    dict(
        lc=167, slug="two-sum-ii-input-array-is-sorted", level="Medium",
        unit=UNIT, topic=TOPIC, title="Two Sum II - Input Array Is Sorted",
        question='''
Given a 1-indexed array of integers numbers that is already sorted in
non-decreasing order, find two numbers that add up to a given target. Return
their 1-based indices as an array of length two. There is exactly one solution
and you may not use the same element twice. Your solution must use only
constant extra space.
Because the array is sorted you do not need a hash map: start a pointer at each
end. If the sum is too large move the right pointer in, if it is too small move
the left pointer out.
Input Format:
First line contains n and target.
Second line contains n space separated integers in sorted order.
Output Format:
Print the two 1-based indices separated by a space.
Sample Input
4 9
2 7 11 15
Sample Output
1 2
Constraints:
2 <= n <= 3 * 10^4
Expected Time Complexity: O(n)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public int[] twoSum(int[] numbers, int target) {
        int i = 0, j = numbers.length - 1;
        while (i < j) {
            int sum = numbers[i] + numbers[j];
            if (sum == target) {
                return new int[] { i + 1, j + 1 };
            } else if (sum < target) {
                i++;
            } else {
                j--;
            }
        }
        return new int[] {};
    }
}
''',
    ),
    dict(
        lc=15, slug="3sum", level="Medium", unit=UNIT, topic=TOPIC,
        title="3Sum",
        question='''
Given an integer array nums, return all the unique triplets
[nums[i], nums[j], nums[k]] such that i, j and k are distinct indices and
nums[i] + nums[j] + nums[k] == 0. The solution set must not contain duplicate
triplets.
Sort the array first. Fix one element and run the two-pointer scan on the rest.
Skip over equal neighbouring values so that no triplet is reported twice.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print each triplet on its own line, values separated by spaces.
Sample Input
6
-1 0 1 2 -1 -4
Sample Output
-1 -1 2
-1 0 1
Constraints:
3 <= n <= 3000
-10^5 <= nums[i] <= 10^5
Expected Time Complexity: O(n^2)
''',
        solution='''
class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        Arrays.sort(nums);
        List<List<Integer>> result = new ArrayList<>();
        for (int i = 0; i < nums.length - 2; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) {
                continue;
            }
            int lo = i + 1, hi = nums.length - 1;
            while (lo < hi) {
                int sum = nums[i] + nums[lo] + nums[hi];
                if (sum < 0) {
                    lo++;
                } else if (sum > 0) {
                    hi--;
                } else {
                    result.add(Arrays.asList(nums[i], nums[lo], nums[hi]));
                    while (lo < hi && nums[lo] == nums[lo + 1]) {
                        lo++;
                    }
                    while (lo < hi && nums[hi] == nums[hi - 1]) {
                        hi--;
                    }
                    lo++;
                    hi--;
                }
            }
        }
        return result;
    }
}
''',
    ),
    dict(
        lc=11, slug="container-with-most-water", level="Medium", unit=UNIT,
        topic=TOPIC, title="Container With Most Water",
        question='''
You are given an integer array height of length n. There are n vertical lines
such that the two endpoints of the i-th line are (i, 0) and (i, height[i]).
Find two lines that together with the x-axis form a container holding the most
water, and return that maximum amount.
The area is the smaller height times the distance. Start with the widest pair
and always move the shorter line inwards, because moving the taller one can
never increase the area.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print the maximum amount of water.
Sample Input
9
1 8 6 2 5 4 8 3 7
Sample Output
49
Constraints:
2 <= n <= 10^5
0 <= height[i] <= 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int maxArea(int[] height) {
        int i = 0, j = height.length - 1, best = 0;
        while (i < j) {
            int area = Math.min(height[i], height[j]) * (j - i);
            best = Math.max(best, area);
            if (height[i] < height[j]) {
                i++;
            } else {
                j--;
            }
        }
        return best;
    }
}
''',
    ),
    dict(
        lc=26, slug="remove-duplicates-from-sorted-array", level="Easy",
        unit=UNIT, topic=TOPIC, title="Remove Duplicates from Sorted Array",
        question='''
Given an integer array nums sorted in non-decreasing order, remove the
duplicates in place so that each unique element appears only once, keeping the
original relative order. Return k, the number of unique elements. The first k
slots of nums must hold the unique values; what is left beyond them does not
matter.
Keep a slow pointer for the next write position and a fast pointer that scans.
Input Format:
First line contains an integer n.
Second line contains n space separated integers in sorted order.
Output Format:
Print k, then on the next line the first k values separated by spaces.
Sample Input
5
0 0 1 1 2
Sample Output
3
0 1 2
Constraints:
1 <= n <= 3 * 10^4
Expected Time Complexity: O(n)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public int removeDuplicates(int[] nums) {
        if (nums.length == 0) {
            return 0;
        }
        int write = 1;
        for (int read = 1; read < nums.length; read++) {
            if (nums[read] != nums[write - 1]) {
                nums[write] = nums[read];
                write++;
            }
        }
        return write;
    }
}
''',
    ),
    dict(
        lc=42, slug="trapping-rain-water", level="Hard", unit=UNIT, topic=TOPIC,
        title="Trapping Rain Water",
        question='''
Given n non-negative integers representing an elevation map where the width of
each bar is 1, compute how much water can be trapped after raining.
The water standing above a bar equals min(tallest bar to its left, tallest bar
to its right) minus its own height. Two pointers let you compute this in one
pass: whichever side currently has the smaller running maximum is the side that
decides the water level there.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print the total units of trapped water.
Sample Input
12
0 1 0 2 1 0 1 3 2 1 2 1
Sample Output
6
Constraints:
1 <= n <= 2 * 10^4
0 <= height[i] <= 10^5
Expected Time Complexity: O(n)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public int trap(int[] height) {
        int left = 0, right = height.length - 1;
        int leftMax = 0, rightMax = 0, water = 0;
        while (left < right) {
            if (height[left] < height[right]) {
                if (height[left] >= leftMax) {
                    leftMax = height[left];
                } else {
                    water += leftMax - height[left];
                }
                left++;
            } else {
                if (height[right] >= rightMax) {
                    rightMax = height[right];
                } else {
                    water += rightMax - height[right];
                }
                right--;
            }
        }
        return water;
    }
}
''',
    ),
]
