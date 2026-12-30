Algo Fundamentals — The shape of a binary tree
Trees
Distinguish full, perfect, complete and balanced trees with hand-drawn examples.

## Binary Tree

<p>A binary tree is a hierarchical data structure in which each node has at most two children: a left child and a right child. It is one of the most fundamental data structures in computer science and is widely used in applications such as searching, sorting, and hierarchical data organization.</p>

## Structure of a Binary Tree

<p><strong>Node</strong> · The fundamental building block of a binary tree. Each node contains:</p>

<ul>
<li><strong>Data</strong> · The value stored at that node.</li>
<li><strong>Left Child</strong> · A pointer/reference to the left child node (can be null/nullptr if it doesn't exist).</li>
<li><strong>Right Child</strong> · A pointer/reference to the right child node (can be null/nullptr if it doesn't exist).</li>
<li><strong>Root</strong> · The topmost node in the tree, from which all other nodes descend.</li>
<li><strong>Leaf</strong> · A node that has no children (both left and right children are null).</li>
<li><strong>Subtree</strong> · Any node along with its descendants forms a subtree of the tree.</li>
<li><strong>Internal Node</strong> · Any node that is neither a leaf or a root node.</li>
</ul>

<p>The following is an example of a binary tree</p>

<figure class="note"><img src="/figures/45.webp" alt="A root of 10 with two subtrees and leaves 3, 7, 12 and 18." loading="lazy" decoding="async"><figcaption>A root of 10 with two subtrees and leaves 3, 7, 12 and 18.</figcaption></figure>

<p>As seen above, the tree is rooted at 10, with a left child of 5 and a right child of 15. Its left and right subtrees also start at 5 and 15 respectively. Additionally we can see the leaf nodes at the end of the tree with no child nodes.</p>

## Binary Tree Terminology

<ul>
<li><strong>Depth of a node</strong> · The number of edges from the root to the node.</li>
<li><strong>Height of a node</strong> · The number of edges on the longest path from the node to a leaf.</li>
<li><strong>Level of a node</strong> · The depth + 1. Root is at level 1, its children at level 2, and so on.</li>
<li><strong>Height of a tree</strong> · The height of the root node, i.e., the longest path from the root to a leaf.</li>
</ul>

<p>From the example above, we can see that the depth of node 5 is 1, since there is one edge between 5 and the root. The height of the node 5 is also 1, since there is 1 edge from 5 and the longest path to a leaf (i.e. node 3 or node 7). Additionally for node 5, we see that it is at level 2 since its depth is 1. The height of the tree is also 2 since there are 2 edges in the longest path from the root to a leaf.</p>

## Types of Binary Trees

<p>Perfect Binary Tree</p>

<p>A tree where all internal nodes have two children, and all leaf nodes are at the same level.</p>

<figure class="note"><img src="/figures/46.webp" alt="A perfect tree with all leaves at the same depth." loading="lazy" decoding="async"><figcaption>A perfect tree with all leaves at the same depth.</figcaption></figure>

<p>As seen from the example above, every node has two children or none, and the leaf nodes (4, 5, 6, 7) are on the same level.</p>

<p>Full Binary Tree</p>

<p>Every node has either 0 or 2 children. In other words, no node has only one child.</p>

<figure class="note"><img src="/figures/47.webp" alt="A full tree with two or zero children at each node." loading="lazy" decoding="async"><figcaption>A full tree with two or zero children at each node.</figcaption></figure>

<p>As seen in the example above, just like the perfect binary tree, every node has either two children or none. However for a full binary tree not all leaf nodes need to be on the same level.</p>

<p>Complete Binary Tree</p>

<p>All levels are completely filled except possibly the last one, and the last level is filled from left to right.</p>

<figure class="note"><img src="/figures/48.webp" alt="A complete tree fills its last level from left to right." loading="lazy" decoding="async"><figcaption>A complete tree fills its last level from left to right.</figcaption></figure>

The first two levels are full. Nodes 4, 5 and 6 occupy the leftmost positions at the last level, so the tree is complete.

<p>Balanced Binary Tree</p>

<p>A tree where the height difference between the left and right subtrees of any node is at most 1.</p>

<figure class="note"><img src="/figures/49.webp" alt="The subtree heights differ by at most one at every node." loading="lazy" decoding="async"><figcaption>The subtree heights differ by at most one at every node.</figcaption></figure>

<p>We see from the example above that the height of the left subtree and right subtree starting from the root are both equal to 2. Moreover the height difference between left and right subtrees of every node is either 0 or 1, so the tree is balanced. Unlike the complete tree, the levels don’t have to be filled as long as the height difference remains within 1 for all nodes.</p>

## Implementation

<p><strong>A binary tree can be implemented with the following node class</strong></p>

~~~cpp
class TreeNode {
public:
    int val;
    TreeNode* left;
    TreeNode* right;

    TreeNode(int value){
        val = value;
        left = nullptr;
        right = nullptr;
    }
};
~~~

<details class="recall"><summary><small>Quick check</small>Can a complete tree have a node with just one child?</summary><p>Yes. The last internal node may have just a left child.</p></details>
