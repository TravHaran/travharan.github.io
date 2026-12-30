Algo Fundamentals — A segment tree for changing sums
Tries and range queries
Build a tree over five numbers and follow a query and a point update down different branches.

<p>Suppose you are given the following problem.</p>

<p>Given an integer array nums, handle multiple queries of the following types:</p>

<ul>
<li>Update the value of an element in nums.</li>
<li>Calculate the sum of the elements of nums between indices left and right inclusive where left &lt;= right. (rangeSum)</li>
</ul>

<p>Typically if we didn’t have to worry about updating the values in the array, we can actually handle the range sum queries in constant time by computing the prefix sum array, and using that to handle each query. However every time we need to update the array we would need to compute the prefix sum array, which would require O(n) time. So we can see that this approach requires O(n) for update and O(1) for rangeSum operations. What if we could reduce the time complexity of the update function by making a tradeoff in time complexity for rangeSum operations.</p>

<p>Segment Trees are a data structure that allow for the update and rangeSum operations to both occur in O(log n) time. A segment tree divides the array into segments (subarrays) and organizes these segments in a binary tree structure. Each node in the segment tree represents a range (or segment) of the array and holds aggregate information (like sum, min, max) about that range. Leaf nodes represent individual elements of the array, while each internal node represents the aggregate of a larger segment composed of its children.</p>

<p>The following is a visual representation of a segment tree over the array: a = [1, 3, -2, 8, -7]</p>

<figure class="note"><img loading="lazy" decoding="async" src="/figures/70.svg" alt="Each interval stores the sum of its children. The root holds 3."><figcaption>Each interval stores the sum of its children. The root holds 3.</figcaption></figure>

<p>The height of the Segment Tree is O(log n), because when going down from the root to the leaves the size of the segments decreases approximately by half.</p>

## Construction

<p><strong>Before constructing the segment tree, we need to decide</strong></p>

<ul>
<li>the value that gets stored at each node of the segment tree. For example, in a sum segment tree, a node would store the sum of the elements in its range [l, r].</li>
<li>the merge operation that merges two siblings in a segment tree. For example in a sum segment tree, the two nodes corresponding to ranges a[l1…r1] and a[l2…r2] would be merged into a node corresponding to the range a[l1…r2] by adding the values of the two nodes.</li>
</ul>

<p>Note that a vertex is a leaf vertex, if its corresponding segment covers only one value in the original array. It is present at the lowermost level of a segment tree. It;s value would be equal to the corresponding element a[i].</p>

<p>Now, for construction of the segment tree, we start at the bottom level (the leaf vertices) and assign them their respective values. On the basis of these values, we can compute the values of the previous level, using the merge function. On the basis of those we can compute the values of the previous, and repeat the procedure working our way up the tree until we reach the root.</p>

<p>It is convenient to describe this operation recursively, in the other direction, i.e. from the root to the leaf nodes. The construction procedure, if called on a non-leaf node does the following:</p>

<ul>
<li>recursively construct the values of the two child nodes</li>
<li>merge the computed values of these children</li>
</ul>

We start the construction at the root vertex, and hence, we are able to compute the entire segment tree.

<p>The time complexity of this construction is O(n), assuming that the merge operation is constant time (the merge operation gets called n times, which is equal to the number of internal nodes in the segment tree).</p>

~~~cpp
class SegTreeNode{
public:
    int sum;
    int L;
    int R;
    SegTreeNode* left = nullptr;
    SegTreeNode* right = nullptr;
    SegTreeNode(int s, int l, int r){
        sum = s;
        L = l;
        R = r;
    }
};

class SumSegTree {
public:
    SegTreeNode* root;
    SumSegTree(vector<int>& nums){
        int l = 0, r = int(nums.size())-1;
        root = build(nums, l, r);
    }

    SegTreeNode* build(vector<int>& nums, int l, int r){
        if(l==r) return new SegTreeNode(nums[l], l, r);
        int mid = l + (r - l) / 2;
        SegTreeNode* node = new SegTreeNode(0, l, r);
        node->left = build(nums, l, mid);
        node->right = build(nums, mid+1, r);
        node->sum = node->left->sum + node->right->sum;
        return node;
    }
};
~~~

## Sum queries

<p>For now we are going to answer sum queries. As an input we receive two input integers l and r, and we have to compute the sum of the segment a[l…r] in O(log n) time.</p>

