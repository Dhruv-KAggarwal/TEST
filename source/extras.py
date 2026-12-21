"""The "implement yourself" items from the roadmap that are not on LeetCode.

Anything the roadmap lists that the lab manual already covers is left out:
prime factorisation, recursive GCD, the KMP LPS array, the Z-array, fractional
knapsack, job sequencing, activity selection, minimum notes, matrix chain
multiplication, 0-1 knapsack, min/max heap, heapify, heap sort and the
max-heap property check are all in data.json already.
"""
UNIT = "Custom implementations"

ITEMS = [
    dict(
        level="Core", unit=UNIT, topic="Number theory",
        title="Sieve of Eratosthenes",
        question='''
Given an integer n, print every prime number from 2 to n using the Sieve of
Eratosthenes. Start with every number marked as prime. Walk upwards from 2, and
for each number still marked prime, mark all of its multiples as composite,
beginning at its square because every smaller multiple already carries a
smaller prime factor.
Input Format:
A single line containing the integer n.
Output Format:
Print all primes up to n, separated by spaces.
Sample Input
30
Sample Output
2 3 5 7 11 13 17 19 23 29
Constraints:
2 <= n <= 10^7
Expected Time Complexity: O(n log log n)
Expected Space Complexity: O(n)
''',
        solution='''
class Sieve {
    public static boolean[] sieve(int n) {
        boolean[] isPrime = new boolean[n + 1];
        Arrays.fill(isPrime, true);
        isPrime[0] = false;
        if (n >= 1) {
            isPrime[1] = false;
        }
        for (long i = 2; i * i <= n; i++) {
            if (!isPrime[(int) i]) {
                continue;
            }
            for (long j = i * i; j <= n; j += i) {
                isPrime[(int) j] = false;
            }
        }
        return isPrime;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        boolean[] isPrime = sieve(n);
        for (int i = 2; i <= n; i++) {
            if (isPrime[i]) {
                System.out.print(i + " ");
            }
        }
    }
}
''',
    ),
    dict(
        level="Core", unit=UNIT, topic="Complexity analysis",
        title="Recursive vs Iterative Fibonacci",
        question='''
Compute the n-th Fibonacci number three ways and compare their cost: plain
recursion, recursion with memoisation, and a bottom-up loop.
Plain recursion recomputes the same subproblems over and over, giving roughly
O(2^n) calls, which is why it becomes unusable past n of about 40. Memoisation
stores each result once, bringing it down to O(n) time and O(n) space. The
iterative version keeps only the previous two values, so it is O(n) time and
O(1) space. This contrast is the standard example for recursive versus
iterative complexity analysis.
Input Format:
A single line containing the integer n.
Output Format:
Print the n-th Fibonacci number.
Sample Input
10
Sample Output
55
Constraints:
0 <= n <= 90
Expected Time Complexity: O(2^n) naive, O(n) memoised and iterative
''',
        solution='''
class Fibonacci {
    // O(2^n) - exponential, recomputes the same subproblems
    public static long naive(int n) {
        if (n <= 1) {
            return n;
        }
        return naive(n - 1) + naive(n - 2);
    }

    // O(n) time, O(n) space - each subproblem solved once
    public static long memoised(int n, long[] memo) {
        if (n <= 1) {
            return n;
        }
        if (memo[n] != 0) {
            return memo[n];
        }
        memo[n] = memoised(n - 1, memo) + memoised(n - 2, memo);
        return memo[n];
    }

    // O(n) time, O(1) space
    public static long iterative(int n) {
        if (n <= 1) {
            return n;
        }
        long twoBack = 0, oneBack = 1;
        for (int i = 2; i <= n; i++) {
            long current = twoBack + oneBack;
            twoBack = oneBack;
            oneBack = current;
        }
        return oneBack;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        System.out.println(iterative(n));
    }
}
''',
    ),
    dict(
        level="Core", unit=UNIT, topic="Number theory",
        title="Extended Euclidean Algorithm",
        question='''
Implement the Euclidean algorithm for the greatest common divisor, both
iteratively and in its extended form. The extended version also returns the
coefficients x and y such that a * x + b * y = gcd(a, b), which is what makes
modular inverses possible.
The algorithm rests on the fact that gcd(a, b) = gcd(b, a mod b), and each step
shrinks the numbers quickly, so it finishes in O(log(min(a, b))) steps.
Input Format:
A single line containing two integers a and b.
Output Format:
Print gcd(a, b), then x and y, separated by spaces.
Sample Input
30 20
Sample Output
10 1 -1
Constraints:
1 <= a, b <= 10^9
Expected Time Complexity: O(log(min(a, b)))
''',
        solution='''
class ExtendedEuclid {
    public static int gcd(int a, int b) {
        while (b != 0) {
            int temp = b;
            b = a % b;
            a = temp;
        }
        return a;
    }

    // returns { gcd, x, y } with a * x + b * y = gcd
    public static int[] extended(int a, int b) {
        if (b == 0) {
            return new int[] { a, 1, 0 };
        }
        int[] inner = extended(b, a % b);
        int gcd = inner[0];
        int x = inner[2];
        int y = inner[1] - (a / b) * inner[2];
        return new int[] { gcd, x, y };
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt(), b = sc.nextInt();
        int[] result = extended(a, b);
        System.out.println(result[0] + " " + result[1] + " " + result[2]);
    }
}
''',
    ),
    dict(
        level="Core", unit=UNIT, topic="String hashing",
        title="Rabin-Karp Rolling Hash",
        question='''
Implement Rabin-Karp pattern matching. Compute a hash of the pattern and of the
first window of the text, then slide the window one position at a time,
removing the leaving character and adding the entering one in O(1). Compare the
full strings only when the hashes agree, because different strings can collide.
Use a large prime modulus to keep collisions rare and avoid overflow.
Input Format:
First line contains the text.
Second line contains the pattern.
Output Format:
Print every starting index where the pattern occurs, separated by spaces.
Sample Input
abracadabra
abra
Sample Output
0 7
Constraints:
1 <= text.length <= 10^5
Expected Time Complexity: O(n + m) on average
''',
        solution='''
class RabinKarp {
    private static final long BASE = 256;
    private static final long MOD = 1000000007L;

    public static List<Integer> search(String text, String pattern) {
        List<Integer> matches = new ArrayList<>();
        int n = text.length(), m = pattern.length();
        if (m > n) {
            return matches;
        }
        long patternHash = 0, windowHash = 0, power = 1;
        for (int i = 0; i < m; i++) {
            patternHash = (patternHash * BASE + pattern.charAt(i)) % MOD;
            windowHash = (windowHash * BASE + text.charAt(i)) % MOD;
            if (i > 0) {
                power = (power * BASE) % MOD;
            }
        }
        for (int start = 0; start + m <= n; start++) {
            if (windowHash == patternHash
                    && text.startsWith(pattern, start)) {
                matches.add(start);
            }
            if (start + m < n) {
                windowHash = (windowHash - text.charAt(start) * power % MOD + MOD) % MOD;
                windowHash = (windowHash * BASE + text.charAt(start + m)) % MOD;
            }
        }
        return matches;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String text = sc.nextLine();
        String pattern = sc.nextLine();
        for (int index : search(text, pattern)) {
            System.out.print(index + " ");
        }
    }
}
''',
    ),
    dict(
        level="Core", unit=UNIT, topic="Disjoint Set Union",
        title="Disjoint Set Union (Union-Find)",
        question='''
Implement the Disjoint Set Union structure with both optimisations: path
compression, which flattens the tree every time you search, and union by rank
or size, which always hangs the smaller tree under the larger one. Support
find(x), union(a, b) and connected(a, b).
With both optimisations each operation costs almost constant time, more
precisely the inverse Ackermann function, which is below 5 for any input you
will ever meet. DSU underpins Kruskal's algorithm, cycle detection in
undirected graphs and connected-component counting.
Input Format:
First line contains n and the number of operations q.
Each of the next q lines contains union a b or connected a b.
Output Format:
Print true or false for each connected query, on a new line.
Sample Input
5 4
union 0 1
union 1 2
connected 0 2
connected 0 3
Sample Output
true
false
Constraints:
1 <= n <= 10^6
Expected Time Complexity: near O(1) per operation
''',
        solution='''
class DisjointSetUnion {
    private int[] parent;
    private int[] size;
    private int components;

    public DisjointSetUnion(int n) {
        parent = new int[n];
        size = new int[n];
        components = n;
        for (int i = 0; i < n; i++) {
            parent[i] = i;
            size[i] = 1;
        }
    }

    // path compression
    public int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    // union by size, returns false if already joined
    public boolean union(int a, int b) {
        int rootA = find(a), rootB = find(b);
        if (rootA == rootB) {
            return false;
        }
        if (size[rootA] < size[rootB]) {
            int temp = rootA;
            rootA = rootB;
            rootB = temp;
        }
        parent[rootB] = rootA;
        size[rootA] += size[rootB];
        components--;
        return true;
    }

    public boolean connected(int a, int b) {
        return find(a) == find(b);
    }

    public int countComponents() {
        return components;
    }
}
''',
    ),
    dict(
        level="Core", unit=UNIT, topic="Shortest path",
        title="Dijkstra's Algorithm",
        question='''
Implement Dijkstra's single source shortest path algorithm for a graph with
non-negative edge weights. Return the shortest distance from the source to
every vertex, using Integer.MAX_VALUE for unreachable vertices.
Keep a min-heap of (vertex, distance). Repeatedly settle the closest unsettled
vertex and relax its outgoing edges. A vertex is final the first time it is
popped, so a stale heap entry whose distance exceeds the recorded one is
simply skipped. Dijkstra fails with negative weights; use Bellman-Ford there.
Input Format:
First line contains n, the number of edges m, and the source.
Next m lines each contain u, v and w.
Output Format:
Print the distance to each vertex from 0 to n - 1, separated by spaces.
Sample Input
5 6 0
0 1 4
0 2 1
2 1 2
1 3 1
2 3 5
3 4 3
Sample Output
0 3 1 4 7
Constraints:
1 <= n <= 10^5
0 <= w <= 10^9
Expected Time Complexity: O((n + m) log n)
''',
        solution='''
class Dijkstra {
    public static int[] shortestPaths(int n, List<List<int[]>> graph, int source) {
        int[] distance = new int[n];
        Arrays.fill(distance, Integer.MAX_VALUE);
        distance[source] = 0;
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
        heap.offer(new int[] { source, 0 });
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            int node = top[0], cost = top[1];
            if (cost > distance[node]) {
                continue;
            }
            for (int[] edge : graph.get(node)) {
                int next = edge[0], weight = edge[1];
                if (cost + weight < distance[next]) {
                    distance[next] = cost + weight;
                    heap.offer(new int[] { next, distance[next] });
                }
            }
        }
        return distance;
    }
}
''',
    ),
    dict(
        level="Core", unit=UNIT, topic="Shortest path",
        title="Bellman-Ford Algorithm",
        question='''
Implement the Bellman-Ford single source shortest path algorithm. Unlike
Dijkstra it handles negative edge weights, and it can also report whether the
graph contains a negative cycle.
Relax every edge n - 1 times, which is enough because a shortest path visits at
most n - 1 edges. Then relax once more: any distance that still improves is
reachable from a negative cycle, so no finite shortest path exists.
Input Format:
First line contains n, the number of edges m, and the source.
Next m lines each contain u, v and w.
Output Format:
Print the distances separated by spaces, or the text "negative cycle".
Sample Input
4 4 0
0 1 5
1 2 -2
2 3 3
0 3 10
Sample Output
0 5 3 6
Constraints:
1 <= n <= 1000
Expected Time Complexity: O(n * m)
''',
        solution='''
class BellmanFord {
    // edges[i] = { u, v, w }; returns null when a negative cycle exists
    public static long[] shortestPaths(int n, int[][] edges, int source) {
        long[] distance = new long[n];
        Arrays.fill(distance, Long.MAX_VALUE);
        distance[source] = 0;
        for (int round = 1; round < n; round++) {
            boolean changed = false;
            for (int[] edge : edges) {
                if (distance[edge[0]] == Long.MAX_VALUE) {
                    continue;
                }
                if (distance[edge[0]] + edge[2] < distance[edge[1]]) {
                    distance[edge[1]] = distance[edge[0]] + edge[2];
                    changed = true;
                }
            }
            if (!changed) {
                break;
            }
        }
        for (int[] edge : edges) {
            if (distance[edge[0]] == Long.MAX_VALUE) {
                continue;
            }
            if (distance[edge[0]] + edge[2] < distance[edge[1]]) {
                return null;
            }
        }
        return distance;
    }
}
''',
    ),
    dict(
        level="Core", unit=UNIT, topic="Shortest path",
        title="Floyd-Warshall Algorithm",
        question='''
Implement the Floyd-Warshall all pairs shortest path algorithm. Given a weight
matrix where an absent edge is infinity, compute the shortest distance between
every pair of vertices.
The idea is to allow one more intermediate vertex at a time: after the k-th
round, dist[i][j] is the shortest path from i to j that uses only vertices 0 to
k in between. The k loop must therefore be the outermost one. A negative value
on the diagonal afterwards signals a negative cycle.
Input Format:
First line contains n.
Next n lines each contain n values, using -1 for no edge.
Output Format:
Print the n x n distance matrix, one row per line.
Sample Input
3
0 5 -1
-1 0 3
-1 -1 0
Sample Output
0 5 8
-1 0 3
-1 -1 0
Constraints:
1 <= n <= 400
Expected Time Complexity: O(n^3)
Expected Space Complexity: O(n^2)
''',
        solution='''
class FloydWarshall {
    private static final int INF = Integer.MAX_VALUE / 2;

    public static int[][] allPairs(int[][] weight) {
        int n = weight.length;
        int[][] dist = new int[n][n];
        for (int i = 0; i < n; i++) {
            dist[i] = weight[i].clone();
        }
        for (int k = 0; k < n; k++) {
            for (int i = 0; i < n; i++) {
                if (dist[i][k] >= INF) {
                    continue;
                }
                for (int j = 0; j < n; j++) {
                    if (dist[i][k] + dist[k][j] < dist[i][j]) {
                        dist[i][j] = dist[i][k] + dist[k][j];
                    }
                }
            }
        }
        return dist;
    }

    public static boolean hasNegativeCycle(int[][] dist) {
        for (int i = 0; i < dist.length; i++) {
            if (dist[i][i] < 0) {
                return true;
            }
        }
        return false;
    }
}
''',
    ),
    dict(
        level="Core", unit=UNIT, topic="Minimum spanning tree",
        title="Prim's Algorithm",
        question='''
Implement Prim's algorithm for the minimum spanning tree of a connected
weighted undirected graph. Return the total weight of the tree.
Grow a single tree from any starting vertex. At each step add the cheapest edge
that joins a vertex inside the tree to one outside it, which a min-heap of
candidate edges supplies directly. Prim's is the natural choice for a dense
graph, where Kruskal's would have to sort a great many edges.
Input Format:
First line contains n and the number of edges m.
Next m lines each contain u, v and w.
Output Format:
Print the total weight of the minimum spanning tree.
Sample Input
4 5
0 1 10
0 2 6
0 3 5
1 3 15
2 3 4
Sample Output
19
Constraints:
1 <= n <= 10^5
Expected Time Complexity: O(m log n)
''',
        solution='''
class Prim {
    public static long minimumSpanningTree(int n, List<List<int[]>> graph) {
        boolean[] inTree = new boolean[n];
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
        heap.offer(new int[] { 0, 0 });
        long total = 0;
        int taken = 0;
        while (!heap.isEmpty() && taken < n) {
            int[] top = heap.poll();
            int node = top[0], weight = top[1];
            if (inTree[node]) {
                continue;
            }
            inTree[node] = true;
            total += weight;
            taken++;
            for (int[] edge : graph.get(node)) {
                if (!inTree[edge[0]]) {
                    heap.offer(new int[] { edge[0], edge[1] });
                }
            }
        }
        return taken == n ? total : -1;
    }
}
''',
    ),
    dict(
        level="Core", unit=UNIT, topic="Minimum spanning tree",
        title="Kruskal's Algorithm",
        question='''
Implement Kruskal's algorithm for the minimum spanning tree. Sort every edge by
weight and accept each one whose endpoints lie in different components, using a
Disjoint Set Union to test that in near constant time. Stop once n - 1 edges
have been accepted; if the graph runs out of edges first it was disconnected.
Kruskal's suits a sparse graph with an explicit edge list, where Prim's suits a
dense one.
Input Format:
First line contains n and the number of edges m.
Next m lines each contain u, v and w.
Output Format:
Print the total weight of the minimum spanning tree, or -1 if disconnected.
Sample Input
4 5
0 1 10
0 2 6
0 3 5
1 3 15
2 3 4
Sample Output
19
Constraints:
1 <= n <= 10^5
Expected Time Complexity: O(m log m)
''',
        solution='''
class Kruskal {
    private int[] parent;

    // edges[i] = { u, v, w }
    public long minimumSpanningTree(int n, int[][] edges) {
        parent = new int[n];
        for (int i = 0; i < n; i++) {
            parent[i] = i;
        }
        Arrays.sort(edges, (a, b) -> Integer.compare(a[2], b[2]));
        long total = 0;
        int accepted = 0;
        for (int[] edge : edges) {
            if (union(edge[0], edge[1])) {
                total += edge[2];
                accepted++;
                if (accepted == n - 1) {
                    break;
                }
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
