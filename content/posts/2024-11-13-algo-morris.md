Algo Fundamentals — Morris traversal and temporary threads
Trees
Borrow a null pointer to find the way back to a parent without an explicit stack.

<p>So far all the traversal methods we talked about take up O(n) memory in the worst case, however it is possible to traverse the tree in O(1) constant space.</p>

<p>Morris Traversal is a tree traversal algorithm that achieves in-order and pre-order traversals without using recursion or additional stack space, making it an O(1) space complexity solution. This is done by modifying the tree structure temporarily to create links (threads) and then restoring it afterward.</p>

## Morris In-Order

<p><strong>In-order traversal visits nodes in the order</strong> · left subtree → root → right subtree.</p>

<p><strong>Let’s consider the following binary tree</strong></p>

<figure class="note"><img src="/figures/58.webp" alt="The dashed arrows illustrate temporary return paths from predecessors." loading="lazy" decoding="async"><figcaption>The dashed arrows illustrate temporary return paths from predecessors.</figcaption></figure>

<p>The inorder traversal would go all the way left process 4, then process it’s parent node 2, then go to the right subtree where we process node 5 and 6, and backtrack all the way up to the root node 1, then finally we’d process the right node 3. This gives us a traversal output of [4, 2, 5, 6, 1, 3]</p>

<p>One thing to note here is that at each subtree we go from the in-order predecessor (rightmost node in left subtree) to the root. For instance at node 2, the in order predecessor is 4, so we process the predecessor and then jump back to 2 and process it. The same is true at the root node 1 where the inorder predecessor is 6, so we process it and jump back to the root and process 1. Usually in regular inorder traversal the recursive stack handles this back tracking for us, however since we can’t use recursion we will make a threaded connection from the inorder predecessor to the root by setting the right pointer of the right-most node in the left subtree of any given node back to itself. These threaded connections are seen in the image above.</p>

<p>There are 3 main cases we must consider when applying this threaded concept.</p>

<p>Case 1 is when there is no left subtree for a given node, in such a case we simply process the current node and go right as we do in regular inorder traversal.</p>

<p>Case 2 is if for a given node there is a left subtree, in which case before moving left and processing the left subtree we must make a connection between the inorder predecessor and the current node. So we get the rightmost node on the left subtree and thread it to the current node, only after this connection has been made can we go left and process the left subtree as we do for inorder traversal.</p>

<p>Case 3 is if there is a left subtree but the inorder predecessor is already threaded to the current node, then we will remove the thread, and move right. This makes sense because we’d only encounter an existing thread if we’ve already processed the left subtree and processed the current node, in which case we must restore the tree by removing the thread and proceed right as we do with inorder traversal.</p>

<p><strong>Let’s walk through this</strong></p>

<figure class="note"><img src="/figures/59.webp" alt="Thread node 6 back to node 1." loading="lazy" decoding="async"><figcaption>Thread node 6 back to node 1.</figcaption></figure>

<p>So we start off at the root node and since there is a left subtree, we proceed to find the inorder predecessor and make a thread back to our root.</p>

<figure class="note"><img src="/figures/60.webp" alt="Thread node 4 back to node 2." loading="lazy" decoding="async"><figcaption>Thread node 4 back to node 2.</figcaption></figure>

<p>Now that the thread is made we set our current node to the left node, at which point we see that a left subtree exists. So just like before we make a threaded connection from the rightmost node in the left subtree.</p>

<figure class="note"><img src="/figures/61.webp" alt="Visit 4 and follow its temporary link." loading="lazy" decoding="async"><figcaption>Visit 4 and follow its temporary link.</figcaption></figure>

<p>Now we move left and notice that there is no left subtree so we process the current node which is 4, and move right.</p>

<figure class="note"><img src="/figures/62.webp" alt="Remove the thread from 4 and visit 2." loading="lazy" decoding="async"><figcaption>Remove the thread from 4 and visit 2.</figcaption></figure>

<p>Moving right follows the thread and brings us back to node 2, at which point we need to decide whether to go left or right. Since there is a left subtree we try to get the inorder predecessor but notice that it is already linked to our current node. Therefore the left subtree has been processed so we remove the threaded connection process node 2 and move right.</p>

<figure class="note"><img src="/figures/63.webp" alt="Visit 5 and follow its right child." loading="lazy" decoding="async"><figcaption>Visit 5 and follow its right child.</figcaption></figure>

<p>Here there is no left subtree so we process the current node and move right.</p>

<figure class="note"><img src="/figures/64.webp" alt="Visit 6 and follow its thread to the root." loading="lazy" decoding="async"><figcaption>Visit 6 and follow its thread to the root.</figcaption></figure>

<p>Here there is also no left subtree so we process the current node and move right which takes us back to the root.</p>

<figure class="note"><img src="/figures/65.webp" alt="Remove the thread from 6 and visit 1." loading="lazy" decoding="async"><figcaption>Remove the thread from 6 and visit 1.</figcaption></figure>

