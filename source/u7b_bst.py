UNIT = "Unit 7 - Trees, BST and Trie"

ITEMS = [
    dict(
        lc=98, slug="validate-binary-search-tree", level="Medium", unit=UNIT,
        topic="BST validation", title="Validate Binary Search Tree",
        question='''
Given the root of a binary tree, determine if it is a valid binary search tree.
In a valid BST the left subtree of a node contains only values strictly less
than the node, the right subtree only values strictly greater, and both
subtrees are themselves valid BSTs.
Checking a node only against its children is not enough; a deep descendant can
break the order. Carry a permitted (low, high) range down the recursion and
narrow it at every step.
Input Format:
A single line with the level order representation of the tree, where null marks
a missing child.
Output Format:
Print true or false.
Sample Input
5 1 4 null null 3 6
Sample Output
false
Constraints:
The number of nodes is in the range 1 to 10^4.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public boolean isValidBST(TreeNode root) {
        return check(root, null, null);
    }

    private boolean check(TreeNode node, Integer low, Integer high) {
        if (node == null) {
            return true;
        }
        if (low != null && node.val <= low) {
            return false;
        }
        if (high != null && node.val >= high) {
            return false;
        }
        return check(node.left, low, node.val)
            && check(node.right, node.val, high);
    }
}
''',
    ),
    dict(
        lc=230, slug="kth-smallest-element-in-a-bst", level="Medium", unit=UNIT,
        topic="BST inorder", title="Kth Smallest Element in a BST",
        question='''
Given the root of a binary search tree and an integer k, return the k-th
smallest value among all the nodes, counting from 1.
An inorder traversal of a BST visits the values in sorted order, so walk
inorder with a stack and stop as soon as the k-th value is popped. There is no
need to traverse the rest of the tree.
Input Format:
First line contains the level order representation of the tree.
Second line contains the integer k.
Output Format:
Print the k-th smallest value.
Sample Input
3 1 4 null 2
1
Sample Output
1
Constraints:
1 <= k <= number of nodes <= 10^4
Expected Time Complexity: O(height + k)
''',
        solution='''
class Solution {
    public int kthSmallest(TreeNode root, int k) {
        Deque<TreeNode> stack = new ArrayDeque<>();
        TreeNode current = root;
        while (current != null || !stack.isEmpty()) {
            while (current != null) {
                stack.push(current);
                current = current.left;
            }
            current = stack.pop();
            k--;
            if (k == 0) {
                return current.val;
            }
            current = current.right;
        }
        return -1;
    }
}
''',
    ),
    dict(
        lc=700, slug="search-in-a-binary-search-tree", level="Easy", unit=UNIT,
        topic="BST search", title="Search in a Binary Search Tree",
        question='''
You are given the root of a binary search tree and an integer val. Find the
node whose value equals val and return the subtree rooted at that node. If such
a node does not exist, return null.
Compare at each node and move left or right, which costs O(height) rather than
scanning the whole tree.
Input Format:
First line contains the level order representation of the tree.
Second line contains the integer val.
Output Format:
Print the level order representation of the found subtree, or null.
Sample Input
4 2 7 1 3
2
Sample Output
2 1 3
Constraints:
The number of nodes is in the range 1 to 5000.
Expected Time Complexity: O(height)
''',
        solution='''
class Solution {
    public TreeNode searchBST(TreeNode root, int val) {
        while (root != null && root.val != val) {
            root = (val < root.val) ? root.left : root.right;
        }
        return root;
    }
}
''',
    ),
    dict(
        lc=701, slug="insert-into-a-binary-search-tree", level="Medium",
        unit=UNIT, topic="BST insertion",
        title="Insert into a Binary Search Tree",
        question='''
You are given the root of a binary search tree and a value to insert. Return
the root of the tree after the insertion. It is guaranteed that the new value
does not already exist in the tree. Any valid placement that keeps the BST
property is accepted.
Walk down as though searching for the value; the search falls off the tree
exactly at the empty slot where the new leaf belongs.
Input Format:
First line contains the level order representation of the tree.
Second line contains the value to insert.
Output Format:
Print the level order representation of the resulting tree.
Sample Input
4 2 7 1 3
5
Sample Output
4 2 7 1 3 5
Constraints:
The number of nodes is in the range 0 to 10^4.
Expected Time Complexity: O(height)
''',
        solution='''
class Solution {
    public TreeNode insertIntoBST(TreeNode root, int val) {
        if (root == null) {
            return new TreeNode(val);
        }
        if (val < root.val) {
            root.left = insertIntoBST(root.left, val);
        } else {
            root.right = insertIntoBST(root.right, val);
        }
        return root;
    }
}
''',
    ),
    dict(
        lc=450, slug="delete-node-in-a-bst", level="Medium", unit=UNIT,
        topic="BST deletion", title="Delete Node in a BST",
        question='''
Given the root of a binary search tree and a key, delete the node with that key
and return the new root. The tree must still be a valid BST afterwards.
There are three cases. A leaf is simply dropped. A node with one child is
replaced by that child. A node with two children is replaced by its inorder
successor, the smallest value in its right subtree, which is then deleted from
that subtree.
Input Format:
First line contains the level order representation of the tree.
Second line contains the key to delete.
Output Format:
Print the level order representation of the resulting tree.
Sample Input
5 3 6 2 4 null 7
3
Sample Output
5 4 6 2 null null 7
Constraints:
The number of nodes is in the range 0 to 10^4.
Expected Time Complexity: O(height)
''',
        solution='''
class Solution {
    public TreeNode deleteNode(TreeNode root, int key) {
        if (root == null) {
            return null;
        }
        if (key < root.val) {
            root.left = deleteNode(root.left, key);
        } else if (key > root.val) {
            root.right = deleteNode(root.right, key);
        } else {
            if (root.left == null) {
                return root.right;
            }
            if (root.right == null) {
                return root.left;
            }
            TreeNode successor = root.right;
            while (successor.left != null) {
                successor = successor.left;
            }
            root.val = successor.val;
            root.right = deleteNode(root.right, successor.val);
        }
        return root;
    }
}
''',
    ),
    dict(
        lc=938, slug="range-sum-of-bst", level="Easy", unit=UNIT,
        topic="BST pruning", title="Range Sum of BST",
        question='''
Given the root of a binary search tree and two integers low and high, return
the sum of the values of all nodes with a value in the inclusive range
[low, high].
Use the BST ordering to prune: if a node's value is below low, its entire left
subtree is below low too and can be skipped, and symmetrically on the right.
Input Format:
First line contains the level order representation of the tree.
Second line contains low and high.
Output Format:
Print the sum of the values in the range.
Sample Input
10 5 15 3 7 null 18
7 15
Sample Output
32
Constraints:
The number of nodes is in the range 1 to 2 * 10^4.
Expected Time Complexity: O(n) worst case, far less with pruning
''',
        solution='''
class Solution {
    public int rangeSumBST(TreeNode root, int low, int high) {
        if (root == null) {
            return 0;
        }
        if (root.val < low) {
            return rangeSumBST(root.right, low, high);
        }
        if (root.val > high) {
            return rangeSumBST(root.left, low, high);
        }
        return root.val
             + rangeSumBST(root.left, low, high)
             + rangeSumBST(root.right, low, high);
    }
}
''',
    ),
    dict(
        lc=124, slug="binary-tree-maximum-path-sum", level="Hard", unit=UNIT,
        topic="Tree DP", title="Binary Tree Maximum Path Sum",
        question='''
A path in a binary tree is a sequence of nodes where each pair of adjacent
nodes has an edge connecting them, and a node appears at most once. The path
does not need to pass through the root. The path sum is the sum of the node
values. Given the root, return the maximum path sum of any non-empty path.
Each recursive call returns the best downward chain starting at that node,
clamping negative contributions to zero. Meanwhile it records the best path
that bends at the node, which is the node value plus both child chains.
Input Format:
A single line with the level order representation of the tree.
Output Format:
Print the maximum path sum.
Sample Input
-10 9 20 null null 15 7
Sample Output
42
Constraints:
The number of nodes is in the range 1 to 3 * 10^4.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    private int best = Integer.MIN_VALUE;

    public int maxPathSum(TreeNode root) {
        bestChain(root);
        return best;
    }

    private int bestChain(TreeNode node) {
        if (node == null) {
            return 0;
        }
        int left = Math.max(0, bestChain(node.left));
        int right = Math.max(0, bestChain(node.right));
        best = Math.max(best, node.val + left + right);
        return node.val + Math.max(left, right);
    }
}
''',
    ),
    dict(
        lc=337, slug="house-robber-iii", level="Medium", unit=UNIT,
        topic="Tree DP", title="House Robber III",
        question='''
The houses form a binary tree. It is a mistake to rob two directly linked
houses on the same night, meaning a parent and its child. Given the root,
return the maximum amount of money you can rob without alerting the police.
Each node returns two numbers: the best total if this node is robbed, which is
its value plus the skipped totals of both children, and the best total if it is
skipped, which is the better option at each child independently.
Input Format:
A single line with the level order representation of the tree.
Output Format:
Print the maximum amount that can be robbed.
Sample Input
3 2 3 null 3 null 1
Sample Output
7
Constraints:
The number of nodes is in the range 1 to 10^4.
Expected Time Complexity: O(n)
''',
        solution='''
class Solution {
    public int rob(TreeNode root) {
        int[] best = robFrom(root);
        return Math.max(best[0], best[1]);
    }

    // returns { robbed, skipped }
    private int[] robFrom(TreeNode node) {
        if (node == null) {
            return new int[] { 0, 0 };
        }
        int[] left = robFrom(node.left);
        int[] right = robFrom(node.right);
        int robbed = node.val + left[1] + right[1];
        int skipped = Math.max(left[0], left[1]) + Math.max(right[0], right[1]);
        return new int[] { robbed, skipped };
    }
}
''',
    ),
]
