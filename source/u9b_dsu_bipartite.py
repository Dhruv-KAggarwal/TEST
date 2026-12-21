UNIT = "Unit 9 - Graphs"

ITEMS = [
    dict(
        lc=684, slug="redundant-connection", level="Medium", unit=UNIT,
        topic="Disjoint Set Union", title="Redundant Connection",
        question='''
You are given a graph that started as a tree with n nodes labelled 1 to n, with
one extra edge added. The added edge joins two already connected nodes. Return
the edge that can be removed so that the result is a tree with n nodes. If
there are several answers, return the one that occurs last in the input.
Process the edges in order with a Disjoint Set Union. Each edge whose two
endpoints are already in the same set is the one closing a cycle, so the last
such edge is the answer.
Input Format:
First line contains an integer n, the number of edges.
Next n lines each contain u and v.
Output Format:
Print the redundant edge as two space separated integers.
Sample Input
3
1 2
1 3
2 3
Sample Output
2 3
Constraints:
3 <= n <= 1000
Expected Time Complexity: near O(n) with path compression
''',
        solution='''
class Solution {
    private int[] parent;

    public int[] findRedundantConnection(int[][] edges) {
        parent = new int[edges.length + 1];
        for (int i = 0; i < parent.length; i++) {
            parent[i] = i;
        }
        for (int[] edge : edges) {
            if (!union(edge[0], edge[1])) {
                return edge;
            }
        }
        return new int[] {};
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
    dict(
        lc=261, slug="graph-valid-tree", level="Medium", unit=UNIT,
        topic="Disjoint Set Union", title="Graph Valid Tree",
        question='''
You have a graph of n nodes labelled from 0 to n - 1 and a list of undirected
edges. Return true if these edges make up a valid tree.
A graph is a tree exactly when it has n - 1 edges and no cycle, which together
force it to be connected. Check the edge count first, then union the endpoints
of every edge and reject the moment an edge joins two nodes already in the same
component.
Input Format:
First line contains n and the number of edges m.
Next m lines each contain u and v.
Output Format:
Print true or false.
Sample Input
5 4
0 1
0 2
0 3
1 4
Sample Output
true
Constraints:
1 <= n <= 2000
Expected Time Complexity: near O(n + m)
''',
        solution='''
class Solution {
    private int[] parent;

    public boolean validTree(int n, int[][] edges) {
        if (edges.length != n - 1) {
            return false;
        }
        parent = new int[n];
        for (int i = 0; i < n; i++) {
            parent[i] = i;
        }
        for (int[] edge : edges) {
            if (!union(edge[0], edge[1])) {
                return false;
            }
        }
        return true;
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
    dict(
        lc=785, slug="is-graph-bipartite", level="Medium", unit=UNIT,
        topic="Bipartite checking", title="Is Graph Bipartite?",
        question='''
There is an undirected graph with n nodes given as an adjacency list. Return
true if the graph is bipartite, meaning its nodes can be split into two sets
such that every edge connects a node from one set to a node from the other.
Two-colour the graph. Breadth first search from every uncoloured node, giving
each neighbour the opposite colour. If a neighbour already carries the same
colour as the current node, an odd cycle exists and the graph is not bipartite.
Input Format:
First line contains an integer n.
Next n lines each contain the neighbours of node i, separated by spaces.
Output Format:
Print true or false.
Sample Input
4
1 3
0 2
1 3
0 2
Sample Output
true
Constraints:
1 <= n <= 100
The graph may be disconnected.
Expected Time Complexity: O(n + e)
''',
        solution='''
class Solution {
    public boolean isBipartite(int[][] graph) {
        int n = graph.length;
        int[] colour = new int[n];
        Arrays.fill(colour, -1);
        for (int start = 0; start < n; start++) {
            if (colour[start] != -1) {
                continue;
            }
            colour[start] = 0;
            Queue<Integer> queue = new LinkedList<>();
            queue.offer(start);
            while (!queue.isEmpty()) {
                int node = queue.poll();
                for (int neighbour : graph[node]) {
                    if (colour[neighbour] == -1) {
                        colour[neighbour] = 1 - colour[node];
                        queue.offer(neighbour);
                    } else if (colour[neighbour] == colour[node]) {
                        return false;
                    }
                }
            }
        }
        return true;
    }
}
''',
    ),
    dict(
        lc=886, slug="possible-bipartition", level="Medium", unit=UNIT,
        topic="Bipartite checking", title="Possible Bipartition",
        question='''
We want to split a group of n people into two groups. Some pairs dislike each
other and must not end up in the same group. Given dislikes where
dislikes[i] = [a, b], return true if such a split is possible.
Build a graph with an edge for every dislike, then ask whether that graph is
bipartite, which is the same two-colouring argument as before.
Input Format:
First line contains n and the number of dislike pairs m.
Next m lines each contain a and b.
Output Format:
Print true or false.
Sample Input
4 3
1 2
1 3
2 4
Sample Output
true
Constraints:
1 <= n <= 2000
Expected Time Complexity: O(n + m)
''',
        solution='''
class Solution {
    public boolean possibleBipartition(int n, int[][] dislikes) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i <= n; i++) {
            graph.add(new ArrayList<>());
        }
        for (int[] pair : dislikes) {
            graph.get(pair[0]).add(pair[1]);
            graph.get(pair[1]).add(pair[0]);
        }
        int[] colour = new int[n + 1];
        Arrays.fill(colour, -1);
        for (int start = 1; start <= n; start++) {
            if (colour[start] != -1) {
                continue;
            }
            colour[start] = 0;
            Queue<Integer> queue = new LinkedList<>();
            queue.offer(start);
            while (!queue.isEmpty()) {
                int person = queue.poll();
                for (int other : graph.get(person)) {
                    if (colour[other] == -1) {
                        colour[other] = 1 - colour[person];
                        queue.offer(other);
                    } else if (colour[other] == colour[person]) {
                        return false;
                    }
                }
            }
        }
        return true;
    }
}
''',
    ),
    dict(
        lc=721, slug="accounts-merge", level="Medium", unit=UNIT,
        topic="Disjoint Set Union", title="Accounts Merge",
        question='''
You are given a list of accounts, where accounts[i] is a name followed by the
email addresses of that account. Two accounts belong to the same person if they
share at least one email, even if the names look the same for different people.
Merge the accounts and return them with the name first and the emails sorted.
Union every email of an account with the first email of that account. Then
group the emails by their DSU root, attach the name recorded for the root, and
sort each group.
Input Format:
First line contains an integer n, the number of accounts.
Next n lines each contain a name followed by its emails, separated by spaces.
Output Format:
Print each merged account on its own line: the name then its sorted emails.
Sample Input
3
John johnsmith@mail.com john_newyork@mail.com
John johnsmith@mail.com john00@mail.com
Mary mary@mail.com
Sample Output
John john00@mail.com john_newyork@mail.com johnsmith@mail.com
Mary mary@mail.com
Constraints:
1 <= n <= 1000
Expected Time Complexity: O(total emails * log(total emails))
''',
        solution='''
class Solution {
    private Map<String, String> parent = new HashMap<>();

    public List<List<String>> accountsMerge(List<List<String>> accounts) {
        Map<String, String> ownerOf = new HashMap<>();
        for (List<String> account : accounts) {
            String name = account.get(0);
            String first = account.get(1);
            for (int i = 1; i < account.size(); i++) {
                String email = account.get(i);
                parent.putIfAbsent(email, email);
                ownerOf.put(email, name);
                union(first, email);
            }
        }
        Map<String, List<String>> groups = new HashMap<>();
        for (String email : parent.keySet()) {
            groups.computeIfAbsent(find(email), k -> new ArrayList<>()).add(email);
        }
        List<List<String>> result = new ArrayList<>();
        for (Map.Entry<String, List<String>> e : groups.entrySet()) {
            List<String> merged = e.getValue();
            Collections.sort(merged);
            merged.add(0, ownerOf.get(e.getKey()));
            result.add(merged);
        }
        return result;
    }

    private String find(String x) {
        while (!parent.get(x).equals(x)) {
            parent.put(x, parent.get(parent.get(x)));
            x = parent.get(x);
        }
        return x;
    }

    private void union(String a, String b) {
        parent.putIfAbsent(a, a);
        parent.putIfAbsent(b, b);
        String rootA = find(a), rootB = find(b);
        if (!rootA.equals(rootB)) {
            parent.put(rootA, rootB);
        }
    }
}
''',
    ),
]