<p>To do this we will traverse the segment tree and use the precomputed sums of the segments. Let’s assume that we are currently at the vertex that covers the segment a[tl…tr]. There are three possible cases.</p>

<p>The easiest case is when the segment a[l…r] is equal to the corresponding segment of the current vertex (i.e tl = l and tr = r), then we are finished and can return the precomputed sum that is stored in the vertex.</p>

<p>Alternatively the segment of the query can fall completely in the domain of either the left or the right child. Recall that the left child covers the segment a[tl…tm] and the right vertex covers the segment a[tm+1…tr] with tm = (tl + tr)/2. In this case we can simply go to the child vertex, whose corresponding segment covers the query segment, and execute the algorithm described here with that vertex.</p>

<p>The last case is when the query segment intersects both children. In this case we have no other option as to make two recursive calls, one for each child. First we go to the left child, compute a partial answer for this vertex (i.e. the sum of values of the intersection between the segment of the query and the segment of the left child), then go to the right child, compute the partial answer using that vertex, and then combine the answers adding them up. In other words, since the left child represents the segment a[tl…tm] and the right child represents the segment a[tm+1…tr], we compute the sum query a[l…tm] using the left child, and the sum query a[tm+1…tr] using the right child.</p>

<p>So processing a sum query is a function that recursively calls itself once with either the left or the right child (without changing the query boundaries), or twice, once for the left and once for the right child (by splitting the query into two subqueries). The recursion ends whenever the boundaries of the current query segment coincide with the boundaries of the segment of the current vertex. In that case the answer will be the precomputed value of the sum of this segment, which is stored in the tree.</p>

<p>In other words, the calculation of the query is a traversal of the tree, which spreads through all necessary branches of the tree, and uses the precomputed sum values of the segments in the tree.</p>

<p>Obviously we will start the traversal from the root vertex of the Segment Tree.</p>

<p>The procedure is illustrated in the following image. Again the array a = [1, 3, -2, 8, -7] is used, and here we want to compute the sum from index 2 to 4. The colored vertices will be visited, and we will use the precomputed values of the green vertices. This gives us the result of -2 + 1 = -1.</p>

<figure class="note"><img loading="lazy" decoding="async" src="/figures/71.svg" alt="Add the two teal segments. The sum on [2, 4] is −2 + 1 = −1."><figcaption>Add the two teal segments. The sum on [2, 4] is −2 + 1 = −1.</figcaption></figure>

Why O(log n)? At each level only the leftmost and rightmost partially covered segments can split again. The interior segments are fully covered and return immediately. That gives at most four children to visit at the next level, over O(log n) levels.

<p>We can show that this proposition (at most four vertices each level) is true by induction. At the first level, we only visit one vertex, the root vertex, so here we visit less than four vertices. Now let's look at an arbitrary level. By induction hypothesis, we visit at most four vertices. If we only visit at most two vertices, the next level has at most four vertices. That is trivial, because each vertex can only cause at most two recursive calls. So let's assume that we visit three or four vertices in the current level. From those vertices, we will analyze the vertices in the middle more carefully. Since the sum query asks for the sum of a continuous subarray, we know that segments corresponding to the visited vertices in the middle will be completely covered by the segment of the sum query. Therefore these vertices will not make any recursive calls. So only the most left, and the most right vertex will have the potential to make recursive calls. And those will only create at most four recursive calls, so also the next level will satisfy the assertion. We can say that one branch approaches the left boundary of the query, and the second branch approaches the right one.</p>

<p>Therefore we visit at most 4 log n vertices in total, and that is equal to a running time of O(log n).</p>

<p>In conclusion the query works by dividing the input segment into several sub-segments for which all the sums are already precomputed and stored in the tree. And if we stop partitioning whenever the query segment coincides with the vertex segment, then we only need O(log n) such segments, which gives the effectiveness of the Segment Tree.</p>

<p>The implementation of this segment tree sum query operation is shown below as the rangeSum function:</p>

~~~cpp
int _rangeSum(SegTreeNode* node, int l, int r){
    if(node->L == l && node->R == r) return node->sum;
    int mid = node->L + (node->R - node->L)/2;
    if(l > mid) return _rangeSum(node->right, l, r);
    else if (r <= mid) return _rangeSum(node->left, l, r);
    else {
        int leftSide = _rangeSum(node->left, l, mid);
        int rightSide = _rangeSum(node->right, mid+1, r);
        return leftSide + rightSide;
    }
}

