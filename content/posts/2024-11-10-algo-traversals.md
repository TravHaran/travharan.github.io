Algo Fundamentals — Four ways to visit a tree
Trees
Trace inorder, preorder, postorder and breadth-first traversal on the same nodes.

<p>Tree traversals are methods used to visit each node in a tree data structure in a specific order. The most common tree traversal techniques are:</p>

<ul>
<li><strong>In-Order Traversal (LNR)</strong> · Left subtree → Node → Right subtree</li>
<li><strong>Pre-Order Traversal (NLR)</strong> · Node → Left subtree → Right subtree</li>
<li><strong>Post-Order Traversal (LRN)</strong> · Left subtree → Right subtree → Node</li>
<li><strong>Level-Order Traversal</strong> · Visit nodes level by level from top to bottom.</li>
</ul>

<p>These traversals are typically applied to binary trees but can be adapted for other tree structures.</p>

<p>The first three traversal methods are classified as depth first search (DFS) methods, and the level order traversal is also known as breadth first search (BFS)</p>

## DFS

<p>In binary tree traversals, the order in which nodes are visited is what differentiates the types of Depth-First Search (DFS) traversals.</p>

## In-Order Traversal

<p><strong>In in-order traversal, we visit</strong></p>

<ul>
<li>The left subtree,</li>
<li>Then the root node,</li>
<li>And finally the right subtree.</li>
</ul>

<p>This traversal is especially useful for Binary Search Trees (BSTs) because it visits nodes in ascending order, resulting in a sorted sequence of node values.</p>

<p><strong>Let’s take a look at an example</strong></p>

<figure class="note"><img src="/figures/54.webp" alt="Inorder visits 2, 3, 4, 5, 6, 7." loading="lazy" decoding="async"><figcaption>Inorder visits 2, 3, 4, 5, 6, 7.</figcaption></figure>

<p>From the image above we can see how in-order traversal works on the tree. We start off with the root node but before processing that we continue to the left subtree until we reach the end, at which point we can process the left most node which is 2. After that we backtrack up and process the parent node which is 3, and since there is no right subtree at this point we backtrack up to the root and process the node 4. Now we recursively apply this to the right subtree, where we continue left to get 5, then process the parent which is 6. Finally since there is a right node we process that value which is 7.</p>

<p>Putting this all together we see that our in-order traversal gives us a sorted array: [2, 3, 4, 5, 6, 7].</p>

<p><strong>NOTE</strong> · the inorder traversal of a BST always results in a sorted array.</p>

~~~cpp
void inorder(TreeNode* root){
    if(!root) return;
    inorder(root->left); // left subtree
    cout<<root->val<<'\n'; // node
    inorder(root->right); // right subtree
}
~~~

## Pre-Order Traversal

<p><strong>In pre-order traversal, we visit</strong></p>

<ul>
<li>The root node first,</li>
<li>Then the left subtree,</li>
<li>Followed by the right subtree.</li>
</ul>

<p>This traversal is often used to copy or serialize a tree because it processes the root before its children.</p>

<p><strong>Let’s take a look at an example</strong></p>

<figure class="note"><img src="/figures/55.webp" alt="Preorder visits 4, 3, 2, 6, 5, 7." loading="lazy" decoding="async"><figcaption>Preorder visits 4, 3, 2, 6, 5, 7.</figcaption></figure>

<p>First we process the root node 4, then we step into its left subtree, where we process node 3, and we continue to the left again giving us node 2. At this point we don’t have a right subtree so we back track up to node 3, which also doesn’t have a right subtree, so we back track back to the root, and finally step into the right subtree. Here we process node 6, and continue left giving use node 5, then back track up and process the right subtree finishing off with node 7.</p>

<p>We can see that the output of preorder traversal is [4, 3, 2, 6, 5, 7]</p>

~~~cpp
void preorder(TreeNode* root){
    if(!root) return;
    cout<<root->val<<'\n'; // node
    preorder(root->left); // left subtree
    preorder(root->right); // right subtree
}
~~~