<p>Now at the root we see that there is a left subtree so we get the inorder predecessor, and we end up finding that it links back to the root. So we remove the thread, process the root node and move right.</p>

<figure class="note"><img src="/figures/66.webp" alt="Visit 3 to finish. Both borrowed links are null again." loading="lazy" decoding="async"><figcaption>Visit 3 to finish. Both borrowed links are null again.</figcaption></figure>

<p>Now at this node we see that there is no left subtree so we process node 3 and since there is no right node we have come to the end of our traversal.</p>

<p><strong>Our total traversal gives us</strong> · [4, 2, 5, 6, 1, 3], which is the exact same output as if we were to do normal recursive inorder traversal.</p>

<p><strong>Summary</strong></p>

<ul>
<li><strong>If current has no left child</strong> · Visit current, then move to current.right.</li>
</ul>

<p><strong>If current has a left child</strong></p>

<ul>
<li>Find the rightmost node in current’s left subtree (the in-order predecessor).</li>
</ul>

<p><strong>If the predecessor’s right child is nullptr</strong></p>

<ul>
<li>Set it to current (create a thread) and move current to its left child.</li>
</ul>

<p><strong>If the predecessor’s right child points to current</strong></p>

<ul>
<li>Remove the thread, visit current, and move to current.right.</li>
</ul>

Implementation:

~~~cpp
void morrisInorder(TreeNode* root){
    TreeNode* cur = root;
    while(cur){
        if(!cur->left){
            cout<<cur->val<<'\n'; // process node
            cur = cur->right; // go right
        } else {
            // get predecessor
            TreeNode* pred = cur->left;
            while(pred && pred->right && pred->right != cur)
                pred = pred->right;
            if(!pred->right){
                pred->right = cur; // make thread
                cur = cur->left; // go left
            } else if(pred->right==cur){
                pred->right = nullptr; // remove thread
                cout<<cur->val<<'\n'; // process current node
                cur = cur->right; // go right
            }
        }
    }
}
~~~

## Morris Pre-Order

<p><strong>Pre-order traversal visits nodes in the order</strong> · root → left subtree → right subtree.</p>

<p>The difference between morris inorder and preorder traversal is a single one liner change in implementation. Since we still visit the right subtree at the end, we still need to get the inorder predecessor (rightmost node in left subtree) and make a thread to the current node. Only difference is that after we make a thread, we process the current node and then move to the left subtree as we do in a normal pre-order traversal. Then in the case that we find that the predecessor already points to the current node we want to simply remove the thread and move current to the right subtree, as this indicates that we’ve already explored the left subtree.</p>

<p><strong>Summary</strong></p>

<ul>
<li><strong>If current has no left child</strong> · Visit current, then move to current.right.</li>
</ul>

<p><strong>If current has a left child</strong></p>

<ul>
<li>Find the rightmost node in current’s left subtree (the in-order predecessor).</li>
</ul>

<p><strong>If the predecessor’s right child is nullptr</strong></p>

<ul>
<li>Set it to current (create a thread), visit current, and move current to its left child.</li>
</ul>

<p><strong>If the predecessor’s right child points to current</strong></p>

<ul>
<li>Remove the thread, and move to current.right.</li>
</ul>

~~~cpp
void morrisPreorder(TreeNode* root){
    TreeNode* cur = root;
    while(cur){
        if(!cur->left){
            cout<<cur->val<<'\n'; // process node
            cur = cur->right; // go right
        } else {
            // get predecessor
            TreeNode* pred = cur->left;
            while(pred && pred->right && pred->right != cur)
                pred = pred->right;
            if(!pred->right){
                pred->right = cur; // make thread
                cout<<cur->val<<'\n'; // process current node
                cur = cur->left; // go left
            } else if(pred->right==cur){
                pred->right = nullptr; // remove thread
                cur = cur->right; // go right
            }
        }
    }
}
~~~

## Morris Post-Order

<small class="extension">Study extension</small>

Mirror preorder to visit root, right, left. Reverse the recorded values to get left, right, root. Thread the left link of the leftmost node in the right subtree. This version uses O(1) working space beyond the O(n) output.

~~~cpp
vector<int> morrisPostorder(TreeNode* cur) {
    vector<int> out;
    while (cur) {
        if (!cur->right) {
            out.push_back(cur->val);
            cur = cur->left;
            continue;
        }
        auto* next = cur->right;
        while (next->left && next->left != cur) next = next->left;
        if (!next->left) {
            out.push_back(cur->val);
            next->left = cur;
            cur = cur->right;
        } else {
            next->left = nullptr;
            cur = cur->left;
        }
    }
    reverse(out.begin(), out.end());
    return out;
}
~~~

[Postorder traversal problem](https://leetcode.com/problems/binary-tree-postorder-traversal/)

<details class="recall"><summary><small>Quick check</small>Why must every thread be removed?</summary><p>A forgotten link can create a cycle. Even an early return must restore the original tree.</p></details>
