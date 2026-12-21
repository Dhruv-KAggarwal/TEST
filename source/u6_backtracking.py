UNIT = "Unit 6 - Recursion and Backtracking"

ITEMS = [
    dict(
        lc=78, slug="subsets", level="Medium", unit=UNIT, topic="Subsets",
        title="Subsets",
        question='''
Given an integer array nums of unique elements, return all possible subsets,
that is the power set. The solution set must not contain duplicate subsets and
may be returned in any order.
At every index you make one of two choices: include the element or skip it.
Record the current partial subset at every node of that decision tree, so all
2^n subsets are produced.
Input Format:
First line contains an integer n.
Second line contains n space separated distinct integers.
Output Format:
Print each subset on its own line, values separated by spaces.
Sample Input
3
1 2 3
Sample Output
(empty)
1
1 2
1 2 3
1 3
2
2 3
3
Constraints:
1 <= n <= 10
Expected Time Complexity: O(n * 2^n)
''',
        solution='''
class Solution {
    public List<List<Integer>> subsets(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        backtrack(nums, 0, new ArrayList<>(), result);
        return result;
    }

    private void backtrack(int[] nums, int start, List<Integer> current,
                           List<List<Integer>> result) {
        result.add(new ArrayList<>(current));
        for (int i = start; i < nums.length; i++) {
            current.add(nums[i]);
            backtrack(nums, i + 1, current, result);
            current.remove(current.size() - 1);
        }
    }
}
''',
    ),
    dict(
        lc=90, slug="subsets-ii", level="Medium", unit=UNIT, topic="Subsets",
        title="Subsets II",
        question='''
Given an integer array nums that may contain duplicates, return all possible
subsets. The solution set must not contain duplicate subsets.
Sort the array first so equal values sit together. Inside the loop at a given
depth, skip a value that equals the previous one, because choosing the later
copy as the first of its run would rebuild a subset already produced.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print each distinct subset on its own line.
Sample Input
3
1 2 2
Sample Output
(empty)
1
1 2
1 2 2
2
2 2
Constraints:
1 <= n <= 10
Expected Time Complexity: O(n * 2^n)
''',
        solution='''
class Solution {
    public List<List<Integer>> subsetsWithDup(int[] nums) {
        Arrays.sort(nums);
        List<List<Integer>> result = new ArrayList<>();
        backtrack(nums, 0, new ArrayList<>(), result);
        return result;
    }

    private void backtrack(int[] nums, int start, List<Integer> current,
                           List<List<Integer>> result) {
        result.add(new ArrayList<>(current));
        for (int i = start; i < nums.length; i++) {
            if (i > start && nums[i] == nums[i - 1]) {
                continue;
            }
            current.add(nums[i]);
            backtrack(nums, i + 1, current, result);
            current.remove(current.size() - 1);
        }
    }
}
''',
    ),
    dict(
        lc=46, slug="permutations", level="Medium", unit=UNIT,
        topic="Permutations", title="Permutations",
        question='''
Given an array nums of distinct integers, return all the possible permutations
in any order.
Keep a used flag for every index. At each depth try every unused element,
append it, recurse, then undo the choice. The recursion bottoms out when the
current arrangement has length n.
Input Format:
First line contains an integer n.
Second line contains n space separated distinct integers.
Output Format:
Print each permutation on its own line.
Sample Input
3
1 2 3
Sample Output
1 2 3
1 3 2
2 1 3
2 3 1
3 1 2
3 2 1
Constraints:
1 <= n <= 6
Expected Time Complexity: O(n * n!)
''',
        solution='''
class Solution {
    public List<List<Integer>> permute(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        backtrack(nums, new boolean[nums.length], new ArrayList<>(), result);
        return result;
    }

    private void backtrack(int[] nums, boolean[] used, List<Integer> current,
                           List<List<Integer>> result) {
        if (current.size() == nums.length) {
            result.add(new ArrayList<>(current));
            return;
        }
        for (int i = 0; i < nums.length; i++) {
            if (used[i]) {
                continue;
            }
            used[i] = true;
            current.add(nums[i]);
            backtrack(nums, used, current, result);
            current.remove(current.size() - 1);
            used[i] = false;
        }
    }
}
''',
    ),
    dict(
        lc=47, slug="permutations-ii", level="Medium", unit=UNIT,
        topic="Permutations", title="Permutations II",
        question='''
Given a collection of numbers nums that might contain duplicates, return all
possible unique permutations in any order.
Sort the array. Then at each depth, skip a value equal to its predecessor
whenever that predecessor has not been used at this level: fixing the copies in
left-to-right order makes each distinct arrangement appear exactly once.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print each distinct permutation on its own line.
Sample Input
3
1 1 2
Sample Output
1 1 2
1 2 1
2 1 1
Constraints:
1 <= n <= 8
Expected Time Complexity: O(n * n!)
''',
        solution='''
class Solution {
    public List<List<Integer>> permuteUnique(int[] nums) {
        Arrays.sort(nums);
        List<List<Integer>> result = new ArrayList<>();
        backtrack(nums, new boolean[nums.length], new ArrayList<>(), result);
        return result;
    }

    private void backtrack(int[] nums, boolean[] used, List<Integer> current,
                           List<List<Integer>> result) {
        if (current.size() == nums.length) {
            result.add(new ArrayList<>(current));
            return;
        }
        for (int i = 0; i < nums.length; i++) {
            if (used[i]) {
                continue;
            }
            if (i > 0 && nums[i] == nums[i - 1] && !used[i - 1]) {
                continue;
            }
            used[i] = true;
            current.add(nums[i]);
            backtrack(nums, used, current, result);
            current.remove(current.size() - 1);
            used[i] = false;
        }
    }
}
''',
    ),
    dict(
        lc=77, slug="combinations", level="Medium", unit=UNIT,
        topic="Combinations with pruning", title="Combinations",
        question='''
Given two integers n and k, return all possible combinations of k numbers
chosen from the range 1 to n. You may return the answer in any order.
Recurse with a start value so numbers are always chosen in increasing order,
which prevents permutations of the same combination. Prune the loop when too
few numbers are left to ever reach length k.
Input Format:
A single line containing two integers n and k.
Output Format:
Print each combination on its own line.
Sample Input
4 2
Sample Output
1 2
1 3
1 4
2 3
2 4
3 4
Constraints:
1 <= k <= n <= 20
Expected Time Complexity: O(k * C(n, k))
''',
        solution='''
class Solution {
    public List<List<Integer>> combine(int n, int k) {
        List<List<Integer>> result = new ArrayList<>();
        backtrack(n, k, 1, new ArrayList<>(), result);
        return result;
    }

    private void backtrack(int n, int k, int start, List<Integer> current,
                           List<List<Integer>> result) {
        if (current.size() == k) {
            result.add(new ArrayList<>(current));
            return;
        }
        int needed = k - current.size();
        for (int i = start; i <= n - needed + 1; i++) {
            current.add(i);
            backtrack(n, k, i + 1, current, result);
            current.remove(current.size() - 1);
        }
    }
}
''',
    ),
    dict(
        lc=39, slug="combination-sum", level="Medium", unit=UNIT,
        topic="Combinations with repetition", title="Combination Sum",
        question='''
Given an array of distinct integers candidates and a target integer, return a
list of all unique combinations of candidates whose sum is the target. The same
number may be chosen an unlimited number of times. Two combinations are
different if the chosen counts differ.
Recurse on the same index to allow reuse, and on index + 1 to move on. Stop a
branch as soon as the remaining target goes below zero.
Input Format:
First line contains n and target.
Second line contains n space separated distinct integers.
Output Format:
Print each combination on its own line.
Sample Input
3 7
2 3 6 7
Sample Output
2 2 3
7
Constraints:
1 <= n <= 30
1 <= target <= 40
''',
        solution='''
class Solution {
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        List<List<Integer>> result = new ArrayList<>();
        backtrack(candidates, target, 0, new ArrayList<>(), result);
        return result;
    }

    private void backtrack(int[] candidates, int remaining, int start,
                           List<Integer> current, List<List<Integer>> result) {
        if (remaining == 0) {
            result.add(new ArrayList<>(current));
            return;
        }
        if (remaining < 0) {
            return;
        }
        for (int i = start; i < candidates.length; i++) {
            current.add(candidates[i]);
            backtrack(candidates, remaining - candidates[i], i, current, result);
            current.remove(current.size() - 1);
        }
    }
}
''',
    ),
    dict(
        lc=40, slug="combination-sum-ii", level="Medium", unit=UNIT,
        topic="Combinations without repetition", title="Combination Sum II",
        question='''
Given a collection of candidate numbers, which may contain duplicates, and a
target, find all unique combinations where the candidates sum to the target.
Each number in candidates may be used only once in a combination, and the
solution set must not contain duplicate combinations.
Sort first, recurse on i + 1 so each position is used once, and skip a
candidate equal to the previous one at the same depth so duplicate
combinations are never built. Break out once the remaining target is smaller
than the candidate, since the rest are larger still.
Input Format:
First line contains n and target.
Second line contains n space separated integers.
Output Format:
Print each combination on its own line.
Sample Input
7 8
10 1 2 7 6 1 5
Sample Output
1 1 6
1 2 5
1 7
2 6
Constraints:
1 <= n <= 100
1 <= target <= 30
''',
        solution='''
class Solution {
    public List<List<Integer>> combinationSum2(int[] candidates, int target) {
        Arrays.sort(candidates);
        List<List<Integer>> result = new ArrayList<>();
        backtrack(candidates, target, 0, new ArrayList<>(), result);
        return result;
    }

    private void backtrack(int[] candidates, int remaining, int start,
                           List<Integer> current, List<List<Integer>> result) {
        if (remaining == 0) {
            result.add(new ArrayList<>(current));
            return;
        }
        for (int i = start; i < candidates.length; i++) {
            if (i > start && candidates[i] == candidates[i - 1]) {
                continue;
            }
            if (candidates[i] > remaining) {
                break;
            }
            current.add(candidates[i]);
            backtrack(candidates, remaining - candidates[i], i + 1, current, result);
            current.remove(current.size() - 1);
        }
    }
}
''',
    ),
    dict(
        lc=17, slug="letter-combinations-of-a-phone-number", level="Medium",
        unit=UNIT, topic="Backtracking over choices",
        title="Letter Combinations of a Phone Number",
        question='''
Given a string containing digits from 2 to 9, return all possible letter
combinations that the number could spell on a telephone keypad. Return the
answer in any order. The digit 1 does not map to any letter.
Recurse one digit at a time, appending each letter that digit can produce and
undoing it afterwards.
Input Format:
A single line containing the digit string.
Output Format:
Print each combination on its own line.
Sample Input
23
Sample Output
ad
ae
af
bd
be
bf
cd
ce
cf
Constraints:
0 <= digits.length <= 4
''',
        solution='''
class Solution {
    private static final String[] KEYS = {
        "", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"
    };

    public List<String> letterCombinations(String digits) {
        List<String> result = new ArrayList<>();
        if (digits.isEmpty()) {
            return result;
        }
        backtrack(digits, 0, new StringBuilder(), result);
        return result;
    }

    private void backtrack(String digits, int index, StringBuilder current,
                           List<String> result) {
        if (index == digits.length()) {
            result.add(current.toString());
            return;
        }
        String letters = KEYS[digits.charAt(index) - '0'];
        for (char c : letters.toCharArray()) {
            current.append(c);
            backtrack(digits, index + 1, current, result);
            current.deleteCharAt(current.length() - 1);
        }
    }
}
''',
    ),
    dict(
        lc=22, slug="generate-parentheses", level="Medium", unit=UNIT,
        topic="Backtracking with pruning", title="Generate Parentheses",
        question='''
Given n pairs of parentheses, write a function to generate all combinations of
well-formed parentheses.
Build the string one character at a time. You may open a bracket while fewer
than n have been opened, and close one only while the closed count is strictly
below the open count. That rule prunes every invalid branch before it grows.
Input Format:
A single line containing the integer n.
Output Format:
Print each valid combination on its own line.
Sample Input
3
Sample Output
((()))
(()())
(())()
()(())
()()()
Constraints:
1 <= n <= 8
''',
        solution='''
class Solution {
    public List<String> generateParenthesis(int n) {
        List<String> result = new ArrayList<>();
        backtrack(n, 0, 0, new StringBuilder(), result);
        return result;
    }

    private void backtrack(int n, int open, int close, StringBuilder current,
                           List<String> result) {
        if (current.length() == 2 * n) {
            result.add(current.toString());
            return;
        }
        if (open < n) {
            current.append('(');
            backtrack(n, open + 1, close, current, result);
            current.deleteCharAt(current.length() - 1);
        }
        if (close < open) {
            current.append(')');
            backtrack(n, open, close + 1, current, result);
            current.deleteCharAt(current.length() - 1);
        }
    }
}
''',
    ),
    dict(
        lc=131, slug="palindrome-partitioning", level="Medium", unit=UNIT,
        topic="Backtracking on strings", title="Palindrome Partitioning",
        question='''
Given a string s, partition it such that every substring of the partition is a
palindrome. Return all possible palindrome partitionings.
At each position try every prefix of the remaining string. If the prefix is a
palindrome, keep it and recurse on the rest; otherwise prune that branch at
once.
Input Format:
A single line containing the string s.
Output Format:
Print each partition on its own line, pieces separated by spaces.
Sample Input
aab
Sample Output
a a b
aa b
Constraints:
1 <= s.length <= 16
s contains only lowercase English letters.
''',
        solution='''
class Solution {
    public List<List<String>> partition(String s) {
        List<List<String>> result = new ArrayList<>();
        backtrack(s, 0, new ArrayList<>(), result);
        return result;
    }

    private void backtrack(String s, int start, List<String> current,
                           List<List<String>> result) {
        if (start == s.length()) {
            result.add(new ArrayList<>(current));
            return;
        }
        for (int end = start; end < s.length(); end++) {
            if (!isPalindrome(s, start, end)) {
                continue;
            }
            current.add(s.substring(start, end + 1));
            backtrack(s, end + 1, current, result);
            current.remove(current.size() - 1);
        }
    }

    private boolean isPalindrome(String s, int i, int j) {
        while (i < j) {
            if (s.charAt(i++) != s.charAt(j--)) {
                return false;
            }
        }
        return true;
    }
}
''',
    ),
    dict(
        lc=79, slug="word-search", level="Medium", unit=UNIT,
        topic="Backtracking on a grid", title="Word Search",
        question='''
Given an m x n grid of characters board and a string word, return true if word
exists in the grid. The word can be constructed from letters of sequentially
adjacent cells, horizontally or vertically neighbouring. The same cell may not
be used more than once.
Start a depth first search from every cell whose letter matches the first
character. Mark a cell while it is on the current path and restore it when the
branch fails, so other paths may reuse it.
Input Format:
First line contains m and n.
Next m lines each contain n characters separated by spaces.
Last line contains the word.
Output Format:
Print true or false.
Sample Input
3 4
A B C E
S F C S
A D E E
ABCCED
Sample Output
true
Constraints:
1 <= m, n <= 6
1 <= word.length <= 15
''',
        solution='''
class Solution {
    public boolean exist(char[][] board, String word) {
        for (int r = 0; r < board.length; r++) {
            for (int c = 0; c < board[0].length; c++) {
                if (search(board, word, r, c, 0)) {
                    return true;
                }
            }
        }
        return false;
    }

    private boolean search(char[][] board, String word, int r, int c, int index) {
        if (index == word.length()) {
            return true;
        }
        if (r < 0 || r >= board.length || c < 0 || c >= board[0].length) {
            return false;
        }
        if (board[r][c] != word.charAt(index)) {
            return false;
        }
        char saved = board[r][c];
        board[r][c] = '#';
        boolean found = search(board, word, r + 1, c, index + 1)
                || search(board, word, r - 1, c, index + 1)
                || search(board, word, r, c + 1, index + 1)
                || search(board, word, r, c - 1, index + 1);
        board[r][c] = saved;
        return found;
    }
}
''',
    ),
    dict(
        lc=51, slug="n-queens", level="Hard", unit=UNIT,
        topic="Classic backtracking", title="N-Queens",
        question='''
The n-queens puzzle is the problem of placing n queens on an n x n chessboard
so that no two queens attack each other. Given an integer n, return all
distinct solutions. Each solution is a board drawing where Q marks a queen and
. marks an empty square.
Place one queen per row. Keep three boolean arrays marking the columns, the
diagonals (row - col, shifted to stay non-negative) and the anti-diagonals
(row + col) that are already attacked, so each placement is checked in O(1).
Input Format:
A single line containing the integer n.
Output Format:
Print each solution as n lines, with a blank line between solutions.
Sample Input
4
Sample Output
. Q . .
. . . Q
Q . . .
. . Q .

. . Q .
Q . . .
. . . Q
. Q . .
Constraints:
1 <= n <= 9
''',
        solution='''
class Solution {
    public List<List<String>> solveNQueens(int n) {
        List<List<String>> result = new ArrayList<>();
        int[] queenAt = new int[n];
        boolean[] column = new boolean[n];
        boolean[] diagonal = new boolean[2 * n];
        boolean[] antiDiagonal = new boolean[2 * n];
        place(0, n, queenAt, column, diagonal, antiDiagonal, result);
        return result;
    }

    private void place(int row, int n, int[] queenAt, boolean[] column,
                       boolean[] diagonal, boolean[] antiDiagonal,
                       List<List<String>> result) {
        if (row == n) {
            result.add(draw(queenAt, n));
            return;
        }
        for (int col = 0; col < n; col++) {
            int d = row - col + n;
            int a = row + col;
            if (column[col] || diagonal[d] || antiDiagonal[a]) {
                continue;
            }
            column[col] = diagonal[d] = antiDiagonal[a] = true;
            queenAt[row] = col;
            place(row + 1, n, queenAt, column, diagonal, antiDiagonal, result);
            column[col] = diagonal[d] = antiDiagonal[a] = false;
        }
    }

    private List<String> draw(int[] queenAt, int n) {
        List<String> board = new ArrayList<>();
        for (int row = 0; row < n; row++) {
            StringBuilder line = new StringBuilder();
            for (int col = 0; col < n; col++) {
                line.append(queenAt[row] == col ? 'Q' : '.');
            }
            board.add(line.toString());
        }
        return board;
    }
}
''',
    ),
    dict(
        lc=37, slug="sudoku-solver", level="Hard", unit=UNIT,
        topic="Constraint backtracking", title="Sudoku Solver",
        question='''
Write a program to solve a Sudoku puzzle by filling the empty cells, which are
marked with a dot. Each of the digits 1 to 9 must occur exactly once in every
row, every column and each of the nine 3 x 3 sub-boxes. The puzzle is
guaranteed to have a single unique solution.
Scan for the first empty cell, try each digit that does not break a constraint,
recurse, and undo the digit if the recursion fails. Returning true as soon as
the board is filled stops the search at the first solution.
Input Format:
Nine lines, each containing nine characters separated by spaces, where a dot
marks an empty cell.
Output Format:
Print the solved board as nine lines.
Sample Input
5 3 . . 7 . . . .
6 . . 1 9 5 . . .
. 9 8 . . . . 6 .
8 . . . 6 . . . 3
4 . . 8 . 3 . . 1
7 . . . 2 . . . 6
. 6 . . . . 2 8 .
. . . 4 1 9 . . 5
. . . . 8 . . 7 9
Sample Output
The completed 9 x 9 grid.
Constraints:
The board is 9 x 9 and has exactly one solution.
''',
        solution='''
class Solution {
    public void solveSudoku(char[][] board) {
        solve(board);
    }

    private boolean solve(char[][] board) {
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                if (board[r][c] != '.') {
                    continue;
                }
                for (char digit = '1'; digit <= '9'; digit++) {
                    if (!isSafe(board, r, c, digit)) {
                        continue;
                    }
                    board[r][c] = digit;
                    if (solve(board)) {
                        return true;
                    }
                    board[r][c] = '.';
                }
                return false;
            }
        }
        return true;
    }

    private boolean isSafe(char[][] board, int row, int col, char digit) {
        int boxRow = (row / 3) * 3;
        int boxCol = (col / 3) * 3;
        for (int i = 0; i < 9; i++) {
            if (board[row][i] == digit || board[i][col] == digit) {
                return false;
            }
            if (board[boxRow + i / 3][boxCol + i % 3] == digit) {
                return false;
            }
        }
        return true;
    }
}
''',
    ),
    dict(
        lc=980, slug="unique-paths-iii", level="Hard", unit=UNIT,
        topic="Backtracking on a grid", title="Unique Paths III",
        question='''
You are given an m x n grid where 1 is the starting square, 2 is the ending
square, 0 is an empty square you may walk over and -1 is an obstacle. Return
the number of four-directional walks from the start to the end that visit every
non-obstacle square exactly once.
Count the walkable squares first. Then depth first search from the start,
marking squares as visited on the way in and clearing them on the way out. A
path counts only when it reaches the end having used up every walkable square.
Input Format:
First line contains m and n.
Next m lines each contain n space separated integers.
Output Format:
Print the number of valid paths.
Sample Input
3 4
1 0 0 0
0 0 0 0
0 0 2 -1
Sample Output
2
Constraints:
1 <= m, n <= 20
There is exactly one start and one end square.
''',
        solution='''
class Solution {
    private int paths = 0;

    public int uniquePathsIII(int[][] grid) {
        int toVisit = 0, startRow = 0, startCol = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] != -1) {
                    toVisit++;
                }
                if (grid[r][c] == 1) {
                    startRow = r;
                    startCol = c;
                }
            }
        }
        walk(grid, startRow, startCol, toVisit);
        return paths;
    }

    private void walk(int[][] grid, int r, int c, int remaining) {
        if (r < 0 || r >= grid.length || c < 0 || c >= grid[0].length
                || grid[r][c] == -1) {
            return;
        }
        if (grid[r][c] == 2) {
            if (remaining == 1) {
                paths++;
            }
            return;
        }
        int saved = grid[r][c];
        grid[r][c] = -1;
        walk(grid, r + 1, c, remaining - 1);
        walk(grid, r - 1, c, remaining - 1);
        walk(grid, r, c + 1, remaining - 1);
        walk(grid, r, c - 1, remaining - 1);
        grid[r][c] = saved;
    }
}
''',
    ),
]
