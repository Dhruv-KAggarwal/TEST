UNIT = "Unit 1 - Algorithm Analysis and Complexity"

ITEMS = [
    dict(
        lc=1275, slug="find-winner-on-a-tic-tac-toe-game", level="Easy",
        unit=UNIT, topic="Simulation / complexity analysis",
        title="Find Winner on a Tic Tac Toe Game",
        question='''
A and B play on a 3 x 3 grid. A always plays first and the players alternate
turns, placing their own character on an empty cell. A uses 'X' and B uses 'O'.
A player wins when they own three cells in a row, a column or a diagonal.
You are given an array moves, where moves[i] = [row, col] is the cell chosen on
the i-th turn. Return "A" if A wins, "B" if B wins, "Draw" if the board is full
with no winner, and "Pending" if moves are still left to play.
Input Format:
First line contains an integer m, the number of moves.
Next m lines each contain two integers row and col.
Output Format:
Print the winner: A, B, Draw or Pending.
Sample Input
5
0 0
2 0
1 1
2 1
2 2
Sample Output
A
Constraints:
1 <= m <= 9
moves are all distinct and valid
''',
        solution='''
class Solution {
    public String tictactoe(int[][] moves) {
        int[][] grid = new int[3][3];
        for (int i = 0; i < moves.length; i++) {
            grid[moves[i][0]][moves[i][1]] = (i % 2 == 0) ? 1 : 2;
        }
        for (int p = 1; p <= 2; p++) {
            String name = (p == 1) ? "A" : "B";
            for (int i = 0; i < 3; i++) {
                if (grid[i][0] == p && grid[i][1] == p && grid[i][2] == p) return name;
                if (grid[0][i] == p && grid[1][i] == p && grid[2][i] == p) return name;
            }
            if (grid[0][0] == p && grid[1][1] == p && grid[2][2] == p) return name;
            if (grid[0][2] == p && grid[1][1] == p && grid[2][0] == p) return name;
        }
        return moves.length == 9 ? "Draw" : "Pending";
    }
}
''',
    ),
    dict(
        lc=1823, slug="find-the-winner-of-the-circular-game", level="Medium",
        unit=UNIT, topic="Josephus / distribution in a circle",
        title="Find the Winner of the Circular Game",
        question='''
n friends numbered 1 to n sit in a circle. Starting from friend 1, you count k
friends clockwise including the friend you started at. The k-th friend leaves
the circle, and counting starts again from the friend right after them. This
repeats until a single friend is left. Return the number of that friend.
This is the Josephus problem. The recurrence is
    winner(1) = 0,  winner(i) = (winner(i - 1) + k) mod i
using 0-based positions, and the answer is winner(n) + 1.
Input Format:
A single line containing two integers n and k.
Output Format:
Print the number of the winning friend.
Sample Input
5 2
Sample Output
3
Constraints:
1 <= k <= n <= 500
Expected Time Complexity: O(n)
Expected Space Complexity: O(1)
''',
        solution='''
class Solution {
    public int findTheWinner(int n, int k) {
        int winner = 0;
        for (int size = 2; size <= n; size++) {
            winner = (winner + k) % size;
        }
        return winner + 1;
    }
}
''',
    ),
    dict(
        lc=263, slug="ugly-number", level="Easy",
        unit=UNIT, topic="Prime factorisation",
        title="Ugly Number",
        question='''
An ugly number is a positive integer whose only prime factors are 2, 3 and 5.
Given an integer n, return true if n is ugly, otherwise false. Note that 1 is
ugly because it has no prime factors at all.
Input Format:
First line contains an integer T, the number of test cases.
Each of the next T lines contains an integer n.
Output Format:
For each test case print true or false on a new line.
Sample Input
3
6
14
1
Sample Output
true
false
true
Constraints:
-2^31 <= n <= 2^31 - 1
''',
        solution='''
class Solution {
    public boolean isUgly(int n) {
        if (n <= 0) {
            return false;
        }
        int[] factors = { 2, 3, 5 };
        for (int f : factors) {
            while (n % f == 0) {
                n /= f;
            }
        }
        return n == 1;
    }
}
''',
    ),
    dict(
        lc=204, slug="count-primes", level="Medium",
        unit=UNIT, topic="Sieve of Eratosthenes",
        title="Count Primes",
        question='''
Given an integer n, return the number of prime numbers that are strictly less
than n. Use the Sieve of Eratosthenes: mark every multiple of each prime,
starting from the square of that prime, as composite.
Input Format:
A single line containing the integer n.
Output Format:
Print the count of primes below n.
Sample Input
10
Sample Output
4
Constraints:
0 <= n <= 5 * 10^6
Expected Time Complexity: O(n log log n)
Expected Space Complexity: O(n)
''',
        solution='''
class Solution {
    public int countPrimes(int n) {
        if (n < 3) {
            return 0;
        }
        boolean[] composite = new boolean[n];
        int count = 0;
        for (int i = 2; i < n; i++) {
            if (composite[i]) {
                continue;
            }
            count++;
            for (long j = (long) i * i; j < n; j += i) {
                composite[(int) j] = true;
            }
        }
        return count;
    }
}
''',
    ),
    dict(
        lc=50, slug="powx-n", level="Medium",
        unit=UNIT, topic="Binary exponentiation",
        title="Pow(x, n)",
        question='''
Implement pow(x, n), which calculates x raised to the power n. Do not use the
library power function. Use binary exponentiation so the work is O(log n)
instead of O(n): square the base and halve the exponent at every step,
multiplying into the answer whenever the current exponent is odd.
A negative exponent means the answer is 1 / x^|n|.
Input Format:
A single line containing a real number x and an integer n.
Output Format:
Print x raised to the power n.
Sample Input
2.00000 10
Sample Output
1024.00000
Constraints:
-100.0 < x < 100.0
-2^31 <= n <= 2^31 - 1
Expected Time Complexity: O(log n)
''',
        solution='''
class Solution {
    public double myPow(double x, int n) {
        long e = n;
        if (e < 0) {
            x = 1 / x;
            e = -e;
        }
        double result = 1.0;
        while (e > 0) {
            if ((e & 1) == 1) {
                result *= x;
            }
            x *= x;
            e >>= 1;
        }
        return result;
    }
}
''',
    ),
    dict(
        lc=69, slug="sqrtx", level="Easy",
        unit=UNIT, topic="Binary search on answer",
        title="Sqrt(x)",
        question='''
Given a non-negative integer x, return the square root of x rounded down to the
nearest integer. You must not use any built-in exponent or square-root
function. Binary search the answer in the range 0 to x and keep the largest
mid whose square does not exceed x.
Input Format:
A single line containing the integer x.
Output Format:
Print the integer square root of x.
Sample Input
8
Sample Output
2
Constraints:
0 <= x <= 2^31 - 1
Expected Time Complexity: O(log x)
''',
        solution='''
class Solution {
    public int mySqrt(int x) {
        int lo = 0, hi = x, ans = 0;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if ((long) mid * mid <= x) {
                ans = mid;
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return ans;
    }
}
''',
    ),
]
