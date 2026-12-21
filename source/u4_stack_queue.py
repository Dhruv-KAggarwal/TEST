UNIT = "Unit 4 - Stack and Queue"

ITEMS = [
    dict(
        lc=20, slug="valid-parentheses", level="Easy", unit=UNIT,
        topic="Stack", title="Valid Parentheses",
        question='''
Given a string s containing just the characters (, ), {, }, [ and ], determine
if the input string is valid. A string is valid when every open bracket is
closed by the same type of bracket and in the correct order.
Push every opening bracket. On a closing bracket the stack top must be its
matching partner, otherwise the string is invalid. At the end the stack must be
empty.
Input Format:
First line contains an integer T, the number of test cases.
Each of the next T lines contains a string s.
Output Format:
For each test case print true or false on a new line.
Sample Input
3
()
()[]{}
(]
Sample Output
true
true
false
Constraints:
1 <= s.length <= 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public boolean isValid(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{') {
                stack.push(c);
            } else {
                if (stack.isEmpty()) {
                    return false;
                }
                char open = stack.pop();
                if ((c == ')' && open != '(')
                        || (c == ']' && open != '[')
                        || (c == '}' && open != '{')) {
                    return false;
                }
            }
        }
        return stack.isEmpty();
    }
}
''',
    ),
    dict(
        lc=155, slug="min-stack", level="Medium", unit=UNIT,
        topic="Stack design", title="Min Stack",
        question='''
Design a stack that supports push, pop, top and retrieving the minimum element
in constant time. Implement the MinStack class with push(val), pop(), top() and
getMin().
Keep a second stack that holds the minimum of everything below it. Push the
smaller of the new value and the current minimum onto it with every push, and
pop them together, so getMin is just a peek.
Input Format:
First line contains an integer q, the number of operations.
Each of the next q lines contains an operation: push x, pop, top or getMin.
Output Format:
Print the result of each top and getMin call on a new line.
Sample Input
6
push -2
push 0
push -3
getMin
pop
getMin
Sample Output
-3
-2
Constraints:
At most 3 * 10^4 calls will be made.
Expected Time Complexity: O(1) per operation
''',
        solution='''
class MinStack {
    private Deque<Integer> values = new ArrayDeque<>();
    private Deque<Integer> minima = new ArrayDeque<>();

    public void push(int val) {
        values.push(val);
        minima.push(minima.isEmpty() ? val : Math.min(val, minima.peek()));
    }

    public void pop() {
        values.pop();
        minima.pop();
    }

    public int top() {
        return values.peek();
    }

    public int getMin() {
        return minima.peek();
    }
}
''',
    ),
    dict(
        lc=232, slug="implement-queue-using-stacks", level="Easy", unit=UNIT,
        topic="Queue design", title="Implement Queue using Stacks",
        question='''
Implement a first in first out queue using only two stacks. The queue must
support push, pop, peek and empty, and you may only use the standard stack
operations push to top, peek or pop from top, size and is empty.
Push always goes to the input stack. When you need the front element, move
everything from the input stack to the output stack if the output stack is
empty, which reverses the order. Each element moves at most twice, so the
amortised cost is O(1).
Input Format:
First line contains an integer q, the number of operations.
Each of the next q lines contains push x, pop, peek or empty.
Output Format:
Print the result of each pop, peek and empty call on a new line.
Sample Input
5
push 1
push 2
peek
pop
empty
Sample Output
1
1
false
Constraints:
At most 100 calls will be made.
Expected Time Complexity: O(1) amortised
''',
        solution='''
class MyQueue {
    private Deque<Integer> input = new ArrayDeque<>();
    private Deque<Integer> output = new ArrayDeque<>();

    public void push(int x) {
        input.push(x);
    }

    public int pop() {
        shiftIfNeeded();
        return output.pop();
    }

    public int peek() {
        shiftIfNeeded();
        return output.peek();
    }

    public boolean empty() {
        return input.isEmpty() && output.isEmpty();
    }

    private void shiftIfNeeded() {
        if (output.isEmpty()) {
            while (!input.isEmpty()) {
                output.push(input.pop());
            }
        }
    }
}
''',
    ),
    dict(
        lc=150, slug="evaluate-reverse-polish-notation", level="Medium",
        unit=UNIT, topic="Expression evaluation",
        title="Evaluate Reverse Polish Notation",
        question='''
You are given an array of strings tokens representing an arithmetic expression
in Reverse Polish Notation. Evaluate the expression and return the integer
result. The valid operators are +, -, * and /, and division truncates towards
zero.
Push every number. On an operator, pop the two most recent operands, apply the
operator with the first popped value on the right-hand side, and push the
result back.
Input Format:
First line contains an integer n.
Second line contains n space separated tokens.
Output Format:
Print the value of the expression.
Sample Input
5
2 1 + 3 *
Sample Output
9
Constraints:
1 <= n <= 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int evalRPN(String[] tokens) {
        Deque<Integer> stack = new ArrayDeque<>();
        for (String token : tokens) {
            if (token.equals("+") || token.equals("-")
                    || token.equals("*") || token.equals("/")) {
                int right = stack.pop();
                int left = stack.pop();
                switch (token) {
                    case "+": stack.push(left + right); break;
                    case "-": stack.push(left - right); break;
                    case "*": stack.push(left * right); break;
                    default:  stack.push(left / right); break;
                }
            } else {
                stack.push(Integer.parseInt(token));
            }
        }
        return stack.pop();
    }
}
''',
    ),
    dict(
        lc=739, slug="daily-temperatures", level="Medium", unit=UNIT,
        topic="Monotonic stack", title="Daily Temperatures",
        question='''
Given an array of integers temperatures representing the daily temperatures,
return an array answer such that answer[i] is the number of days you have to
wait after the i-th day to get a warmer temperature. If there is no future day
for which this is possible, answer[i] is 0.
Keep a stack of indices whose answers are still unknown, with temperatures in
decreasing order. When a warmer day arrives, it resolves every colder index on
top of the stack.
Input Format:
First line contains an integer n.
Second line contains n space separated temperatures.
Output Format:
Print the answer array separated by spaces.
Sample Input
8
73 74 75 71 69 72 76 73
Sample Output
1 1 4 2 1 1 0 0
Constraints:
1 <= n <= 10^5
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int[] dailyTemperatures(int[] temperatures) {
        int n = temperatures.length;
        int[] answer = new int[n];
        Deque<Integer> stack = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!stack.isEmpty() && temperatures[stack.peek()] < temperatures[i]) {
                int day = stack.pop();
                answer[day] = i - day;
            }
            stack.push(i);
        }
        return answer;
    }
}
''',
    ),
    dict(
        lc=496, slug="next-greater-element-i", level="Easy", unit=UNIT,
        topic="Monotonic stack", title="Next Greater Element I",
        question='''
You are given two distinct 0-indexed integer arrays nums1 and nums2, where
nums1 is a subset of nums2. For each value in nums1, find the first value to
its right in nums2 that is greater than it. If there is none the answer is -1.
Return an array of those answers in the order of nums1.
Sweep nums2 once with a decreasing stack and record every resolved next greater
element in a hash map, then look up each value of nums1 in that map.
Input Format:
First line contains n and m, the sizes of nums1 and nums2.
Second line contains n space separated integers, nums1.
Third line contains m space separated integers, nums2.
Output Format:
Print the answers separated by spaces.
Sample Input
3 4
4 1 2
1 3 4 2
Sample Output
-1 3 -1
Constraints:
1 <= n <= m <= 1000
All integers are unique.
Expected Time Complexity: O(n + m)
''',
        solution='''
class Solution {
    public int[] nextGreaterElement(int[] nums1, int[] nums2) {
        Map<Integer, Integer> nextGreater = new HashMap<>();
        Deque<Integer> stack = new ArrayDeque<>();
        for (int value : nums2) {
            while (!stack.isEmpty() && stack.peek() < value) {
                nextGreater.put(stack.pop(), value);
            }
            stack.push(value);
        }
        int[] answer = new int[nums1.length];
        for (int i = 0; i < nums1.length; i++) {
            answer[i] = nextGreater.getOrDefault(nums1[i], -1);
        }
        return answer;
    }
}
''',
    ),
    dict(
        lc=503, slug="next-greater-element-ii", level="Medium", unit=UNIT,
        topic="Monotonic stack on a circular array",
        title="Next Greater Element II",
        question='''
Given a circular integer array nums, return the next greater number for every
element. The next greater number of x is the first greater number to its
traversing order next, and because the array is circular the search wraps
around to the beginning. If it does not exist, the answer is -1.
Run the monotonic stack over two passes of the array, using index modulo n.
The second pass lets elements near the end find their answer at the front.
Input Format:
First line contains an integer n.
Second line contains n space separated integers.
Output Format:
Print the answers separated by spaces.
Sample Input
3
1 2 1
Sample Output
2 -1 2
Constraints:
1 <= n <= 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int[] nextGreaterElements(int[] nums) {
        int n = nums.length;
        int[] answer = new int[n];
        Arrays.fill(answer, -1);
        Deque<Integer> stack = new ArrayDeque<>();
        for (int i = 0; i < 2 * n; i++) {
            int value = nums[i % n];
            while (!stack.isEmpty() && nums[stack.peek()] < value) {
                answer[stack.pop()] = value;
            }
            if (i < n) {
                stack.push(i);
            }
        }
        return answer;
    }
}
''',
    ),
    dict(
        lc=84, slug="largest-rectangle-in-histogram", level="Hard", unit=UNIT,
        topic="Monotonic stack", title="Largest Rectangle in Histogram",
        question='''
Given an array of integers heights representing the histogram's bar heights
where the width of each bar is 1, return the area of the largest rectangle in
the histogram.
For each bar, the widest rectangle of that height stretches until a shorter bar
appears on either side. An increasing stack of indices finds both boundaries in
one pass: when a bar shorter than the stack top arrives, the popped bar's
rectangle is closed off on the right by the current index and on the left by
the new stack top.
Input Format:
First line contains an integer n.
Second line contains n space separated heights.
Output Format:
Print the largest rectangle area.
Sample Input
6
2 1 5 6 2 3
Sample Output
10
Constraints:
1 <= n <= 10^5
0 <= heights[i] <= 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int largestRectangleArea(int[] heights) {
        int n = heights.length;
        Deque<Integer> stack = new ArrayDeque<>();
        int best = 0;
        for (int i = 0; i <= n; i++) {
            int current = (i == n) ? 0 : heights[i];
            while (!stack.isEmpty() && heights[stack.peek()] >= current) {
                int height = heights[stack.pop()];
                int left = stack.isEmpty() ? -1 : stack.peek();
                best = Math.max(best, height * (i - left - 1));
            }
            stack.push(i);
        }
        return best;
    }
}
''',
    ),
    dict(
        lc=85, slug="maximal-rectangle", level="Hard", unit=UNIT,
        topic="Monotonic stack on a matrix", title="Maximal Rectangle",
        question='''
Given a rows x cols binary matrix filled with 0s and 1s, find the largest
rectangle containing only 1s and return its area.
Treat every row as the base of a histogram: heights[c] is how many consecutive
1s end at this row in column c. Reset a column to 0 whenever you meet a 0.
Then run the largest rectangle in histogram routine once per row.
Input Format:
First line contains rows and cols.
Next rows lines each contain cols characters, 0 or 1, separated by spaces.
Output Format:
Print the area of the largest rectangle of 1s.
Sample Input
4 5
1 0 1 0 0
1 0 1 1 1
1 1 1 1 1
1 0 0 1 0
Sample Output
6
Constraints:
1 <= rows, cols <= 200
Expected Time Complexity: O(rows * cols)
''',
        solution='''
class Solution {
    public int maximalRectangle(char[][] matrix) {
        if (matrix.length == 0) {
            return 0;
        }
        int cols = matrix[0].length;
        int[] heights = new int[cols];
        int best = 0;
        for (char[] row : matrix) {
            for (int c = 0; c < cols; c++) {
                heights[c] = (row[c] == '1') ? heights[c] + 1 : 0;
            }
            best = Math.max(best, largestRectangleArea(heights));
        }
        return best;
    }

    private int largestRectangleArea(int[] heights) {
        int n = heights.length;
        Deque<Integer> stack = new ArrayDeque<>();
        int best = 0;
        for (int i = 0; i <= n; i++) {
            int current = (i == n) ? 0 : heights[i];
            while (!stack.isEmpty() && heights[stack.peek()] >= current) {
                int height = heights[stack.pop()];
                int left = stack.isEmpty() ? -1 : stack.peek();
                best = Math.max(best, height * (i - left - 1));
            }
            stack.push(i);
        }
        return best;
    }
}
''',
    ),
    dict(
        lc=901, slug="online-stock-span", level="Medium", unit=UNIT,
        topic="Monotonic stack", title="Online Stock Span",
        question='''
Design an algorithm that collects daily price quotes for a stock and returns
the span of the stock's price for the current day. The span is the maximum
number of consecutive days, ending today and going backwards, for which the
price was less than or equal to today's price. Implement the StockSpanner class
with a next(price) method.
Keep a stack of (price, span) pairs in decreasing price order. Every earlier
day whose price is not greater than today is absorbed into today's span, and
its own span is added in one step.
Input Format:
First line contains an integer q, the number of calls.
Second line contains q space separated prices.
Output Format:
Print the span returned by each call, separated by spaces.
Sample Input
7
100 80 60 70 60 75 85
Sample Output
1 1 1 2 1 4 6
Constraints:
1 <= q <= 10^4
Expected Time Complexity: O(1) amortised per call
''',
        solution='''
class StockSpanner {
    private Deque<int[]> stack = new ArrayDeque<>();

    public int next(int price) {
        int span = 1;
        while (!stack.isEmpty() && stack.peek()[0] <= price) {
            span += stack.pop()[1];
        }
        stack.push(new int[] { price, span });
        return span;
    }
}
''',
    ),
    dict(
        lc=622, slug="design-circular-queue", level="Medium", unit=UNIT,
        topic="Circular queue", title="Design Circular Queue",
        question='''
Design your implementation of a circular queue, a linear data structure in
which the operations are performed on a FIFO basis and the last position is
connected back to the first to make a circle. Implement MyCircularQueue with
enQueue, deQueue, Front, Rear, isEmpty and isFull.
Store the elements in a fixed array with a head index and a count. The tail
position is (head + count) modulo capacity, so no element ever has to be moved.
Input Format:
First line contains the capacity k and the number of operations q.
Each of the next q lines contains an operation.
Output Format:
Print the result of each operation that returns a value, on a new line.
Sample Input
3 5
enQueue 1
enQueue 2
enQueue 3
enQueue 4
Rear
Sample Output
true
true
true
false
3
Constraints:
1 <= k <= 1000
Expected Time Complexity: O(1) per operation
''',
        solution='''
class MyCircularQueue {
    private int[] data;
    private int head = 0;
    private int count = 0;

    public MyCircularQueue(int k) {
        data = new int[k];
    }

    public boolean enQueue(int value) {
        if (isFull()) {
            return false;
        }
        data[(head + count) % data.length] = value;
        count++;
        return true;
    }

    public boolean deQueue() {
        if (isEmpty()) {
            return false;
        }
        head = (head + 1) % data.length;
        count--;
        return true;
    }

    public int Front() {
        return isEmpty() ? -1 : data[head];
    }

    public int Rear() {
        return isEmpty() ? -1 : data[(head + count - 1) % data.length];
    }

    public boolean isEmpty() {
        return count == 0;
    }

    public boolean isFull() {
        return count == data.length;
    }
}
''',
    ),
    # Sliding Window Maximum (239) is listed twice in the roadmap, under
    # sliding window and again here. It lives in u2c_sliding_window.py; the
    # builder skips this repeat.
    dict(
        lc=239, slug="sliding-window-maximum", level="Hard", unit=UNIT,
        topic="Monotonic deque", title="Sliding Window Maximum",
        question="see Unit 2",
        solution="class Solution { }",
    ),
]
