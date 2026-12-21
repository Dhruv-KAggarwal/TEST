UNIT = "Unit 7 - Trees, BST and Trie"
TOPIC = "Trie"

ITEMS = [
    dict(
        lc=208, slug="implement-trie-prefix-tree", level="Medium", unit=UNIT,
        topic=TOPIC, title="Implement Trie (Prefix Tree)",
        question='''
A trie, or prefix tree, is a tree structure used to store and retrieve keys in
a set of strings. Implement the Trie class with insert(word), search(word)
which returns true only if the exact word was inserted, and startsWith(prefix)
which returns true if any inserted word begins with the prefix.
Each node holds 26 child links and a flag marking the end of a word. Insert
walks the word creating missing nodes; search and startsWith walk the same way
and differ only in whether the end-of-word flag must be set.
Input Format:
First line contains an integer q, the number of operations.
Each of the next q lines contains insert w, search w or startsWith p.
Output Format:
Print the result of each search and startsWith on a new line.
Sample Input
5
insert apple
search apple
search app
startsWith app
insert app
Sample Output
true
false
true
Constraints:
1 <= word.length <= 2000
Words consist of lowercase English letters.
Expected Time Complexity: O(length) per operation
''',
        solution='''
class Trie {
    private static class Node {
        Node[] children = new Node[26];
        boolean isWord = false;
    }

    private Node root = new Node();

    public void insert(String word) {
        Node node = root;
        for (char c : word.toCharArray()) {
            int index = c - 'a';
            if (node.children[index] == null) {
                node.children[index] = new Node();
            }
            node = node.children[index];
        }
        node.isWord = true;
    }

    public boolean search(String word) {
        Node node = find(word);
        return node != null && node.isWord;
    }

    public boolean startsWith(String prefix) {
        return find(prefix) != null;
    }

    private Node find(String s) {
        Node node = root;
        for (char c : s.toCharArray()) {
            node = node.children[c - 'a'];
            if (node == null) {
                return null;
            }
        }
        return node;
    }
}
''',
    ),
    dict(
        lc=211, slug="design-add-and-search-words-data-structure",
        level="Medium", unit=UNIT, topic=TOPIC,
        title="Design Add and Search Words Data Structure",
        question='''
Design a data structure that supports adding new words and searching for a
word, where the search string may contain dots. A dot matches any single
letter. Implement WordDictionary with addWord(word) and search(word).
Build a trie as usual. The search becomes a small backtracking walk: on a
normal letter follow that one link, on a dot try every non-null child at that
depth.
Input Format:
First line contains an integer q, the number of operations.
Each of the next q lines contains addWord w or search w.
Output Format:
Print the result of each search on a new line.
Sample Input
5
addWord bad
addWord dad
search pad
search .ad
search b..
Sample Output
false
true
true
Constraints:
1 <= word.length <= 25
At most 10^4 calls will be made.
''',
        solution='''
class WordDictionary {
    private static class Node {
        Node[] children = new Node[26];
        boolean isWord = false;
    }

    private Node root = new Node();

    public void addWord(String word) {
        Node node = root;
        for (char c : word.toCharArray()) {
            int index = c - 'a';
            if (node.children[index] == null) {
                node.children[index] = new Node();
            }
            node = node.children[index];
        }
        node.isWord = true;
    }

    public boolean search(String word) {
        return search(word, 0, root);
    }

    private boolean search(String word, int index, Node node) {
        if (node == null) {
            return false;
        }
        if (index == word.length()) {
            return node.isWord;
        }
        char c = word.charAt(index);
        if (c == '.') {
            for (Node child : node.children) {
                if (search(word, index + 1, child)) {
                    return true;
                }
            }
            return false;
        }
        return search(word, index + 1, node.children[c - 'a']);
    }
}
''',
    ),
    dict(
        lc=212, slug="word-search-ii", level="Hard", unit=UNIT,
        topic="Trie + backtracking", title="Word Search II",
        question='''
Given an m x n board of characters and a list of words, return all the words
from the list that can be built from sequentially adjacent cells of the board,
where the same cell may not be used twice in one word.
Running Word Search once per word is far too slow. Instead put all the words
into a trie and run a single depth first search from every cell, walking the
board and the trie together. A branch dies the moment the trie has no matching
child, which prunes enormous parts of the search.
Input Format:
First line contains m, n and the number of words w.
Next m lines each contain n characters separated by spaces.
Next w lines each contain a word.
Output Format:
Print each found word on its own line.
Sample Input
3 4 4
o a a n
e t a e
i h k r
oath
pea
eat
rain
Sample Output
oath
eat
Constraints:
1 <= m, n <= 12
1 <= w <= 3 * 10^4
''',
        solution='''
class Solution {
    private static class Node {
        Node[] children = new Node[26];
        String word = null;
    }

    public List<String> findWords(char[][] board, String[] words) {
        Node root = new Node();
        for (String word : words) {
            Node node = root;
            for (char c : word.toCharArray()) {
                int index = c - 'a';
                if (node.children[index] == null) {
                    node.children[index] = new Node();
                }
                node = node.children[index];
            }
            node.word = word;
        }
        List<String> result = new ArrayList<>();
        for (int r = 0; r < board.length; r++) {
            for (int c = 0; c < board[0].length; c++) {
                search(board, r, c, root, result);
            }
        }
        return result;
    }

    private void search(char[][] board, int r, int c, Node node, List<String> result) {
        if (r < 0 || r >= board.length || c < 0 || c >= board[0].length) {
            return;
        }
        char letter = board[r][c];
        if (letter == '#') {
            return;
        }
        Node next = node.children[letter - 'a'];
        if (next == null) {
            return;
        }
        if (next.word != null) {
            result.add(next.word);
            next.word = null;
        }
        board[r][c] = '#';
        search(board, r + 1, c, next, result);
        search(board, r - 1, c, next, result);
        search(board, r, c + 1, next, result);
        search(board, r, c - 1, next, result);
        board[r][c] = letter;
    }
}
''',
    ),
]
