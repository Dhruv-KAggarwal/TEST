UNIT = "Unit 2 - Arrays and Strings"
TOPIC = "Strings and pattern matching"

ITEMS = [
    dict(
        lc=242, slug="valid-anagram", level="Easy", unit=UNIT, topic=TOPIC,
        title="Valid Anagram (LeetCode 242)",
        question='''
Given two strings s and t, return true if t is an anagram of s, and false
otherwise. An anagram uses exactly the same letters with the same frequencies,
only rearranged.
If the lengths differ the answer is false. Otherwise count each letter of s in
an array of size 26 and subtract the letters of t; every count must end at 0.
Input Format:
First line contains the string s.
Second line contains the string t.
Output Format:
Print true or false.
Sample Input
anagram
nagaram
Sample Output
true
Constraints:
1 <= s.length, t.length <= 5 * 10^4
Both strings consist of lowercase English letters.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) {
            return false;
        }
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) {
            count[s.charAt(i) - 'a']++;
            count[t.charAt(i) - 'a']--;
        }
        for (int c : count) {
            if (c != 0) {
                return false;
            }
        }
        return true;
    }
}
''',
    ),
    dict(
        lc=151, slug="reverse-words-in-a-string", level="Medium", unit=UNIT,
        topic=TOPIC, title="Reverse Words in a String",
        question='''
Given an input string s, reverse the order of the words. A word is a sequence
of non-space characters. The words in s are separated by at least one space.
Return a string of the words in reverse order joined by a single space. Your
answer must not contain any leading or trailing spaces, and the words inside
must be separated by exactly one space.
Input Format:
A single line containing the string s.
Output Format:
Print the string with the word order reversed.
Sample Input
  hello   world
Sample Output
world hello
Constraints:
1 <= s.length <= 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public String reverseWords(String s) {
        StringBuilder sb = new StringBuilder();
        int i = s.length() - 1;
        while (i >= 0) {
            while (i >= 0 && s.charAt(i) == ' ') {
                i--;
            }
            if (i < 0) {
                break;
            }
            int end = i;
            while (i >= 0 && s.charAt(i) != ' ') {
                i--;
            }
            if (sb.length() > 0) {
                sb.append(' ');
            }
            sb.append(s, i + 1, end + 1);
        }
        return sb.toString();
    }
}
''',
    ),
    dict(
        lc=443, slug="string-compression", level="Medium", unit=UNIT,
        topic=TOPIC, title="String Compression (LeetCode 443)",
        question='''
Given an array of characters chars, compress it in place. For each group of
consecutive repeating characters, write the character once; if the group length
is greater than 1, follow it with the digits of the group length. Return the
new length of the array. The compressed result must be stored in the first
positions of chars itself.
Walk the array with a read pointer counting each run, and a write pointer that
emits the character followed by the digits of the count.
Input Format:
First line contains an integer n.
Second line contains n space separated characters.
Output Format:
Print the new length, then on the next line the compressed characters.
Sample Input
6
a a b b c c c
Sample Output
6
a 2 b 2 c 3
Constraints:
1 <= n <= 2000
Expected Time Complexity: O(n)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public int compress(char[] chars) {
        int write = 0, read = 0;
        while (read < chars.length) {
            char current = chars[read];
            int count = 0;
            while (read < chars.length && chars[read] == current) {
                read++;
                count++;
            }
            chars[write++] = current;
            if (count > 1) {
                for (char digit : String.valueOf(count).toCharArray()) {
                    chars[write++] = digit;
                }
            }
        }
        return write;
    }
}
''',
    ),
    dict(
        lc=28, slug="find-the-index-of-the-first-occurrence-in-a-string",
        level="Easy", unit=UNIT, topic="KMP pattern matching",
        title="Find the Index of the First Occurrence in a String",
        question='''
Given two strings haystack and needle, return the index of the first occurrence
of needle in haystack, or -1 if needle is not part of haystack.
Solve it with the Knuth-Morris-Pratt algorithm. First build the LPS array,
where lps[i] is the length of the longest proper prefix of the pattern that is
also a suffix of the pattern ending at i. Then scan the text once, and on a
mismatch fall back using the LPS array instead of restarting.
Input Format:
First line contains the string haystack.
Second line contains the string needle.
Output Format:
Print the index of the first occurrence, or -1.
Sample Input
sadbutsad
sad
Sample Output
0
Constraints:
1 <= haystack.length, needle.length <= 10^4
Expected Time Complexity: O(n + m)
''',
        solution='''
class Solution {
    public int strStr(String haystack, String needle) {
        int n = haystack.length(), m = needle.length();
        if (m == 0) {
            return 0;
        }
        int[] lps = buildLps(needle);
        int i = 0, j = 0;
        while (i < n) {
            if (haystack.charAt(i) == needle.charAt(j)) {
                i++;
                j++;
                if (j == m) {
                    return i - m;
                }
            } else if (j > 0) {
                j = lps[j - 1];
            } else {
                i++;
            }
        }
        return -1;
    }

    private int[] buildLps(String pattern) {
        int[] lps = new int[pattern.length()];
        int len = 0;
        for (int i = 1; i < pattern.length(); ) {
            if (pattern.charAt(i) == pattern.charAt(len)) {
                lps[i++] = ++len;
            } else if (len > 0) {
                len = lps[len - 1];
            } else {
                lps[i++] = 0;
            }
        }
        return lps;
    }
}
''',
    ),
    dict(
        lc=187, slug="repeated-dna-sequences", level="Medium", unit=UNIT,
        topic="Rolling hash", title="Repeated DNA Sequences",
        question='''
The DNA sequence is composed of the letters A, C, G and T. Given a string s
that represents a DNA sequence, return all the 10-letter-long substrings that
occur more than once in the molecule. You may return the answer in any order.
A hash set of every window of length 10 is enough, and a rolling hash makes
each step O(1): encode each letter in 2 bits and keep a 20-bit window value.
Input Format:
A single line containing the string s.
Output Format:
Print each repeated 10-letter substring on its own line.
Sample Input
AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT
Sample Output
AAAAACCCCC
CCCCCAAAAA
Constraints:
1 <= s.length <= 10^5
s consists of the characters A, C, G and T.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public List<String> findRepeatedDnaSequences(String s) {
        List<String> result = new ArrayList<>();
        if (s.length() < 10) {
            return result;
        }
        Map<Character, Integer> code = new HashMap<>();
        code.put('A', 0);
        code.put('C', 1);
        code.put('G', 2);
        code.put('T', 3);
        Set<Integer> seen = new HashSet<>();
        Set<Integer> added = new HashSet<>();
        int hash = 0;
        int mask = (1 << 20) - 1;
        for (int i = 0; i < s.length(); i++) {
            hash = ((hash << 2) | code.get(s.charAt(i))) & mask;
            if (i >= 9) {
                if (!seen.add(hash) && added.add(hash)) {
                    result.add(s.substring(i - 9, i + 1));
                }
            }
        }
        return result;
    }
}
''',
    ),
    dict(
        lc=1044, slug="longest-duplicate-substring", level="Hard", unit=UNIT,
        topic="Binary search + Rabin-Karp rolling hash",
        title="Longest Duplicate Substring",
        question='''
Given a string s, consider all the duplicated substrings, meaning substrings
that occur two or more times in s. The occurrences may overlap. Return any
duplicated substring of the longest possible length, or the empty string if
there is none.
The answer length is monotone: if a duplicate of length L exists then one of
length L - 1 exists too. So binary search the length, and for each candidate
length use a Rabin-Karp rolling hash to test in O(n) whether any window repeats.
Input Format:
A single line containing the string s.
Output Format:
Print the longest duplicated substring, or an empty line if there is none.
Sample Input
banana
Sample Output
ana
Constraints:
2 <= s.length <= 3 * 10^4
s consists of lowercase English letters.
Expected Time Complexity: O(n log n)
''',
        solution='''
class Solution {
    private static final long BASE = 256;
    private static final long MOD = 1000000007L;

    public String longestDupSubstring(String s) {
        int lo = 1, hi = s.length() - 1;
        String best = "";
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            String found = duplicateOfLength(s, mid);
            if (found != null) {
                best = found;
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return best;
    }

    private String duplicateOfLength(String s, int len) {
        long hash = 0, power = 1;
        for (int i = 0; i < len; i++) {
            hash = (hash * BASE + s.charAt(i)) % MOD;
            if (i > 0) {
                power = (power * BASE) % MOD;
            }
        }
        Map<Long, List<Integer>> buckets = new HashMap<>();
        buckets.computeIfAbsent(hash, k -> new ArrayList<>()).add(0);
        for (int i = len; i < s.length(); i++) {
            hash = (hash - s.charAt(i - len) * power % MOD + MOD) % MOD;
            hash = (hash * BASE + s.charAt(i)) % MOD;
            int start = i - len + 1;
            List<Integer> bucket = buckets.computeIfAbsent(hash, k -> new ArrayList<>());
            String candidate = s.substring(start, i + 1);
            for (int other : bucket) {
                if (s.startsWith(candidate, other)) {
                    return candidate;
                }
            }
            bucket.add(start);
        }
        return null;
    }
}
''',
    ),
    dict(
        lc=5, slug="longest-palindromic-substring", level="Medium", unit=UNIT,
        topic=TOPIC, title="Longest Palindromic Substring",
        question='''
Given a string s, return the longest palindromic substring in s.
Every palindrome has a centre, which is either a single character for odd
lengths or the gap between two characters for even lengths. There are 2n - 1
such centres, so expand around each one and keep the longest palindrome found.
Input Format:
A single line containing the string s.
Output Format:
Print the longest palindromic substring.
Sample Input
babad
Sample Output
bab
Constraints:
1 <= s.length <= 1000
Expected Time Complexity: O(n^2)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public String longestPalindrome(String s) {
        if (s.length() < 2) {
            return s;
        }
        int start = 0, maxLen = 1;
        for (int centre = 0; centre < s.length(); centre++) {
            int[] odd = expand(s, centre, centre);
            if (odd[1] > maxLen) {
                start = odd[0];
                maxLen = odd[1];
            }
            int[] even = expand(s, centre, centre + 1);
            if (even[1] > maxLen) {
                start = even[0];
                maxLen = even[1];
            }
        }
        return s.substring(start, start + maxLen);
    }

    private int[] expand(String s, int left, int right) {
        while (left >= 0 && right < s.length() && s.charAt(left) == s.charAt(right)) {
            left--;
            right++;
        }
        return new int[] { left + 1, right - left - 1 };
    }
}
''',
    ),
]
