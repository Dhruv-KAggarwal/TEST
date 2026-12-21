UNIT = "Unit 7 - Trees, BST and Trie"
NOTE = "TreeNode has int val, TreeNode left and TreeNode right."

ITEMS = [
    dict(
        lc=144, slug="binary-tree-preorder-traversal", level="Easy", unit=UNIT,
        topic="Tree traversal", title="Binary Tree Preorder Traversal",
        question='''
Given the root of a binary tree, return the preorder traversal of its nodes'
values, that is root, then left subtree, then right subtree.
Write it iteratively with an explicit stack. Push the root, and on each pop
record the value and push the right child before the left, so that the left
child is processed first.
Input Format:
A single line with the level order representation of the tree, where null marks
a missing child.
Output Format:
Print the preorder traversal, values separated by spaces.
Sample Input
1 null 2 3
Sample Output
1 2 3
Constraints:
The number of nodes is in the range 0 to 100.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public List<Integer> preorderTraversal(TreeNode root) {
        List<Integer> result = new ArrayList<>();
        if (root == null) {
            return result;
        }
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            result.add(node.val);
            if (node.right != null) {
                stack.push(node.right);
            }
            if (node.left != null) {
                stack.push(node.left);
            }
        }
        return result;
    }
}
''',
    ),
    dict(
        lc=94, slug="binary-tree-inorder-traversal", level="Easy", unit=UNIT,
        topic="Tree traversal", title="Binary Tree Inorder Traversal",
        question='''
Given the root of a binary tree, return the inorder traversal of its nodes'
values, that is left subtree, then root, then right subtree.
Iteratively: walk left as far as possible pushing every node, then pop, record
the value and move to the right child of the popped node.
Input Format:
A single line with the level order representation of the tree, where null marks
a missing child.
Output Format:
Print the inorder traversal, values separated by spaces.
Sample Input
1 null 2 3
Sample Output
1 3 2
Constraints:
The number of nodes is in the range 0 to 100.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public List<Integer> inorderTraversal(TreeNode root) {
        List<Integer> result = new ArrayList<>();
        Deque<TreeNode> stack = new ArrayDeque<>();
        TreeNode current = root;
        while (current != null || !stack.isEmpty()) {
            while (current != null) {
                stack.push(current);
                current = current.left;
            }
            current = stack.pop();
            result.add(current.val);
            current = current.right;
        }
        return result;
    }
}
''',
    ),
    dict(
        lc=145, slug="binary-tree-postorder-traversal", level="Easy", unit=UNIT,
        topic="Tree traversal", title="Binary Tree Postorder Traversal",
        question='''
Given the root of a binary tree, return the postorder traversal of its nodes'
values, that is left subtree, then right subtree, then root.
A neat iterative trick: run a preorder-like walk that visits root, right, left,
and add each value to the front of the result list. That reversed order is
exactly postorder.
Input Format:
A single line with the level order representation of the tree, where null marks
a missing child.
Output Format:
Print the postorder traversal, values separated by spaces.
Sample Input
1 null 2 3
Sample Output
3 2 1
Constraints:
The number of nodes is in the range 0 to 100.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public List<Integer> postorderTraversal(TreeNode root) {
        LinkedList<Integer> result = new LinkedList<>();
        if (root == null) {
            return result;
        }
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            result.addFirst(node.val);
            if (node.left != null) {
                stack.push(node.left);
            }
            if (node.right != null) {
                stack.push(node.right);
            }
        }
        return result;
    }
}
''',
    ),
    dict(
        lc=102, slug="binary-tree-level-order-traversal", level="Medium",
        unit=UNIT, topic="BFS on a tree",
        title="Binary Tree Level Order Traversal",
        question='''
Given the root of a binary tree, return the level order traversal of its nodes'
values, that is from left to right, level by level.
Breadth first search with a queue. Before draining the queue for a level,
record its current size; exactly that many nodes belong to the level, so each
level can be collected into its own list.
Input Format:
A single line with the level order representation of the tree, where null marks
a missing child.
Output Format:
Print each level on its own line, values separated by spaces.
Sample Input
3 9 20 null null 15 7
Sample Output
3
9 20
15 7
Constraints:
The number of nodes is in the range 0 to 2000.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public List<List<Integer>> levelOrder(TreeNode root) {
        List<List<Integer>> result = new ArrayList<>();
        if (root == null) {
            return result;
        }
        Queue<TreeNode> queue = new LinkedList<>();
        queue.offer(root);
        while (!queue.isEmpty()) {
            int size = queue.size();
            List<Integer> level = new ArrayList<>();
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                level.add(node.val);
                if (node.left != null) {
                    queue.offer(node.left);
                }
                if (node.right != null) {
                    queue.offer(node.right);
                }
            }
            result.add(level);
        }
        return result;
    }
}
''',
    ),
    dict(
        lc=104, slug="maximum-depth-of-binary-tree", level="Easy", unit=UNIT,
        topic="Tree recursion", title="Maximum Depth of Binary Tree",
        question='''
Given the root of a binary tree, return its maximum depth, the number of nodes
along the longest path from the root node down to the farthest leaf node.
The depth of a tree is one more than the deeper of its two subtrees, and an
empty tree has depth 0.
Input Format:
A single line with the level order representation of the tree, where null marks
a missing child.
Output Format:
Print the maximum depth.
Sample Input
3 9 20 null null 15 7
Sample Output
3
Constraints:
The number of nodes is in the range 0 to 10^4.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int maxDepth(TreeNode root) {
        if (root == null) {
            return 0;
        }
        return 1 + Math.max(maxDepth(root.left), maxDepth(root.right));
    }
}
''',
    ),
    dict(
        lc=543, slug="diameter-of-binary-tree", level="Easy", unit=UNIT,
        topic="Tree DP", title="Diameter of Binary Tree",
        question='''
Given the root of a binary tree, return the length of the diameter of the tree.
The diameter is the length of the longest path between any two nodes, measured
in edges, and that path may or may not pass through the root.
A single recursion returns the height of each subtree while, on the way back
up, recording the best left height plus right height seen at any node. That sum
is the longest path bending at that node.
Input Format:
A single line with the level order representation of the tree, where null marks
a missing child.
Output Format:
Print the diameter in edges.
Sample Input
1 2 3 4 5
Sample Output
3
Constraints:
The number of nodes is in the range 1 to 10^4.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    private int best = 0;

    public int diameterOfBinaryTree(TreeNode root) {
        height(root);
        return best;
    }

    private int height(TreeNode node) {
        if (node == null) {
            return 0;
        }
        int left = height(node.left);
        int right = height(node.right);
        best = Math.max(best, left + right);
        return 1 + Math.max(left, right);
    }
}
''',
    ),
    dict(
        lc=110, slug="balanced-binary-tree", level="Easy", unit=UNIT,
        topic="Tree recursion", title="Balanced Binary Tree",
        question='''
Given a binary tree, determine if it is height balanced, meaning that for every
node the heights of its two subtrees differ by at most one.
Compute heights bottom up and return a sentinel of -1 as soon as any subtree is
unbalanced. That sentinel propagates straight to the top, so the whole check
costs one traversal instead of recomputing heights at every node.
Input Format:
A single line with the level order representation of the tree, where null marks
a missing child.
Output Format:
Print true or false.
Sample Input
3 9 20 null null 15 7
Sample Output
true
Constraints:
The number of nodes is in the range 0 to 5000.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public boolean isBalanced(TreeNode root) {
        return height(root) != -1;
    }

    private int height(TreeNode node) {
        if (node == null) {
            return 0;
        }
        int left = height(node.left);
        if (left == -1) {
            return -1;
        }
        int right = height(node.right);
        if (right == -1) {
            return -1;
        }
        if (Math.abs(left - right) > 1) {
            return -1;
        }
        return 1 + Math.max(left, right);
    }
}
''',
    ),
    dict(
        lc=236, slug="lowest-common-ancestor-of-a-binary-tree", level="Medium",
        unit=UNIT, topic="LCA",
        title="Lowest Common Ancestor of a Binary Tree",
        question='''
Given a binary tree and two nodes p and q in it, find their lowest common
ancestor: the deepest node that has both p and q as descendants, where a node
is allowed to be a descendant of itself.
Recurse down. If the current node is null or is p or q, return it. If both
sides come back non-null then p and q lie in different subtrees, so the current
node is the answer; otherwise pass up whichever side was non-null.
Input Format:
First line contains the level order representation of the tree.
Second line contains the values of p and q.
Output Format:
Print the value of the lowest common ancestor.
Sample Input
3 5 1 6 2 0 8 null null 7 4
5 1
Sample Output
3
Constraints:
The number of nodes is in the range 2 to 10^5.
Both p and q exist in the tree.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        if (root == null || root == p || root == q) {
            return root;
        }
        TreeNode left = lowestCommonAncestor(root.left, p, q);
        TreeNode right = lowestCommonAncestor(root.right, p, q);
        if (left != null && right != null) {
            return root;
        }
        return (left != null) ? left : right;
    }
}
''',
    ),
]
