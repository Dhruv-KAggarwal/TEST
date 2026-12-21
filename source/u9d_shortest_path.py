UNIT = "Unit 9 - Graphs"

ITEMS = [
    dict(
        lc=743, slug="network-delay-time", level="Medium", unit=UNIT,
        topic="Dijkstra", title="Network Delay Time",
        question='''
You are given a network of n nodes labelled 1 to n and a list of travel times
as directed edges times[i] = [u, v, w], where w is the time a signal takes to
travel from u to v. A signal is sent from node k. Return the time it takes for
all n nodes to receive the signal, or -1 if that is impossible.
The answer is the largest shortest-path distance from k. Run Dijkstra's
algorithm with a min-heap keyed on distance: pop the nearest unsettled node,
relax its outgoing edges, and skip any heap entry that is already stale.
Input Format:
First line contains n, the number of edges m, and the source k.
Next m lines each contain u, v and w.
Output Format:
Print the time for every node to receive the signal, or -1.
Sample Input
4 3 2
2 1 1
2 3 1
3 4 1
Sample Output
2
Constraints:
1 <= n <= 100
1 <= m <= 6000
Expected Time Complexity: O(m log n)
''',
        solution='''
class Solution {
    public int networkDelayTime(int[][] times, int n, int k) {
        List<List<int[]>> graph = new ArrayList<>();
        for (int i = 0; i <= n; i++) {
            graph.add(new ArrayList<>());
        }
        for (int[] edge : times) {
            graph.get(edge[0]).add(new int[] { edge[1], edge[2] });
        }
        int[] distance = new int[n + 1];
        Arrays.fill(distance, Integer.MAX_VALUE);
        distance[k] = 0;
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
        heap.offer(new int[] { k, 0 });
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            if (top[1] > distance[top[0]]) {
                continue;
            }
            for (int[] edge : graph.get(top[0])) {
                int candidate = top[1] + edge[1];
                if (candidate < distance[edge[0]]) {
                    distance[edge[0]] = candidate;
                    heap.offer(new int[] { edge[0], candidate });
                }
            }
        }
        int slowest = 0;
        for (int node = 1; node <= n; node++) {
            if (distance[node] == Integer.MAX_VALUE) {
                return -1;
            }
            slowest = Math.max(slowest, distance[node]);
        }
        return slowest;
    }
}
''',
    ),
    dict(
        lc=1631, slug="path-with-minimum-effort", level="Medium", unit=UNIT,
        topic="Dijkstra on a grid", title="Path With Minimum Effort",
        question='''
You are given an m x n grid of heights. You start at the top left cell and want
to reach the bottom right, moving in four directions. The effort of a route is
the maximum absolute difference in height between two consecutive cells of that
route. Return the minimum effort required.
This is Dijkstra with a different cost rule: instead of adding edge weights,
the cost of a path is the maximum edge on it. Relax a neighbour whenever the
larger of the current effort and this step's height difference beats the best
effort recorded for that cell.
Input Format:
First line contains m and n.
Next m lines each contain n space separated heights.
Output Format:
Print the minimum effort.
Sample Input
3 3
1 2 2
3 8 2
5 3 5
Sample Output
2
Constraints:
1 <= m, n <= 100
Expected Time Complexity: O(m * n * log(m * n))
''',
        solution='''
class Solution {
    public int minimumEffortPath(int[][] heights) {
        int rows = heights.length, cols = heights[0].length;
        int[][] effort = new int[rows][cols];
        for (int[] row : effort) {
            Arrays.fill(row, Integer.MAX_VALUE);
        }
        effort[0][0] = 0;
        // heap entries are { effort, row, col }
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        heap.offer(new int[] { 0, 0, 0 });
        int[][] directions = { { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 } };
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            int cost = top[0], r = top[1], c = top[2];
            if (r == rows - 1 && c == cols - 1) {
                return cost;
            }
            if (cost > effort[r][c]) {
                continue;
            }
            for (int[] d : directions) {
                int nr = r + d[0], nc = c + d[1];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) {
                    continue;
                }
                int step = Math.abs(heights[nr][nc] - heights[r][c]);
                int candidate = Math.max(cost, step);
                if (candidate < effort[nr][nc]) {
                    effort[nr][nc] = candidate;
                    heap.offer(new int[] { candidate, nr, nc });
                }
            }
        }
        return 0;
    }
}
''',
    ),
    dict(
        lc=787, slug="cheapest-flights-within-k-stops", level="Medium",
        unit=UNIT, topic="Bellman-Ford",
        title="Cheapest Flights Within K Stops",
        question='''
There are n cities connected by some number of flights, given as
flights[i] = [from, to, price]. Return the cheapest price from src to dst with
at most k stops, or -1 if there is no such route.
Plain Dijkstra does not respect the stop limit. Use Bellman-Ford relaxed
exactly k + 1 times: after round r, the distances hold the cheapest routes
using at most r edges. Relax from a snapshot of the previous round so that one
round cannot chain two flights together.
Input Format:
First line contains n, the number of flights m, src, dst and k.
Next m lines each contain from, to and price.
Output Format:
Print the cheapest price, or -1.
Sample Input
4 4 0 3 1
0 1 100
1 2 100
2 3 100
0 3 500
Sample Output
500
Constraints:
1 <= n <= 100
0 <= k < n
Expected Time Complexity: O(k * m)
''',
        solution='''
class Solution {
    public int findCheapestPrice(int n, int[][] flights, int src, int dst, int k) {
        int[] cost = new int[n];
        Arrays.fill(cost, Integer.MAX_VALUE);
        cost[src] = 0;
        for (int round = 0; round <= k; round++) {
            int[] previous = cost.clone();
            for (int[] flight : flights) {
                int from = flight[0], to = flight[1], price = flight[2];
                if (previous[from] == Integer.MAX_VALUE) {
                    continue;
                }
                cost[to] = Math.min(cost[to], previous[from] + price);
            }
        }
        return cost[dst] == Integer.MAX_VALUE ? -1 : cost[dst];
    }
}
''',
    ),
    dict(
        lc=1514, slug="path-with-maximum-probability", level="Medium",
        unit=UNIT, topic="Dijkstra for maximum product",
        title="Path with Maximum Probability",
        question='''
You are given an undirected weighted graph of n nodes, given as an edge list
with succProb[i] being the probability of success of traversing edge i. Given
two nodes start and end, return the maximum probability of success of
travelling from start to end. If there is no path, return 0.
Dijkstra works here with the comparison flipped: probabilities multiply along a
path and are at most one, so a longer path never improves the product. Use a
max-heap on probability and relax whenever the product beats the best recorded
for a node.
Input Format:
First line contains n, the number of edges m, start and end.
Next m lines each contain a, b and the success probability of that edge.
Output Format:
Print the maximum probability, or 0.
Sample Input
3 3 0 2
0 1 0.5
1 2 0.5
0 2 0.2
Sample Output
0.25000
Constraints:
2 <= n <= 10^4
0 <= m <= 2 * 10^4
Expected Time Complexity: O(m log n)
''',
        solution='''
class Solution {
    public double maxProbability(int n, int[][] edges, double[] succProb,
                                 int start, int end) {
        List<List<double[]>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            graph.add(new ArrayList<>());
        }
        for (int i = 0; i < edges.length; i++) {
            graph.get(edges[i][0]).add(new double[] { edges[i][1], succProb[i] });
            graph.get(edges[i][1]).add(new double[] { edges[i][0], succProb[i] });
        }
        double[] best = new double[n];
        best[start] = 1.0;
        PriorityQueue<double[]> heap = new PriorityQueue<>(
                (a, b) -> Double.compare(b[1], a[1]));
        heap.offer(new double[] { start, 1.0 });
        while (!heap.isEmpty()) {
            double[] top = heap.poll();
            int node = (int) top[0];
            double probability = top[1];
            if (node == end) {
                return probability;
            }
            if (probability < best[node]) {
                continue;
            }
            for (double[] edge : graph.get(node)) {
                int next = (int) edge[0];
                double candidate = probability * edge[1];
                if (candidate > best[next]) {
                    best[next] = candidate;
                    heap.offer(new double[] { next, candidate });
                }
            }
        }
        return 0.0;
    }
}
''',
    ),
]
