UNIT = "Unit 9 - Graphs"

ITEMS = [
    dict(
        lc=200, slug="number-of-islands", level="Medium", unit=UNIT,
        topic="DFS on a grid", title="Number of Islands (LeetCode 200)",
        question='''
Given an m x n binary grid where 1 is land and 0 is water, return the number of
islands. An island is surrounded by water and is formed by connecting adjacent
lands horizontally or vertically. You may assume all four edges of the grid are
surrounded by water.
Scan every cell. When you meet a 1 that has not been visited, increment the
count and flood the whole connected component with a depth first search,
sinking each visited cell so it is never counted again.
Input Format:
First line contains m and n.
Next m lines each contain n characters, 0 or 1, separated by spaces.
Output Format:
Print the number of islands.
Sample Input
4 5
1 1 0 0 0
1 1 0 0 0
0 0 1 0 0
0 0 0 1 1
Sample Output
3
Constraints:
1 <= m, n <= 300
Expected Time Complexity: O(m * n)
''',
        solution='''
class Solution {
    public int numIslands(char[][] grid) {
        int count = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == '1') {
                    count++;
                    sink(grid, r, c);
                }
            }
        }
        return count;
    }

    private void sink(char[][] grid, int r, int c) {
        if (r < 0 || r >= grid.length || c < 0 || c >= grid[0].length
                || grid[r][c] != '1') {
            return;
        }
        grid[r][c] = '0';
        sink(grid, r + 1, c);
        sink(grid, r - 1, c);
        sink(grid, r, c + 1);
        sink(grid, r, c - 1);
    }
}
''',
    ),
    dict(
        lc=733, slug="flood-fill", level="Easy", unit=UNIT,
        topic="DFS on a grid", title="Flood Fill",
        question='''
You are given an image represented by an m x n grid of integers, and a starting
pixel (sr, sc) together with a new colour. Flood fill the image: change the
colour of the starting pixel and of every pixel connected to it four
directionally that shares its original colour, and so on outwards. Return the
modified image.
Guard against the case where the new colour already equals the original one,
otherwise the recursion never terminates.
Input Format:
First line contains m and n.
Next m lines each contain n space separated integers.
Last line contains sr, sc and the new colour.
Output Format:
Print the modified image, one row per line.
Sample Input
3 3
1 1 1
1 1 0
1 0 1
1 1 2
Sample Output
2 2 2
2 2 0
2 0 1
Constraints:
1 <= m, n <= 50
Expected Time Complexity: O(m * n)
''',
        solution='''
class Solution {
    public int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int original = image[sr][sc];
        if (original != color) {
            fill(image, sr, sc, original, color);
        }
        return image;
    }

    private void fill(int[][] image, int r, int c, int original, int color) {
        if (r < 0 || r >= image.length || c < 0 || c >= image[0].length
                || image[r][c] != original) {
            return;
        }
        image[r][c] = color;
        fill(image, r + 1, c, original, color);
        fill(image, r - 1, c, original, color);
        fill(image, r, c + 1, original, color);
        fill(image, r, c - 1, original, color);
    }
}
''',
    ),
    dict(
        lc=133, slug="clone-graph", level="Medium", unit=UNIT,
        topic="Graph traversal with a map", title="Clone Graph",
        question='''
Given a reference to a node in a connected undirected graph, return a deep copy
of the whole graph. Each node holds an integer value and a list of its
neighbours.
Keep a map from original node to its copy. Create the copy on first sight,
register it in the map before recursing, then copy the neighbour list. That
registration is what stops cycles from causing infinite recursion.
Input Format:
First line contains an integer n, the number of nodes.
Next n lines each contain the neighbours of node i + 1, separated by spaces.
Output Format:
Print the adjacency list of the cloned graph, one node per line.
Sample Input
4
2 4
1 3
2 4
1 3
Sample Output
2 4
1 3
2 4
1 3
Constraints:
0 <= n <= 100
The graph is connected and has no self loops or repeated edges.
Expected Time Complexity: O(n + e)
''',
        solution='''
class Solution {
    private Map<Node, Node> copies = new HashMap<>();

    public Node cloneGraph(Node node) {
        if (node == null) {
            return null;
        }
        if (copies.containsKey(node)) {
            return copies.get(node);
        }
        Node copy = new Node(node.val);
        copies.put(node, copy);
        for (Node neighbour : node.neighbors) {
            copy.neighbors.add(cloneGraph(neighbour));
        }
        return copy;
    }
}
''',
    ),
    dict(
        lc=547, slug="number-of-provinces", level="Medium", unit=UNIT,
        topic="Connected components",
        title="Number of Provinces",
        question='''
There are n cities. Some are connected directly, and a province is a group of
cities that are directly or indirectly connected with no other cities outside
the group. You are given an n x n matrix isConnected where isConnected[i][j]
is 1 if the i-th and j-th cities are directly connected. Return the number of
provinces.
This is counting connected components on an adjacency matrix. Start a depth
first search from every unvisited city, marking everything it reaches, and
count how many searches you had to start.
Input Format:
First line contains an integer n.
Next n lines each contain n space separated values, 0 or 1.
Output Format:
Print the number of provinces.
Sample Input
3
1 1 0
1 1 0
0 0 1
Sample Output
2
Constraints:
1 <= n <= 200
Expected Time Complexity: O(n^2)
''',
        solution='''
class Solution {
    public int findCircleNum(int[][] isConnected) {
        int n = isConnected.length;
        boolean[] visited = new boolean[n];
        int provinces = 0;
        for (int city = 0; city < n; city++) {
            if (!visited[city]) {
                provinces++;
                visit(isConnected, city, visited);
            }
        }
        return provinces;
    }

    private void visit(int[][] isConnected, int city, boolean[] visited) {
        visited[city] = true;
        for (int other = 0; other < isConnected.length; other++) {
            if (isConnected[city][other] == 1 && !visited[other]) {
                visit(isConnected, other, visited);
            }
        }
    }
}
''',
    ),
    dict(
        lc=994, slug="rotting-oranges", level="Medium", unit=UNIT,
        topic="Multi-source BFS", title="Rotting Oranges",
        question='''
You are given an m x n grid where each cell is 0 for empty, 1 for a fresh
orange and 2 for a rotten one. Every minute, any fresh orange that is four
directionally adjacent to a rotten orange becomes rotten. Return the minimum
number of minutes until no cell has a fresh orange, or -1 if that is
impossible.
This is a multi-source breadth first search: seed the queue with every rotten
orange at once, then expand level by level, where each level is one minute.
Count the fresh oranges up front so you can tell at the end whether any were
unreachable.
Input Format:
First line contains m and n.
Next m lines each contain n space separated integers.
Output Format:
Print the number of minutes, or -1.
Sample Input
3 3
2 1 1
1 1 0
0 1 1
Sample Output
4
Constraints:
1 <= m, n <= 10
Expected Time Complexity: O(m * n)
''',
        solution='''
class Solution {
    public int orangesRotting(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        Queue<int[]> queue = new LinkedList<>();
        int fresh = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] == 2) {
                    queue.offer(new int[] { r, c });
                } else if (grid[r][c] == 1) {
                    fresh++;
                }
            }
        }
        if (fresh == 0) {
            return 0;
        }
        int[][] directions = { { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 } };
        int minutes = 0;
        while (!queue.isEmpty() && fresh > 0) {
            int size = queue.size();
            minutes++;
            for (int i = 0; i < size; i++) {
                int[] cell = queue.poll();
                for (int[] d : directions) {
                    int nr = cell[0] + d[0], nc = cell[1] + d[1];
                    if (nr < 0 || nr >= rows || nc < 0 || nc >= cols
                            || grid[nr][nc] != 1) {
                        continue;
                    }
                    grid[nr][nc] = 2;
                    fresh--;
                    queue.offer(new int[] { nr, nc });
                }
            }
        }
        return fresh == 0 ? minutes : -1;
    }
}
''',
    ),
    dict(
        lc=127, slug="word-ladder", level="Hard", unit=UNIT,
        topic="BFS shortest path", title="Word Ladder",
        question='''
Given two words beginWord and endWord, and a dictionary wordList, return the
number of words in the shortest transformation sequence from beginWord to
endWord, or 0 if no such sequence exists. Every adjacent pair of words in the
sequence must differ by a single letter, and every intermediate word must be in
wordList.
Model each word as a vertex, with an edge between words differing in one
letter. Breadth first search then finds the shortest chain. Rather than
comparing every pair, generate the 25 one-letter variants of each word and look
them up in a hash set of the dictionary.
Input Format:
First line contains beginWord and endWord.
Second line contains an integer n, the size of the word list.
Third line contains the n words separated by spaces.
Output Format:
Print the length of the shortest transformation sequence, or 0.
Sample Input
hit cog
6
hot dot dog lot log cog
Sample Output
5
Constraints:
1 <= word length <= 10
1 <= n <= 5000
Expected Time Complexity: O(n * L * 26)
''',
        solution='''
class Solution {
    public int ladderLength(String beginWord, String endWord, List<String> wordList) {
        Set<String> dictionary = new HashSet<>(wordList);
        if (!dictionary.contains(endWord)) {
            return 0;
        }
        Queue<String> queue = new LinkedList<>();
        queue.offer(beginWord);
        dictionary.remove(beginWord);
        int steps = 1;
        while (!queue.isEmpty()) {
            int size = queue.size();
            for (int i = 0; i < size; i++) {
                String word = queue.poll();
                if (word.equals(endWord)) {
                    return steps;
                }
                char[] letters = word.toCharArray();
                for (int pos = 0; pos < letters.length; pos++) {
                    char original = letters[pos];
                    for (char c = 'a'; c <= 'z'; c++) {
                        letters[pos] = c;
                        String candidate = new String(letters);
                        if (dictionary.remove(candidate)) {
                            queue.offer(candidate);
                        }
                    }
                    letters[pos] = original;
                }
            }
            steps++;
        }
        return 0;
    }
}
''',
    ),
    dict(
        lc=1091, slug="shortest-path-in-binary-matrix", level="Medium",
        unit=UNIT, topic="BFS on a grid",
        title="Shortest Path in Binary Matrix",
        question='''
Given an n x n binary matrix grid, return the length of the shortest clear path
from the top left cell to the bottom right cell, or -1 if there is none. A
clear path visits only cells with value 0 and moves in any of the eight
directions, and its length is the number of visited cells.
Breadth first search finds the shortest path on an unweighted graph. Mark each
cell as visited the moment it is queued, not when it is dequeued, so no cell
enters the queue twice.
Input Format:
First line contains an integer n.
Next n lines each contain n space separated values, 0 or 1.
Output Format:
Print the length of the shortest clear path, or -1.
Sample Input
3
0 0 0
1 1 0
1 1 0
Sample Output
4
Constraints:
1 <= n <= 100
Expected Time Complexity: O(n^2)
''',
        solution='''
class Solution {
    public int shortestPathBinaryMatrix(int[][] grid) {
        int n = grid.length;
        if (grid[0][0] != 0 || grid[n - 1][n - 1] != 0) {
            return -1;
        }
        Queue<int[]> queue = new LinkedList<>();
        queue.offer(new int[] { 0, 0 });
        grid[0][0] = 1;
        int length = 1;
        while (!queue.isEmpty()) {
            int size = queue.size();
            for (int i = 0; i < size; i++) {
                int[] cell = queue.poll();
                if (cell[0] == n - 1 && cell[1] == n - 1) {
                    return length;
                }
                for (int dr = -1; dr <= 1; dr++) {
                    for (int dc = -1; dc <= 1; dc++) {
                        int nr = cell[0] + dr, nc = cell[1] + dc;
                        if (nr < 0 || nr >= n || nc < 0 || nc >= n
                                || grid[nr][nc] != 0) {
                            continue;
                        }
                        grid[nr][nc] = 1;
                        queue.offer(new int[] { nr, nc });
                    }
                }
            }
            length++;
        }
        return -1;
    }
}
''',
    ),
]
