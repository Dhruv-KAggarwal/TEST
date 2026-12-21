UNIT = "Unit 6 - Dynamic Programming"

ITEMS = [
    dict(
        lc=70, slug="climbing-stairs", level="Easy", unit=UNIT,
        topic="1D DP", title="Climbing Stairs",
        question='''
You are climbing a staircase that takes n steps to reach the top. Each time you
can climb either 1 or 2 steps. In how many distinct ways can you climb to the
top?
The last move was either a single step from n - 1 or a double step from n - 2,
so ways(n) = ways(n - 1) + ways(n - 2). Only the previous two values are ever
needed, so two variables are enough.
Input Format:
A single line containing the integer n.
Output Format:
Print the number of distinct ways.
Sample Input
3
Sample Output
3
Constraints:
1 <= n <= 45
Expected Time Complexity: O(n)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public int climbStairs(int n) {
        int twoBack = 1, oneBack = 1;
        for (int i = 2; i <= n; i++) {
            int current = oneBack + twoBack;
            twoBack = oneBack;
            oneBack = current;
        }
        return oneBack;
    }
}
''',
    ),
    dict(
        lc=198, slug="house-robber", level="Medium", unit=UNIT,
        topic="1D DP", title="House Robber",
        question='''
You are a robber planning to rob houses along a street. Each house has a
certain amount of money, but adjacent houses have connected security systems,
so you cannot rob two adjacent houses on the same night. Given an integer array
nums, return the maximum amount you can rob without alerting the police.
At each house you either skip it, keeping the best total up to the previous
house, or rob it and add it to the best total up to two houses back.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print the maximum amount that can be robbed.
Sample Input
4
2 7 9 3
Sample Output
11
Constraints:
1 <= n <= 100
0 <= nums[i] <= 400
Expected Time Complexity: O(n)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public int rob(int[] nums) {
        int twoBack = 0, oneBack = 0;
        for (int money : nums) {
            int current = Math.max(oneBack, twoBack + money);
            twoBack = oneBack;
            oneBack = current;
        }
        return oneBack;
    }
}
''',
    ),
    dict(
        lc=322, slug="coin-change", level="Medium", unit=UNIT,
        topic="Unbounded knapsack", title="Coin Change",
        question='''
You are given an integer array coins representing coins of different
denominations and an integer amount. Return the fewest number of coins needed
to make up that amount. If the amount cannot be made up by any combination,
return -1. You have an infinite number of each kind of coin.
Let best[a] be the fewest coins for amount a. For each coin, best[a] is one
more than best[a - coin] when that is reachable. Note that a greedy choice is
wrong for general denominations, which is exactly why this needs DP.
Input Format:
First line contains n and amount.
Second line contains n space separated coin values.
Output Format:
Print the fewest number of coins, or -1.
Sample Input
3 11
1 2 5
Sample Output
3
Constraints:
1 <= n <= 12
0 <= amount <= 10^4
Expected Time Complexity: O(n * amount)
''',
        solution='''
class Solution {
    public int coinChange(int[] coins, int amount) {
        int[] best = new int[amount + 1];
        Arrays.fill(best, amount + 1);
        best[0] = 0;
        for (int a = 1; a <= amount; a++) {
            for (int coin : coins) {
                if (coin <= a) {
                    best[a] = Math.min(best[a], best[a - coin] + 1);
                }
            }
        }
        return best[amount] > amount ? -1 : best[amount];
    }
}
''',
    ),
    dict(
        lc=518, slug="coin-change-ii", level="Medium", unit=UNIT,
        topic="Counting combinations", title="Coin Change II",
        question='''
You are given an integer amount and an array coins of coin denominations.
Return the number of distinct combinations that make up that amount. You have
an infinite number of each kind of coin, and combinations that differ only in
order count as the same.
Loop over the coins on the outside and the amounts on the inside. That order is
what makes the count treat 1 + 2 and 2 + 1 as one combination; swapping the
loops would count permutations instead.
Input Format:
First line contains n and amount.
Second line contains n space separated coin values.
Output Format:
Print the number of combinations.
Sample Input
3 5
1 2 5
Sample Output
4
Constraints:
1 <= n <= 300
0 <= amount <= 5000
Expected Time Complexity: O(n * amount)
''',
        solution='''
class Solution {
    public int change(int amount, int[] coins) {
        int[] ways = new int[amount + 1];
        ways[0] = 1;
        for (int coin : coins) {
            for (int a = coin; a <= amount; a++) {
                ways[a] += ways[a - coin];
            }
        }
        return ways[amount];
    }
}
''',
    ),
    dict(
        lc=416, slug="partition-equal-subset-sum", level="Medium", unit=UNIT,
        topic="0-1 knapsack / subset sum",
        title="Partition Equal Subset Sum",
        question='''
Given an integer array nums, return true if you can partition the array into
two subsets such that the sums of the elements in both subsets are equal.
If the total is odd the answer is immediately false. Otherwise this is the
subset sum problem with a target of total / 2. Use a boolean array where
reachable[s] says whether some subset sums to s, and iterate the amounts
downwards so each item is used at most once.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print true or false.
Sample Input
4
1 5 11 5
Sample Output
true
Constraints:
1 <= n <= 200
1 <= nums[i] <= 100
Expected Time Complexity: O(n * total)
''',
        solution='''
class Solution {
    public boolean canPartition(int[] nums) {
        int total = 0;
        for (int value : nums) {
            total += value;
        }
        if (total % 2 != 0) {
            return false;
        }
        int target = total / 2;
        boolean[] reachable = new boolean[target + 1];
        reachable[0] = true;
        for (int value : nums) {
            for (int s = target; s >= value; s--) {
                if (reachable[s - value]) {
                    reachable[s] = true;
                }
            }
        }
        return reachable[target];
    }
}
''',
    ),
    dict(
        lc=494, slug="target-sum", level="Medium", unit=UNIT,
        topic="Subset sum counting", title="Target Sum",
        question='''
You are given an integer array nums and an integer target. You must put a + or
a - in front of every number and concatenate them into an expression. Return
the number of different expressions that evaluate to target.
Let P be the subset given a plus sign. Then P - (total - P) = target, so
P = (total + target) / 2. The task becomes counting the subsets summing to that
value, which is the classic subset sum count. If the value is not a
non-negative even split, the answer is 0.
Input Format:
First line contains n and target.
Second line contains n space separated integers.
Output Format:
Print the number of expressions that reach the target.
Sample Input
5 3
1 1 1 1 1
Sample Output
5
Constraints:
1 <= n <= 20
0 <= sum of nums <= 1000
Expected Time Complexity: O(n * total)
''',
        solution='''
class Solution {
    public int findTargetSumWays(int[] nums, int target) {
        int total = 0;
        for (int value : nums) {
            total += value;
        }
        if (Math.abs(target) > total || (total + target) % 2 != 0) {
            return 0;
        }
        int subsetSum = (total + target) / 2;
        int[] ways = new int[subsetSum + 1];
        ways[0] = 1;
        for (int value : nums) {
            for (int s = subsetSum; s >= value; s--) {
                ways[s] += ways[s - value];
            }
        }
        return ways[subsetSum];
    }
}
''',
    ),
    dict(
        lc=300, slug="longest-increasing-subsequence", level="Medium",
        unit=UNIT, topic="LIS", title="Longest Increasing Subsequence",
        question='''
Given an integer array nums, return the length of the longest strictly
increasing subsequence.
The O(n^2) version takes best[i] as the longest subsequence ending at i. The
O(n log n) version keeps a list tails, where tails[k] is the smallest possible
tail of an increasing subsequence of length k + 1. For each value, binary
search its position in tails and overwrite it, or append when it is larger than
everything. The length of tails is the answer.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print the length of the longest increasing subsequence.
Sample Input
8
10 9 2 5 3 7 101 18
Sample Output
4
Constraints:
1 <= n <= 2500
Expected Time Complexity: O(n log n)
''',
        solution='''
class Solution {
    public int lengthOfLIS(int[] nums) {
        int[] tails = new int[nums.length];
        int size = 0;
        for (int value : nums) {
            int lo = 0, hi = size;
            while (lo < hi) {
                int mid = lo + (hi - lo) / 2;
                if (tails[mid] < value) {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            tails[lo] = value;
            if (lo == size) {
                size++;
            }
        }
        return size;
    }
}
''',
    ),
    dict(
        lc=1143, slug="longest-common-subsequence", level="Medium", unit=UNIT,
        topic="LCS / 2D DP", title="Longest Common Subsequence",
        question='''
Given two strings text1 and text2, return the length of their longest common
subsequence. A subsequence keeps the relative order of characters but need not
be contiguous. If there is no common subsequence, return 0.
Let dp[i][j] be the LCS length of the first i characters of text1 and the first
j of text2. When the characters match, dp[i][j] = dp[i-1][j-1] + 1; otherwise
it is the better of dropping one character from either string.
Input Format:
First line contains the string text1.
Second line contains the string text2.
Output Format:
Print the length of the longest common subsequence.
Sample Input
abcde
ace
Sample Output
3
Constraints:
1 <= text1.length, text2.length <= 1000
Expected Time Complexity: O(m * n)
''',
        solution='''
class Solution {
    public int longestCommonSubsequence(String text1, String text2) {
        int m = text1.length(), n = text2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (text1.charAt(i - 1) == text2.charAt(j - 1)) {
                    dp[i][j] = dp[i - 1][j - 1] + 1;
                } else {
                    dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1]);
                }
            }
        }
        return dp[m][n];
    }
}
''',
    ),
    dict(
        lc=72, slug="edit-distance", level="Medium", unit=UNIT,
        topic="2D DP", title="Edit Distance",
        question='''
Given two strings word1 and word2, return the minimum number of operations
required to convert word1 to word2. The permitted operations are inserting a
character, deleting a character and replacing a character.
Let dp[i][j] be the distance between the first i characters of word1 and the
first j of word2. Equal characters cost nothing and carry dp[i-1][j-1]
forward. Otherwise take one plus the cheapest of delete dp[i-1][j], insert
dp[i][j-1] and replace dp[i-1][j-1].
Input Format:
First line contains the string word1.
Second line contains the string word2.
Output Format:
Print the minimum number of operations.
Sample Input
horse
ros
Sample Output
3
Constraints:
0 <= word1.length, word2.length <= 500
Expected Time Complexity: O(m * n)
''',
        solution='''
class Solution {
    public int minDistance(String word1, String word2) {
        int m = word1.length(), n = word2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 0; i <= m; i++) {
            dp[i][0] = i;
        }
        for (int j = 0; j <= n; j++) {
            dp[0][j] = j;
        }
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (word1.charAt(i - 1) == word2.charAt(j - 1)) {
                    dp[i][j] = dp[i - 1][j - 1];
                } else {
                    dp[i][j] = 1 + Math.min(dp[i - 1][j - 1],
                                   Math.min(dp[i - 1][j], dp[i][j - 1]));
                }
            }
        }
        return dp[m][n];
    }
}
''',
    ),
    dict(
        lc=1039, slug="minimum-score-triangulation-of-polygon", level="Medium",
        unit=UNIT, topic="Interval DP / matrix chain pattern",
        title="Minimum Score Triangulation of Polygon",
        question='''
You have a convex polygon with n vertices, and values[i] is the label of the
i-th vertex in clockwise order. The polygon is triangulated into n - 2
triangles; the weight of a triangle is the product of its three vertex labels,
and the score is the sum of those weights. Return the smallest possible score.
This has the same shape as Matrix Chain Multiplication. For the chord from i to
j, try every vertex k strictly between them as the apex of a triangle, and add
the best cost of the two sub-polygons on either side.
Input Format:
First line contains an integer n.
Second line contains n space separated vertex values.
Output Format:
Print the minimum triangulation score.
Sample Input
4
3 7 4 5
Sample Output
144
Constraints:
3 <= n <= 50
1 <= values[i] <= 100
Expected Time Complexity: O(n^3)
''',
        solution='''
class Solution {
    public int minScoreTriangulation(int[] values) {
        int n = values.length;
        int[][] dp = new int[n][n];
        for (int length = 2; length < n; length++) {
            for (int i = 0; i + length < n; i++) {
                int j = i + length;
                dp[i][j] = Integer.MAX_VALUE;
                for (int k = i + 1; k < j; k++) {
                    int cost = dp[i][k] + dp[k][j]
                             + values[i] * values[k] * values[j];
                    dp[i][j] = Math.min(dp[i][j], cost);
                }
            }
        }
        return dp[0][n - 1];
    }
}
''',
    ),
]