int rangeSum(int l, int r){
    return _rangeSum(root, l , r);
}
~~~

## Update queries

<p>Now we want to modify a specific element in the array, let’s say we want to do the assignment a[i] = x. So we have to rebuild the segment tree such that it corresponds to the new, modified array.</p>

<p>This query is easier than the sum query. Each level of the segment tree forms a partition of the array, therefore an element a[i] only contributes to one segment from each level. Thus only O(log n) vertices need to be updated.</p>

<p>It is easy to see that the update request can be implemented using a recursive function. The function gets passed the current tree vertex, and it recursively calls itself with one of the two child vertices (the one that contains a[i] in its segment) and after that recomputes its sum value, similar to how it is done in the build method (that is as the sum of its two children).</p>

<p>Again here is a visualization using the same array. Here we perform the update a[2] = 3. The green vertices are the vertices that we visit and update.</p>

<figure class="note"><img loading="lazy" decoding="async" src="/figures/72.svg" alt="Updating index 2 to 3 increases every teal sum by 5. The root now holds 8."><figcaption>Updating index 2 to 3 increases every teal sum by 5. The root now holds 8.</figcaption></figure>

~~~cpp
void _update(SegTreeNode* node, int idx, int val){
    if(node->L==node->R){
        node->sum = val;
        return;
    }
    int mid = node->L + (node->R - node->L)/2;
    if(idx <= mid) _update(node->left, idx, val);
    else _update(node->right, idx, val);
    node->sum = node->left->sum + node->right->sum;
}

void update(int index, int val){
    return _update(root, index, val);
}
~~~

## Putting the pieces together

~~~cpp
class SegTreeNode{
public:
    int sum;
    int L;
    int R;
    SegTreeNode* left = nullptr;
    SegTreeNode* right = nullptr;
    SegTreeNode(int s, int l, int r){
        sum = s;
        L = l;
        R = r;
    }
};

class SumSegTree {
private:
    vector<unique_ptr<SegTreeNode>> nodes;
    SegTreeNode* makeNode(int s, int l, int r) {
        nodes.push_back(make_unique<SegTreeNode>(s, l, r));
        return nodes.back().get();
    }
    SegTreeNode* build(vector<int>& nums, int l, int r){
        if(l==r) return makeNode(nums[l], l, r);
        int mid = l + (r - l) / 2;
        SegTreeNode* node = makeNode(0, l, r);
        node->left = build(nums, l, mid);
        node->right = build(nums, mid+1, r);
        node->sum = node->left->sum + node->right->sum;
        return node;
    }
    int _rangeSum(SegTreeNode* node, int l, int r){
        if(node->L == l && node->R == r) return node->sum;
        int mid = node->L + (node->R - node->L)/2;
        if(l > mid) return _rangeSum(node->right, l, r);
        else if (r <= mid) return _rangeSum(node->left, l, r);
        else {
            int leftSide = _rangeSum(node->left, l, mid);
            int rightSide = _rangeSum(node->right, mid+1, r);
            return leftSide + rightSide;
        }
    }

    void _update(SegTreeNode* node, int idx, int val){
        if(node->L==node->R){
            node->sum = val;
            return;
        }
        int mid = node->L + (node->R - node->L)/2;
        if(idx <= mid) _update(node->left, idx, val);
        else _update(node->right, idx, val);
        node->sum = node->left->sum + node->right->sum;
    }
public:
    SegTreeNode* root;
    SumSegTree(vector<int>& nums){
        int l = 0, r = int(nums.size())-1;
        if (nums.empty()) throw invalid_argument("Empty input");
        root = build(nums, l, r);
    }

    int rangeSum(int l, int r){
        return _rangeSum(root, l , r);
    }

    void update(int index, int val){
        return _update(root, index, val);
    }

};
~~~

The complete class expects a nonempty input, valid inclusive intervals and valid update indices. The node pool owns the allocated nodes.

<details class="recall"><summary><small>Quick check</small>What changes when −2 becomes 3?</summary><p>The leaf and each ancestor gain 5. Every disjoint interval keeps its old sum.</p></details>
