Algo Fundamentals — Depth-first traversal with a stack
Trees
Translate three recursive traversals into explicit stack operations.

<p>Iterative Depth-First Search (DFS) traversals use a stack to mimic the recursive behavior of the traditional DFS traversals. Here's how each one is implemented for inorder, preorder, and postorder in a binary tree.</p>

## Inorder

<p><strong>Inorder traversal visits nodes in the order</strong> · Left -&gt; Root -&gt; Right.</p>

<ul>
<li>Initialize an empty stack and a pointer current to the root node.</li>
<li>Push all the left children of the current node onto the stack until you reach a leaf.</li>
<li>Pop the top of the stack, visit it (add it to the result), and then move to its right child.</li>
<li>Repeat until both the stack is empty and current is null.</li>
</ul>

~~~cpp
vector<int> inorderIterative(TreeNode* root){
    vector<int> result;
    vector<TreeNode*> stack;
    TreeNode* cur = root;
    while(cur || !stack.empty()){
        // Push all left children onto the stack
        while(cur){
            stack.push_back(cur);
            cur = cur->left;
        }
        cur = stack.back();
        stack.pop_back();
        result.push_back(cur->val);
        cur = cur->right;
    }
    return result;
}
~~~

## Preorder

<p><strong>Preorder traversal visits nodes in the order</strong> · Root -&gt; Left -&gt; Right.</p>

<ul>
<li>Initialize an empty stack and push the root node onto it.</li>
<li>While the stack is not empty, pop the top of the stack, visit it (add it to the result), and push its right child, then its left child onto the stack.</li>
<li>Pushing the right child first ensures that the left child is processed first.</li>
</ul>

~~~cpp
vector<int> preorderIterative(TreeNode* root){
    vector<int> result;
    if (root == nullptr) return result;

    vector<TreeNode*> stack;
    stack.push_back(root);

    while(!stack.empty()){
        TreeNode* node = stack.back();
        stack.pop_back();
        result.push_back(node->val);
        if(node->right) stack.push_back(node->right);
        if(node->left) stack.push_back(node->left);
    }
    return result;
}
~~~

## PostOrder

<p><strong>Postorder traversal visits nodes in the order</strong> · Left -&gt; Right -&gt; Root.</p>

<p>For postorder traversal, one approach is to use a modified preorder traversal order: Root -&gt; Right -&gt; Left. Then reverse the final result.</p>

<ul>
<li>Initialize an empty stack and push the root node onto it.</li>
<li>While the stack is not empty, pop the node, add it to the result, and push its left child, then its right child onto the stack.</li>
<li>Once finished, reverse the result to get the postorder sequence.</li>
</ul>

~~~cpp
vector<int> postorderIterative(TreeNode* root){
    vector<int> result;
    if (root == nullptr) return result;

    vector<TreeNode*> stack;
    stack.push_back(root);

    while(!stack.empty()){
        TreeNode* node = stack.back();
        stack.pop_back();
        result.push_back(node->val);
        if(node->left) stack.push_back(node->left);
        if(node->right) stack.push_back(node->right);
    }
    reverse(result.begin(), result.end());
    return result;
}
~~~

<details class="recall"><summary><small>Quick check</small>Why push the right child first in preorder?</summary><p>The stack removes the most recent entry first, so the left child is visited next.</p></details>