## Post-Order Traversal

<p><strong>In post-order traversal, we visit</strong></p>

<ul>
<li>The left subtree,</li>
<li>Then the right subtree,</li>
<li>And finally the root node.</li>
</ul>

<p>This traversal is useful for deleting nodes or freeing up resources because it processes all child nodes before the parent.</p>

<p><strong>Let’s take a look at an example</strong></p>

<figure class="note"><img src="/figures/56.webp" alt="Postorder visits 2, 3, 5, 7, 6, 4." loading="lazy" decoding="async"><figcaption>Postorder visits 2, 3, 5, 7, 6, 4.</figcaption></figure>

<p>We start off at the root node, and continue down the left subtree at which point we process node 2. At this point there is no right subtree so we back track up to node 3 and since there isn’t a right subtree here we can process node 3. Then we backtrack up to the root node, but before we can process it, we step into the right subtree, and apply the process recursively giving us node 5 at the leftmost point. Then we backtrack up to the parent node 6, and process it after processing the right child which is node 7. Now we back track up to the root and finally process node 4.</p>

<p>We can see that the output of the postorder traversal is [2, 3, 5, 7, 6, 4]</p>

~~~cpp
void postorder(TreeNode* root){
    if(!root) return;
    postorder(root->left); // left subtree
    postorder(root->right); // right subtree
    cout<<root->val<<'\n'; // node
}
~~~

<p>Each DFS traversal has a time complexity of O(n), where n is the number of nodes, because it visits each node once, and a space complexity of O(h), where h is the tree height, due to recursion stack usage.</p>

## BFS

<p>Breadth-First Search (BFS) traversal of a binary tree, also known as Level-Order Traversal, involves visiting each node level by level from top to bottom. It starts at the root and then visits all nodes at each depth level from left to right.</p>

<p>The key idea in BFS traversal is to process nodes layer by layer. This means:</p>

<ul>
<li>Start with the root node at level 0.</li>
<li>Move down to level 1, visiting all nodes at this level (i.e., the immediate children of the root).</li>
<li>Continue downwards, visiting all nodes level by level until all levels are processed.</li>
</ul>

<p>This traversal method is particularly useful when you want to see nodes at each depth of the tree or need to apply operations that depend on the depth, such as finding the minimum depth of a binary tree.</p>

<p><strong>Let’s take a look at an example</strong></p>

<figure class="note"><img src="/figures/57.webp" alt="Level order visits 4, 3, 6, 2, 5, 7." loading="lazy" decoding="async"><figcaption>Level order visits 4, 3, 6, 2, 5, 7.</figcaption></figure>

<p>We start off with the root node at level 0, and add all its children to the queue. Then process each child that’s in the queue which represents level 1, at which we have node 3 and 6. Then for each of those nodes we add their children to the queue, and move onto the next level. Now at level 2 we process all the nodes in the queue giving us nodes 2, 5 and 7.</p>

<p>We see that the output of our BFS traversal is [4, 3, 6, 2, 5, 7].</p>

~~~cpp
void bfs(TreeNode* root){
    queue<TreeNode*> q;
    if(root) q.push(root);
    int level = 0;
    while(!q.empty()){
        cout<<level<<'\n';
        int n = q.size();
        for(int i = 0; i < n; i++){
            TreeNode* cur = q.front();
            q.pop();
            cout<<cur->val<<'\n';
            if(cur->left) q.push(cur->left);
            if(cur->right) q.push(cur->right);
        }
        level++;

    }
}
~~~

<p>The time complexity of BFS in a binary tree is O(n) because it visits each node exactly once. The space complexity is O(w), where w is the maximum width of the tree (the most nodes present at any level) which is stored by the queue. In the worst case, w can be approximately O(n) if the tree is balanced, as the last level can have around half of the total nodes (n/2).</p>

<details class="recall"><summary><small>Quick check</small>Which traversal gives sorted keys in a BST?</summary><p>Inorder. It emits the smaller subtree, the node and the larger subtree.</p></details>
