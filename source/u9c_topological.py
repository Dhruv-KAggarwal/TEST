UNIT = "Unit 9 - Graphs"
TOPIC = "Topological sorting"

ITEMS = [
    dict(
        lc=207, slug="course-schedule", level="Medium", unit=UNIT, topic=TOPIC,
        title="Course Schedule",
        question='''
There are numCourses courses labelled 0 to numCourses - 1. You are given
prerequisites where prerequisites[i] = [a, b] means you must take course b
before course a. Return true if you can finish all the courses.
You can finish them exactly when the prerequisite graph has no cycle. Use
Kahn's algorithm: repeatedly take a course whose indegree has fallen to zero
and relax its outgoing edges. If fewer than numCourses are processed, a cycle
remains.
Input Format:
First line contains numCourses and the number of prerequisite pairs m.
Next m lines each contain a and b.
Output Format:
Print true or false.
Sample Input
2 1
1 0
Sample Output
true
Constraints:
1 <= numCourses <= 2000
Expected Time Complexity: O(numCourses + m)
''',
        solution='''
class Solution {
    public boolean canFinish(int numCourses, int[][] prerequisites) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) {
            graph.add(new ArrayList<>());
        }
        int[] indegree = new int[numCourses];
        for (int[] pair : prerequisites) {
            graph.get(pair[1]).add(pair[0]);
            indegree[pair[0]]++;
        }
        Queue<Integer> ready = new LinkedList<>();
        for (int course = 0; course < numCourses; course++) {
            if (indegree[course] == 0) {
                ready.offer(course);
            }
        }
        int finished = 0;
        while (!ready.isEmpty()) {
            int course = ready.poll();
            finished++;
            for (int next : graph.get(course)) {
                if (--indegree[next] == 0) {
                    ready.offer(next);
                }
            }
        }
        return finished == numCourses;
    }
}
''',
    ),
    dict(
        lc=210, slug="course-schedule-ii", level="Medium", unit=UNIT,
        topic=TOPIC, title="Course Schedule II",
        question='''
There are numCourses courses labelled 0 to numCourses - 1 and a list of
prerequisite pairs, where [a, b] means b must be taken before a. Return an
ordering of the courses you should take to finish them all. If there are
several valid orderings return any of them, and if it is impossible return an
empty array.
This is Course Schedule plus bookkeeping: record the order in which Kahn's
algorithm removes the courses. That sequence is a topological order, provided
every course was removed.
Input Format:
First line contains numCourses and the number of prerequisite pairs m.
Next m lines each contain a and b.
Output Format:
Print a valid order separated by spaces, or an empty line if impossible.
Sample Input
4 4
1 0
2 0
3 1
3 2
Sample Output
0 1 2 3
Constraints:
1 <= numCourses <= 2000
Expected Time Complexity: O(numCourses + m)
''',
        solution='''
class Solution {
    public int[] findOrder(int numCourses, int[][] prerequisites) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) {
            graph.add(new ArrayList<>());
        }
        int[] indegree = new int[numCourses];
        for (int[] pair : prerequisites) {
            graph.get(pair[1]).add(pair[0]);
            indegree[pair[0]]++;
        }
        Queue<Integer> ready = new LinkedList<>();
        for (int course = 0; course < numCourses; course++) {
            if (indegree[course] == 0) {
                ready.offer(course);
            }
        }
        int[] order = new int[numCourses];
        int filled = 0;
        while (!ready.isEmpty()) {
            int course = ready.poll();
            order[filled++] = course;
            for (int next : graph.get(course)) {
                if (--indegree[next] == 0) {
                    ready.offer(next);
                }
            }
        }
        return filled == numCourses ? order : new int[] {};
    }
}
''',
    ),
    dict(
        lc=797, slug="all-paths-from-source-to-target", level="Medium",
        unit=UNIT, topic="DFS on a DAG",
        title="All Paths From Source to Target",
        question='''
Given a directed acyclic graph of n nodes labelled 0 to n - 1, find all
possible paths from node 0 to node n - 1 and return them in any order. The
graph is given as an adjacency list where graph[i] holds the nodes you can
reach directly from node i.
Because the graph is acyclic no visited set is needed: simply walk forward from
node 0, recording the path, and emit it whenever the last node is reached.
Input Format:
First line contains an integer n.
Next n lines each contain the nodes reachable from node i, separated by spaces.
Output Format:
Print each path on its own line, nodes separated by spaces.
Sample Input
4
1 2
3
3

Sample Output
0 1 3
0 2 3
Constraints:
2 <= n <= 15
The graph is a DAG.
''',
        solution='''
class Solution {
    public List<List<Integer>> allPathsSourceTarget(int[][] graph) {
        List<List<Integer>> result = new ArrayList<>();
        List<Integer> path = new ArrayList<>();
        path.add(0);
        walk(graph, 0, path, result);
        return result;
    }

    private void walk(int[][] graph, int node, List<Integer> path,
                      List<List<Integer>> result) {
        if (node == graph.length - 1) {
            result.add(new ArrayList<>(path));
            return;
        }
        for (int next : graph[node]) {
            path.add(next);
            walk(graph, next, path, result);
            path.remove(path.size() - 1);
        }
    }
}
''',
    ),
    dict(
        lc=1136, slug="parallel-courses", level="Medium", unit=UNIT,
        topic="DAG longest path", title="Parallel Courses",
        question='''
You are given n courses labelled 1 to n and a list of prerequisite relations
where [a, b] means a must be taken before b. In one semester you may take any
number of courses, provided all their prerequisites were taken in earlier
semesters. Return the minimum number of semesters needed, or -1 if it is
impossible.
Run Kahn's algorithm level by level: everything available at once forms one
semester. The number of levels is the longest path in the DAG, which is exactly
the answer. A leftover course means a cycle, so return -1.
Input Format:
First line contains n and the number of relations m.
Next m lines each contain a and b.
Output Format:
Print the minimum number of semesters, or -1.
Sample Input
3 2
1 3
2 3
Sample Output
2
Constraints:
1 <= n <= 5000
Expected Time Complexity: O(n + m)
''',
        solution='''
class Solution {
    public int minimumSemesters(int n, int[][] relations) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i <= n; i++) {
            graph.add(new ArrayList<>());
        }
        int[] indegree = new int[n + 1];
        for (int[] relation : relations) {
            graph.get(relation[0]).add(relation[1]);
            indegree[relation[1]]++;
        }
        Queue<Integer> ready = new LinkedList<>();
        for (int course = 1; course <= n; course++) {
            if (indegree[course] == 0) {
                ready.offer(course);
            }
        }
        int semesters = 0, studied = 0;
        while (!ready.isEmpty()) {
            semesters++;
            int size = ready.size();
            for (int i = 0; i < size; i++) {
                int course = ready.poll();
                studied++;
                for (int next : graph.get(course)) {
                    if (--indegree[next] == 0) {
                        ready.offer(next);
                    }
                }
            }
        }
        return studied == n ? semesters : -1;
    }
}
''',
    ),
]
