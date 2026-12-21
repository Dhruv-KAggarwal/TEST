UNIT = "Unit 3 - Greedy Algorithms"

ITEMS = [
    dict(
        lc=455, slug="assign-cookies", level="Easy", unit=UNIT,
        topic="Greedy sorting", title="Assign Cookies",
        question='''
Each child i has a greed factor g[i], the minimum size of a cookie that will
content them, and each cookie j has a size s[j]. You may give at most one
cookie to each child. Return the maximum number of children you can content.
Sort both arrays and walk them together, always giving the smallest cookie that
still satisfies the least greedy remaining child.
Input Format:
First line contains n and m, the number of children and cookies.
Second line contains n space separated greed factors.
Third line contains m space separated cookie sizes.
Output Format:
Print the number of content children.
Sample Input
3 2
1 2 3
1 1
Sample Output
1
Constraints:
1 <= n, m <= 3 * 10^4
Expected Time Complexity: O(n log n + m log m)
''',
        solution='''
class Solution {
    public int findContentChildren(int[] g, int[] s) {
        Arrays.sort(g);
        Arrays.sort(s);
        int child = 0, cookie = 0;
        while (child < g.length && cookie < s.length) {
            if (s[cookie] >= g[child]) {
                child++;
            }
            cookie++;
        }
        return child;
    }
}
''',
    ),
    dict(
        lc=860, slug="lemonade-change", level="Easy", unit=UNIT,
        topic="Greedy choice", title="Lemonade Change",
        question='''
At a lemonade stand each glass costs 5 dollars. Customers queue up and buy one
glass each, paying with a 5, 10 or 20 dollar bill. You must give the correct
change to every customer, and you start with no money. Return true if you can
serve every customer, otherwise false.
The greedy rule is to always hand back the largest bills you can when giving
change for a 20, because a 5 is far more useful later than a 10.
Input Format:
First line contains an integer n.
Second line contains n space separated bills.
Output Format:
Print true or false.
Sample Input
5
5 5 5 10 20
Sample Output
true
Constraints:
1 <= n <= 10^5
bills[i] is 5, 10 or 20.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public boolean lemonadeChange(int[] bills) {
        int fives = 0, tens = 0;
        for (int bill : bills) {
            if (bill == 5) {
                fives++;
            } else if (bill == 10) {
                if (fives == 0) {
                    return false;
                }
                fives--;
                tens++;
            } else {
                if (tens > 0 && fives > 0) {
                    tens--;
                    fives--;
                } else if (fives >= 3) {
                    fives -= 3;
                } else {
                    return false;
                }
            }
        }
        return true;
    }
}
''',
    ),
    dict(
        lc=435, slug="non-overlapping-intervals", level="Medium", unit=UNIT,
        topic="Interval scheduling", title="Non-overlapping Intervals",
        question='''
Given an array of intervals where intervals[i] = [start, end], return the
minimum number of intervals you need to remove so that the rest are
non-overlapping.
This is interval scheduling in disguise: keeping the most intervals is the
classic activity selection problem. Sort by end time and greedily keep every
interval that starts at or after the end of the last one kept. The answer is
the total count minus the number kept.
Input Format:
First line contains an integer n.
Next n lines each contain start and end.
Output Format:
Print the minimum number of intervals to remove.
Sample Input
4
1 2
2 3
3 4
1 3
Sample Output
1
Constraints:
1 <= n <= 10^5
Expected Time Complexity: O(n log n)
''',
        solution='''
class Solution {
    public int eraseOverlapIntervals(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[1], b[1]));
        int kept = 0;
        int lastEnd = Integer.MIN_VALUE;
        for (int[] interval : intervals) {
            if (interval[0] >= lastEnd) {
                kept++;
                lastEnd = interval[1];
            }
        }
        return intervals.length - kept;
    }
}
''',
    ),
    dict(
        lc=56, slug="merge-intervals", level="Medium", unit=UNIT,
        topic="Interval merging", title="Merge Intervals",
        question='''
Given an array of intervals where intervals[i] = [start, end], merge all
overlapping intervals and return an array of the non-overlapping intervals that
cover all the intervals in the input.
Sort by start time. Then walk the list keeping one current interval: if the
next one starts before the current ends, stretch the current end, otherwise
close the current interval and open a new one.
Input Format:
First line contains an integer n.
Next n lines each contain start and end.
Output Format:
Print each merged interval on its own line as two space separated integers.
Sample Input
4
1 3
2 6
8 10
15 18
Sample Output
1 6
8 10
15 18
Constraints:
1 <= n <= 10^4
Expected Time Complexity: O(n log n)
''',
        solution='''
class Solution {
    public int[][] merge(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        List<int[]> merged = new ArrayList<>();
        for (int[] interval : intervals) {
            if (!merged.isEmpty() && interval[0] <= merged.get(merged.size() - 1)[1]) {
                int[] last = merged.get(merged.size() - 1);
                last[1] = Math.max(last[1], interval[1]);
            } else {
                merged.add(new int[] { interval[0], interval[1] });
            }
        }
        return merged.toArray(new int[merged.size()][]);
    }
}
''',
    ),
    dict(
        lc=57, slug="insert-interval", level="Medium", unit=UNIT,
        topic="Interval merging", title="Insert Interval",
        question='''
You are given an array of non-overlapping intervals sorted by start time, and a
new interval. Insert the new interval so that the list stays sorted and
non-overlapping, merging where necessary. Return the resulting list.
Copy every interval that ends before the new one starts, then absorb every
interval that overlaps it into one widened interval, then copy the rest.
Input Format:
First line contains an integer n.
Next n lines each contain start and end of the existing intervals.
Last line contains the start and end of the new interval.
Output Format:
Print each resulting interval on its own line.
Sample Input
5
1 2
3 5
6 7
8 10
12 16
4 8
Sample Output
1 2
3 10
12 16
Constraints:
0 <= n <= 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int[][] insert(int[][] intervals, int[] newInterval) {
        List<int[]> result = new ArrayList<>();
        int i = 0, n = intervals.length;
        while (i < n && intervals[i][1] < newInterval[0]) {
            result.add(intervals[i]);
            i++;
        }
        int start = newInterval[0], end = newInterval[1];
        while (i < n && intervals[i][0] <= end) {
            start = Math.min(start, intervals[i][0]);
            end = Math.max(end, intervals[i][1]);
            i++;
        }
        result.add(new int[] { start, end });
        while (i < n) {
            result.add(intervals[i]);
            i++;
        }
        return result.toArray(new int[result.size()][]);
    }
}
''',
    ),
    dict(
        lc=452, slug="minimum-number-of-arrows-to-burst-balloons",
        level="Medium", unit=UNIT, topic="Interval scheduling",
        title="Minimum Number of Arrows to Burst Balloons",
        question='''
There are spherical balloons taped to a wall. Each balloon is given as
points[i] = [xstart, xend], the horizontal span it covers. An arrow shot
straight up at coordinate x bursts every balloon whose span contains x. Return
the minimum number of arrows that must be shot to burst all the balloons.
Sort by the right end. Shoot at the right end of the first balloon, which
bursts every balloon that starts at or before it, then move on to the first
balloon the arrow missed.
Input Format:
First line contains an integer n.
Next n lines each contain xstart and xend.
Output Format:
Print the minimum number of arrows.
Sample Input
4
10 16
2 8
1 6
7 12
Sample Output
2
Constraints:
1 <= n <= 10^5
Expected Time Complexity: O(n log n)
''',
        solution='''
class Solution {
    public int findMinArrowShots(int[][] points) {
        Arrays.sort(points, (a, b) -> Integer.compare(a[1], b[1]));
        int arrows = 0;
        long lastShot = Long.MIN_VALUE;
        for (int[] balloon : points) {
            if (balloon[0] > lastShot) {
                arrows++;
                lastShot = balloon[1];
            }
        }
        return arrows;
    }
}
''',
    ),
    dict(
        lc=621, slug="task-scheduler", level="Medium", unit=UNIT,
        topic="Greedy task scheduling", title="Task Scheduler",
        question='''
You are given an array of CPU tasks, each labelled with a letter, and a
non-negative integer n, the cooling interval: two identical tasks must be
separated by at least n other intervals. Each task takes one unit of time.
Return the minimum number of intervals needed to finish all the tasks.
The most frequent task decides the answer. It forms maxCount - 1 blocks each of
width n + 1, plus one final group holding every task tied for most frequent.
If there are enough distinct tasks to fill the idle slots, the answer is simply
the number of tasks.
Input Format:
First line contains the number of tasks and n.
Second line contains the task labels separated by spaces.
Output Format:
Print the minimum number of intervals.
Sample Input
6 2
A A A B B B
Sample Output
8
Constraints:
1 <= tasks.length <= 10^4
0 <= n <= 100
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int leastInterval(char[] tasks, int n) {
        int[] counts = new int[26];
        for (char task : tasks) {
            counts[task - 'A']++;
        }
        int maxCount = 0;
        for (int count : counts) {
            maxCount = Math.max(maxCount, count);
        }
        int tied = 0;
        for (int count : counts) {
            if (count == maxCount) {
                tied++;
            }
        }
        int slots = (maxCount - 1) * (n + 1) + tied;
        return Math.max(slots, tasks.length);
    }
}
''',
    ),
    dict(
        lc=763, slug="partition-labels", level="Medium", unit=UNIT,
        topic="Greedy partitioning", title="Partition Labels",
        question='''
You are given a string s. Partition it into as many parts as possible so that
each letter appears in at most one part. Return a list of the sizes of those
parts, in order.
Record the last index of every letter. Then sweep the string keeping the
furthest last-index seen so far; when the current position reaches it, the
current part is complete because no letter inside it appears later.
Input Format:
A single line containing the string s.
Output Format:
Print the sizes of the parts separated by spaces.
Sample Input
ababcbacadefegdehijhklij
Sample Output
9 7 8
Constraints:
1 <= s.length <= 500
s consists of lowercase English letters.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public List<Integer> partitionLabels(String s) {
        int[] lastIndex = new int[26];
        for (int i = 0; i < s.length(); i++) {
            lastIndex[s.charAt(i) - 'a'] = i;
        }
        List<Integer> sizes = new ArrayList<>();
        int start = 0, end = 0;
        for (int i = 0; i < s.length(); i++) {
            end = Math.max(end, lastIndex[s.charAt(i) - 'a']);
            if (i == end) {
                sizes.add(end - start + 1);
                start = i + 1;
            }
        }
        return sizes;
    }
}
''',
    ),
    dict(
        lc=406, slug="queue-reconstruction-by-height", level="Medium",
        unit=UNIT, topic="Greedy sorting + insertion",
        title="Queue Reconstruction by Height",
        question='''
You are given an array people where people[i] = [h, k]: h is the height of the
i-th person and k is the number of people in front of them who are at least as
tall. Reconstruct and return the queue.
Sort the tallest first, breaking ties by smaller k. Insert each person at index
k. Shorter people inserted later never disturb the counts of the taller ones
already placed, because they are invisible to them.
Input Format:
First line contains an integer n.
Next n lines each contain h and k.
Output Format:
Print each person of the reconstructed queue on its own line.
Sample Input
6
7 0
4 4
7 1
5 0
6 1
5 2
Sample Output
5 0
7 0
5 2
6 1
4 4
7 1
Constraints:
1 <= n <= 2000
Expected Time Complexity: O(n^2)
''',
        solution='''
class Solution {
    public int[][] reconstructQueue(int[][] people) {
        Arrays.sort(people, (a, b) -> a[0] == b[0]
                ? Integer.compare(a[1], b[1])
                : Integer.compare(b[0], a[0]));
        List<int[]> queue = new ArrayList<>();
        for (int[] person : people) {
            queue.add(person[1], person);
        }
        return queue.toArray(new int[queue.size()][]);
    }
}
''',
    ),
    dict(
        lc=135, slug="candy", level="Hard", unit=UNIT,
        topic="Two-pass greedy", title="Candy",
        question='''
There are n children standing in a line, each with a rating value. You are
giving candies to them subject to two rules: every child must get at least one
candy, and a child with a higher rating than an immediate neighbour must get
more candies than that neighbour. Return the minimum number of candies needed.
Make two passes. Left to right, give one more than the left neighbour whenever
the rating rises. Right to left, do the same for the right neighbour, taking
the maximum of the two demands so both rules hold at once.
Input Format:
First line contains an integer n.
Second line contains n space separated ratings.
Output Format:
Print the minimum number of candies.
Sample Input
3
1 0 2
Sample Output
5
Constraints:
1 <= n <= 2 * 10^4
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int candy(int[] ratings) {
        int n = ratings.length;
        int[] candies = new int[n];
        Arrays.fill(candies, 1);
        for (int i = 1; i < n; i++) {
            if (ratings[i] > ratings[i - 1]) {
                candies[i] = candies[i - 1] + 1;
            }
        }
        for (int i = n - 2; i >= 0; i--) {
            if (ratings[i] > ratings[i + 1]) {
                candies[i] = Math.max(candies[i], candies[i + 1] + 1);
            }
        }
        int total = 0;
        for (int c : candies) {
            total += c;
        }
        return total;
    }
}
''',
    ),
    dict(
        lc=630, slug="course-schedule-iii", level="Hard", unit=UNIT,
        topic="Greedy with a heap", title="Course Schedule III",
        question='''
There are n courses, where courses[i] = [duration, lastDay] means the course
takes duration days and must be finished on or before lastDay. You start on day
1 and can take only one course at a time. Return the maximum number of courses
you can take.
Sort by deadline and take every course you can. When a course no longer fits,
drop the longest course taken so far if it is longer than the current one: that
frees the most time without reducing the count. A max-heap of durations keeps
the longest course at hand.
Input Format:
First line contains an integer n.
Next n lines each contain duration and lastDay.
Output Format:
Print the maximum number of courses.
Sample Input
4
100 200
200 1300
1000 1250
2000 3200
Sample Output
3
Constraints:
1 <= n <= 10^4
Expected Time Complexity: O(n log n)
''',
        solution='''
class Solution {
    public int scheduleCourse(int[][] courses) {
        Arrays.sort(courses, (a, b) -> Integer.compare(a[1], b[1]));
        PriorityQueue<Integer> taken = new PriorityQueue<>(Collections.reverseOrder());
        int day = 0;
        for (int[] course : courses) {
            if (day + course[0] <= course[1]) {
                day += course[0];
                taken.offer(course[0]);
            } else if (!taken.isEmpty() && taken.peek() > course[0]) {
                day += course[0] - taken.poll();
                taken.offer(course[0]);
            }
        }
        return taken.size();
    }
}
''',
    ),
    dict(
        lc=1383, slug="maximum-performance-of-a-team", level="Hard", unit=UNIT,
        topic="Greedy with a heap", title="Maximum Performance of a Team",
        question='''
You are given n engineers with speed[i] and efficiency[i]. Choose at most k of
them to form a team. The performance of a team is the sum of their speeds
multiplied by the minimum efficiency among them. Return the maximum
performance modulo 10^9 + 7.
Sort the engineers by efficiency descending. Walking the list, the current
engineer's efficiency is the minimum for any team drawn from the prefix so far,
so you simply want the k largest speeds in that prefix. A min-heap of size k
maintains exactly that.
Input Format:
First line contains n and k.
Second line contains n space separated speeds.
Third line contains n space separated efficiencies.
Output Format:
Print the maximum performance modulo 10^9 + 7.
Sample Input
6 2
2 10 3 1 5 8
5 4 3 9 7 2
Sample Output
60
Constraints:
1 <= k <= n <= 10^5
Expected Time Complexity: O(n log n)
''',
        solution='''
class Solution {
    public int maxPerformance(int n, int[] speed, int[] efficiency, int k) {
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) {
            order[i] = i;
        }
        Arrays.sort(order, (a, b) -> Integer.compare(efficiency[b], efficiency[a]));
        PriorityQueue<Integer> slowest = new PriorityQueue<>();
        long speedSum = 0, best = 0;
        for (int index : order) {
            if (slowest.size() == k) {
                speedSum -= slowest.poll();
            }
            slowest.offer(speed[index]);
            speedSum += speed[index];
            best = Math.max(best, speedSum * efficiency[index]);
        }
        return (int) (best % 1000000007L);
    }
}
''',
    ),
]
