UNIT = "Unit 9 - Graphs"
TOPIC = "Minimum spanning tree"

ITEMS = [
    dict(
        lc=1584, slug="min-cost-to-connect-all-points", level="Medium",
        unit=UNIT, topic=TOPIC + " (Prim)",
        title="Min Cost to Connect All Points",
        question='''
You are given an array points representing integer coordinates on a plane. The
cost of connecting two points is their Manhattan distance. Return the minimum
cost to make all points connected, where all points are connected if there is
exactly one simple path between any two of them.
This is a minimum spanning tree on a complete graph, so Prim's algorithm suits
it better than Kruskal's: there are n^2 implicit edges and no edge list to
sort. Grow the tree from any point, each time absorbing the unvisited point
closest to the tree.
Input Format:
First line contains an integer n.
Next n lines each contain x and y.
Output Format:
Print the minimum total cost.
Sample Input
5
0 0
2 2
3 10
5 2
7 0
Sample Output
20
Constraints:
1 <= n <= 1000
Expected Time Complexity: O(n^2)
''',
        solution='''
class Solution {
    public int minCostConnectPoints(int[][] points) {
        int n = points.length;
        boolean[] inTree = new boolean[n];
        int[] cheapest = new int[n];
        Arrays.fill(cheapest, Integer.MAX_VALUE);
        cheapest[0] = 0;
        int total = 0;
        for (int step = 0; step < n; step++) {
            int next = -1;
            for (int i = 0; i < n; i++) {
                if (!inTree[i] && (next == -1 || cheapest[i] < cheapest[next])) {
                    next = i;
                }
            }
            inTree[next] = true;
            total += cheapest[next];
            for (int i = 0; i < n; i++) {
                if (inTree[i]) {
                    continue;
                }
                int distance = Math.abs(points[next][0] - points[i][0])
                             + Math.abs(points[next][1] - points[i][1]);
                if (distance < cheapest[i]) {
                    cheapest[i] = distance;
                }
            }
        }
        return total;
    }
}
''',
    ),
    dict(
        lc=1135, slug="connecting-cities-with-minimum-cost", level="Medium",
        unit=UNIT, topic=TOPIC + " (Kruskal)",
        title="Connecting Cities With Minimum Cost",
        question='''
There are n cities labelled 1 to n and an array connections where
connections[i] = [a, b, cost] is the cost of connecting city a and city b.
Return the minimum cost to connect all the cities, or -1 if it is impossible.
Here the edges are given explicitly, which suits Kruskal's algorithm: sort the
edges by cost and take each one whose endpoints are not yet in the same
component, using a Disjoint Set Union. A spanning tree needs exactly n - 1
accepted edges; fewer means the graph is disconnected.
Input Format:
First line contains n and the number of connections m.
Next m lines each contain a, b and cost.
Output Format:
Print the minimum total cost, or -1.
Sample Input
3 3
1 2 5
1 3 6
2 3 1
Sample Output
6
Constraints:
1 <= n <= 10^4
Expected Time Complexity: O(m log m)
''',
        solution='''
class Solution {
    private int[] parent;

    public int minimumCost(int n, int[][] connections) {
        parent = new int[n + 1];
        for (int i = 0; i <= n; i++) {
            parent[i] = i;
        }
        Arrays.sort(connections, (a, b) -> Integer.compare(a[2], b[2]));
        int total = 0, accepted = 0;
        for (int[] edge : connections) {
            if (union(edge[0], edge[1])) {
                total += edge[2];
                accepted++;
            }
        }
        return accepted == n - 1 ? total : -1;
    }

    private int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    private boolean union(int a, int b) {
        int rootA = find(a), rootB = find(b);
        if (rootA == rootB) {
            return false;
        }
        parent[rootA] = rootB;
        return true;
    }
}
''',
    ),
]
