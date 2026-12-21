UNIT = "Unit 2 - Arrays and Strings"
TOPIC = "Sliding window"

ITEMS = [
    dict(
        lc=643, slug="maximum-average-subarray-i", level="Easy", unit=UNIT,
        topic="Fixed sliding window", title="Maximum Average Subarray I",
        question='''
You are given an integer array nums consisting of n elements, and an integer k.
Find a contiguous subarray whose length is exactly k that has the maximum
average value, and return that value.
Compute the sum of the first k elements, then slide the window one step at a
time, adding the entering element and removing the leaving one.
Input Format:
First line contains n and k.
Second line contains n space separated integers.
Output Format:
Print the maximum average value.
Sample Input
5 4
1 12 -5 -6 50 3
Sample Output
12.75000
Constraints:
1 <= k <= n <= 10^5
-10^4 <= nums[i] <= 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public double findMaxAverage(int[] nums, int k) {
        long sum = 0;
        for (int i = 0; i < k; i++) {
            sum += nums[i];
        }
        long best = sum;
        for (int i = k; i < nums.length; i++) {
            sum += nums[i] - nums[i - k];
            best = Math.max(best, sum);
        }
        return (double) best / k;
    }
}
''',
    ),
    dict(
        lc=1456, slug="maximum-number-of-vowels-in-a-substring-of-given-length",
        level="Medium", unit=UNIT, topic="Fixed sliding window",
        title="Maximum Number of Vowels in a Substring of Given Length",
        question='''
Given a string s and an integer k, return the maximum number of vowel letters
in any substring of s with length k. The vowels are a, e, i, o and u.
Count the vowels in the first window, then slide: add one for the character
entering the window if it is a vowel and subtract one for the one leaving.
Input Format:
First line contains the string s.
Second line contains the integer k.
Output Format:
Print the maximum number of vowels.
Sample Input
abciiidef
3
Sample Output
3
Constraints:
1 <= k <= s.length <= 10^5
s consists of lowercase English letters.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int maxVowels(String s, int k) {
        int count = 0;
        for (int i = 0; i < k; i++) {
            if (isVowel(s.charAt(i))) {
                count++;
            }
        }
        int best = count;
        for (int i = k; i < s.length(); i++) {
            if (isVowel(s.charAt(i))) {
                count++;
            }
            if (isVowel(s.charAt(i - k))) {
                count--;
            }
            best = Math.max(best, count);
        }
        return best;
    }

    private boolean isVowel(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }
}
''',
    ),
    dict(
        lc=3, slug="longest-substring-without-repeating-characters",
        level="Medium", unit=UNIT, topic="Variable sliding window",
        title="Longest Substring Without Repeating Characters",
        question='''
Given a string s, find the length of the longest substring that contains no
repeated characters.
Grow the window to the right. When the entering character is already inside the
window, jump the left edge to just past its previous occurrence. A map from
character to last index makes that jump O(1).
Input Format:
A single line containing the string s.
Output Format:
Print the length of the longest substring without repeating characters.
Sample Input
abcabcbb
Sample Output
3
Constraints:
0 <= s.length <= 5 * 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int lengthOfLongestSubstring(String s) {
        Map<Character, Integer> lastSeen = new HashMap<>();
        int best = 0, left = 0;
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            if (lastSeen.containsKey(c) && lastSeen.get(c) >= left) {
                left = lastSeen.get(c) + 1;
            }
            lastSeen.put(c, right);
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
''',
    ),
    dict(
        lc=209, slug="minimum-size-subarray-sum", level="Medium", unit=UNIT,
        topic="Variable sliding window", title="Minimum Size Subarray Sum",
        question='''
Given an array of positive integers nums and a positive integer target, return
the minimal length of a contiguous subarray whose sum is greater than or equal
to target. If there is no such subarray, return 0.
Because every value is positive the window sum only grows when you extend it,
so you can shrink from the left for as long as the sum still reaches target.
Input Format:
First line contains n and target.
Second line contains n space separated positive integers.
Output Format:
Print the minimal length, or 0 if no subarray qualifies.
Sample Input
6 7
2 3 1 2 4 3
Sample Output
2
Constraints:
1 <= n <= 10^5
1 <= nums[i] <= 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int minSubArrayLen(int target, int[] nums) {
        int best = Integer.MAX_VALUE;
        int sum = 0, left = 0;
        for (int right = 0; right < nums.length; right++) {
            sum += nums[right];
            while (sum >= target) {
                best = Math.min(best, right - left + 1);
                sum -= nums[left];
                left++;
            }
        }
        return best == Integer.MAX_VALUE ? 0 : best;
    }
}
''',
    ),
    dict(
        lc=567, slug="permutation-in-string", level="Medium", unit=UNIT,
        topic="Sliding window with frequency", title="Permutation in String",
        question='''
Given two strings s1 and s2, return true if s2 contains a permutation of s1, in
other words if one of s2's substrings is an anagram of s1.
Keep a frequency array of the 26 letters for s1 and one for the current window
of s2 of the same length. Slide the window and compare the two counts.
Input Format:
First line contains the string s1.
Second line contains the string s2.
Output Format:
Print true or false.
Sample Input
ab
eidbaooo
Sample Output
true
Constraints:
1 <= s1.length, s2.length <= 10^4
Both strings consist of lowercase English letters.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public boolean checkInclusion(String s1, String s2) {
        if (s1.length() > s2.length()) {
            return false;
        }
        int[] need = new int[26];
        int[] window = new int[26];
        for (int i = 0; i < s1.length(); i++) {
            need[s1.charAt(i) - 'a']++;
            window[s2.charAt(i) - 'a']++;
        }
        if (Arrays.equals(need, window)) {
            return true;
        }
        for (int i = s1.length(); i < s2.length(); i++) {
            window[s2.charAt(i) - 'a']++;
            window[s2.charAt(i - s1.length()) - 'a']--;
            if (Arrays.equals(need, window)) {
                return true;
            }
        }
        return false;
    }
}
''',
    ),
    dict(
        lc=438, slug="find-all-anagrams-in-a-string", level="Medium", unit=UNIT,
        topic="Sliding window with frequency",
        title="Find All Anagrams in a String",
        question='''
Given two strings s and p, return an array of all the start indices of p's
anagrams in s. You may return the answer in any order.
This is the same fixed-size window as Permutation in String, except that you
record every index where the window frequency matches instead of stopping at
the first one.
Input Format:
First line contains the string s.
Second line contains the string p.
Output Format:
Print the start indices separated by spaces, or an empty line if there is none.
Sample Input
cbaebabacd
abc
Sample Output
0 6
Constraints:
1 <= s.length, p.length <= 3 * 10^4
Both strings consist of lowercase English letters.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public List<Integer> findAnagrams(String s, String p) {
        List<Integer> result = new ArrayList<>();
        if (s.length() < p.length()) {
            return result;
        }
        int[] need = new int[26];
        int[] window = new int[26];
        for (int i = 0; i < p.length(); i++) {
            need[p.charAt(i) - 'a']++;
            window[s.charAt(i) - 'a']++;
        }
        if (Arrays.equals(need, window)) {
            result.add(0);
        }
        for (int i = p.length(); i < s.length(); i++) {
            window[s.charAt(i) - 'a']++;
            window[s.charAt(i - p.length()) - 'a']--;
            if (Arrays.equals(need, window)) {
                result.add(i - p.length() + 1);
            }
        }
        return result;
    }
}
''',
    ),
    dict(
        lc=76, slug="minimum-window-substring", level="Hard", unit=UNIT,
        topic="Variable sliding window", title="Minimum Window Substring",
        question='''
Given two strings s and t, return the minimum window substring of s that
contains every character of t including duplicates. If there is no such
substring, return the empty string.
Count what t needs. Expand the right edge and track how many distinct
characters are fully satisfied. Once every requirement is met, shrink from the
left while the window is still valid, recording the best window seen.
Input Format:
First line contains the string s.
Second line contains the string t.
Output Format:
Print the minimum window substring, or an empty line if none exists.
Sample Input
ADOBECODEBANC
ABC
Sample Output
BANC
Constraints:
1 <= s.length, t.length <= 10^5
Expected Time Complexity: O(n + m)
''',
        solution='''
class Solution {
    public String minWindow(String s, String t) {
        if (s.length() < t.length()) {
            return "";
        }
        Map<Character, Integer> need = new HashMap<>();
        for (char c : t.toCharArray()) {
            need.put(c, need.getOrDefault(c, 0) + 1);
        }
        Map<Character, Integer> window = new HashMap<>();
        int satisfied = 0, left = 0;
        int bestLen = Integer.MAX_VALUE, bestStart = 0;
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            if (need.containsKey(c)) {
                window.put(c, window.getOrDefault(c, 0) + 1);
                if (window.get(c).intValue() == need.get(c).intValue()) {
                    satisfied++;
                }
            }
            while (satisfied == need.size()) {
                if (right - left + 1 < bestLen) {
                    bestLen = right - left + 1;
                    bestStart = left;
                }
                char out = s.charAt(left);
                if (need.containsKey(out)) {
                    if (window.get(out).intValue() == need.get(out).intValue()) {
                        satisfied--;
                    }
                    window.put(out, window.get(out) - 1);
                }
                left++;
            }
        }
        return bestLen == Integer.MAX_VALUE ? "" : s.substring(bestStart, bestStart + bestLen);
    }
}
''',
    ),
    dict(
        lc=239, slug="sliding-window-maximum", level="Hard", unit=UNIT,
        topic="Monotonic deque", title="Sliding Window Maximum",
        question='''
You are given an array nums and a sliding window of size k moving from the very
left to the very right of the array. You can only see the k numbers inside the
window, and the window moves one position to the right each time. Return an
array of the maximum of each window.
Keep a deque of indices whose values are in decreasing order. Before pushing a
new index, pop every smaller value from the back; they can never be a maximum
again. Pop from the front once an index falls out of the window.
Input Format:
First line contains n and k.
Second line contains n space separated integers.
Output Format:
Print the maximum of each window separated by spaces.
Sample Input
8 3
1 3 -1 -3 5 3 6 7
Sample Output
3 3 5 5 6 7
Constraints:
1 <= k <= n <= 10^5
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int[] maxSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        int[] result = new int[n - k + 1];
        Deque<Integer> deque = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!deque.isEmpty() && deque.peekFirst() <= i - k) {
                deque.pollFirst();
            }
            while (!deque.isEmpty() && nums[deque.peekLast()] <= nums[i]) {
                deque.pollLast();
            }
            deque.offerLast(i);
            if (i >= k - 1) {
                result[i - k + 1] = nums[deque.peekFirst()];
            }
        }
        return result;
    }
}
''',
    ),
]
