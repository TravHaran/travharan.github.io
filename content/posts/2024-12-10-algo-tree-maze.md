Algo Fundamentals — Backtracking through a tree maze
Backtracking
Follow a path to a leaf while undoing choices that lead to a dead end.

<p>Backtracking is an algorithmic approach for solving problems incrementally, one step at a time, while removing (or “backtracking”) steps when they lead to no solution. It’s particularly useful for problems that involve finding all possible solutions, as it explores all options systematically.</p>

<p><strong>Here’s a breakdown of how backtracking works and where it's useful</strong></p>

## Key Idea

<p>Backtracking explores all potential solutions by building them incrementally and abandoning them as soon as it determines they're not viable. It’s often used in constraint satisfaction problems where you have to build a solution within certain boundaries (like Sudoku or the N-Queens problem).</p>

## How It Works

<ul>
<li><strong>Choose</strong> · Start with an initial decision and explore options.</li>
<li><strong>Check</strong> · If the current option is viable, continue adding choices.</li>
<li><strong>Backtrack</strong> · If a choice is invalid or leads to an unsolvable state, discard it and backtrack to the previous step to explore other options.</li>
</ul>

## Typical Backtracking Problem Structure

<p><strong>Consider solving a backtracking problem with these steps</strong></p>

<ul>
<li><strong>Define the Solution Space</strong> · Identify the choices at each step (e.g., numbers, board positions).</li>
<li><strong>Recursion with Constraints</strong> · Write a recursive function that attempts to build a solution by making a choice at each step.</li>
<li><strong>Pruning</strong> · If a choice violates constraints, skip it. This is what makes backtracking efficient.</li>
</ul>

## Tree Maze

<p><strong>consider the following problem</strong></p>

<p>Determine if a path exists from the root of the tree to a leaf node. It may not contain any zeroes.</p>

<p>Return either true or false.</p>

<p><strong>Let’s consider an example</strong></p>

<figure class="note"><img src="/figures/76.webp" alt="A blocked branch forces a retreat before the path through the right child succeeds." loading="lazy" decoding="async"><figcaption>A blocked branch forces a retreat before the path through the right child succeeds.</figcaption></figure>

<p>As we can see from the tree above, we start off at the root, and since it’s not equal to zero we can move to the children. We check the left child first, and since it’s equal to zero we backtrack up and check the right child. Since the value on the right child is not equal to zero we move down to the left child and notice that it’s a leaf node that’s not equal to zero so we can return true, and pop back up in the recursive stack to return true at our root.</p>

~~~cpp
bool canReach(TreeNode* root){
    if(!root || root->val == 0) return false;
    if(!root->left && !root->right) return true;
    if(canReach(root->left))
        return true;
    if(canReach(root->right))
        return true;
    return false;
}
~~~

Now I want the successful route itself. Start with an empty path and pass it by reference. On failure it should be empty again.

~~~cpp
vector<int> path;
bool canReach(TreeNode* root, vector<int>& path){
    if(!root || root->val == 0) return false;
    path.push_back(root->val);
    if(!root->left && !root->right) return true;
    if(canReach(root->left, path))
        return true;
    if(canReach(root->right, path))
        return true;
    path.pop_back(); // backtrack
    return false;
}
~~~

## How Backtracking Works Here

<p><strong>Exploring and Building the Path</strong></p>

<ul>
<li>As we recursively traverse each node, we add root-&gt;val to the path. This builds the current path dynamically as we move deeper into the tree.</li>
</ul>

<p><strong>Pruning Invalid Paths</strong></p>

<ul>
<li>If the function encounters a nullptr (meaning no node) or a node with a zero value, it immediately returns false. This action terminates any path that has invalid nodes in it, preventing us from adding these invalid values to the path.</li>
</ul>

<p><strong>Base Case for Success</strong></p>

<ul>
<li>If a valid leaf node is reached, the function returns true, meaning that path now contains a valid root-to-leaf path.</li>
<li>Since true is returned, the recursion stops, and no further backtracking is required because we have found the valid path.</li>
</ul>

<p><strong>Backtracking (Undoing Choices)</strong></p>

<ul>
<li>If neither canReach(root-&gt;left) nor canReach(root-&gt;right) returns true, it means that neither subtree contains a valid path.</li>
</ul>

<p>At this point, path.pop_back() is called to remove the last added node from the path, undoing that choice. This step is crucial for backtracking:</p>

<ul>
<li>It allows the function to revert the path array to the state it was in before exploring the current node.</li>
<li>This ensures that when the function backtracks to explore other nodes, the path array correctly reflects only the nodes on the current exploration path.</li>
</ul>

<p><strong>Returning the Result</strong></p>

<ul>
<li>If canReach finally returns true, the path contains the valid path to a leaf.</li>
<li>If no valid path is found, canReach returns false, leaving the path empty.</li>
</ul>

## Summary of Backtracking in this Code

<p><strong>Backtracking here allows the function to</strong></p>

<ul>
<li>Build a path incrementally as we move through the nodes.</li>
<li>Undo additions to the path whenever an invalid path is detected, maintaining an accurate sequence.</li>
<li>Return only a valid path if found, with the path correctly populated or empty depending on the outcome.</li>
</ul>

<p>This backtracking approach ensures the solution is efficient and accurately constructs a valid path from the root to a leaf, if one exists.</p>

## Time Complexity

<p><strong>Visiting Each Node</strong></p>

<ul>
<li>The function performs a depth-first traversal of the tree, visiting each node exactly once.</li>
<li>In the worst case, we may need to traverse the entire tree to determine if a valid path exists.</li>
</ul>

<p><strong>Recursive Calls</strong></p>

<ul>
<li>Each recursive call handles one node and then either returns or explores the left and right subtrees.</li>
</ul>

With N nodes, the function makes O(N) calls in the worst case.

<p><strong>Overall Time Complexity</strong> · O(N).</p>

## Space Complexity

<p><strong>Recursive Stack</strong></p>

<ul>
<li>The recursive calls add to the call stack. In the worst case (if the tree is skewed or we must explore the entire depth), this would be equal to the maximum depth of the tree, which is O(H), where H is the height of the tree.</li>
<li>In the worst case, H=N for a skewed tree, and in the best case (a balanced tree), H=log N.</li>
</ul>

<p><strong>Path Vector</strong></p>

<ul>
<li>The path vector can store up to H elements at any time, as it holds the path from the root to the current node.</li>
<li>So the space required for path is also O(H).</li>
</ul>

<p><strong>Overall Space Complexity</strong> · O(H).</p>

<p>Thus, the time complexity is O(N), and the space complexity is O(H), where H is the height of the tree. In the worst case (for a skewed tree), both time and space complexity could be O(N). For a balanced tree, the space complexity would be O(log N).</p>

<details class="recall"><summary><small>Quick check</small>Why leave the path intact on success?</summary><p>It is the output. Only failed branches need to undo their last choice.</p></details>
