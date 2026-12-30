Algo Fundamentals — Subsets with and without duplicates
Backtracking
Draw the include-or-skip tree and remove repeated answers by skipping equal runs.

<p>Let’s consider a problem that requires combinatorics. Suppose you are given a list of distinct nums, return all possible distinct subsets. Note that order doesn’t matter in the subset.</p>

<p>Let’s consider an example</p>

<figure class="note"><img src="/figures/77.webp" alt="Three binary choices give eight subsets of [1, 2, 3], including the empty set." loading="lazy" decoding="async"><figcaption>Three binary choices give eight subsets of [1, 2, 3], including the empty set.</figcaption></figure>

Each of n positions offers two choices. For distinct values the leaves give 2ⁿ subsets. Copying them costs O(n × 2ⁿ) time and output space. The active path and call stack use O(n) extra space.

The two branches must start with the same prefix.

At the end of the array, save a copy of the current subset.

Otherwise, choose the element at index i and explore the remaining suffix.

Undo that choice by popping the element.

Explore the same suffix without the element.

The second recursive call explores the skip branch with the original prefix restored.

~~~cpp
vector<vector<int>> res;
void dfs(int i, vector<int>& nums, vector<int>& cur){
    if(i >= nums.size()){ // subset complete
        res.push_back(cur);
        return;
    }
    // decision to include i
    cur.push_back(nums[i]);
    dfs(i+1, nums, cur);
    // backtrack to exclude i
    cur.pop_back();
    dfs(i+1, nums, cur);
}

vector<vector<int>> subsets(vector<int>& nums){
    res.clear();
    vector<int> cur;
    dfs(0, nums, cur);
    return res;
}
~~~

<p><strong>Now we can slightly modify the problem by asking the following</strong></p>

<p>Given a list of nums that are not necessarily distinct, return all possible distinct subsets.</p>

<p><strong>consider the following example</strong></p>

<figure class="note"><img src="/figures/78.webp" alt="Equal values create repeated leaves in the decision tree." loading="lazy" decoding="async"><figcaption>Equal values create repeated leaves in the decision tree.</figcaption></figure>

<p>As we can see above, our backtracking approach returns duplicates if we try the same approach as before in our decision tree. So instead we need to modify our decision condition.</p>

<p>Instead having to choose between having to include the current index, or not and move to the next. We’ll either choose the index or skip to the next index value that’s not equal to the current index value.</p>

<p><strong>Applying this recursively gives us the following decision tree</strong></p>

<figure class="note"><img src="/figures/79.webp" alt="Skipping the run of equal values on exclusion removes those repeated choices." loading="lazy" decoding="async"><figcaption>Skipping the run of equal values on exclusion removes those repeated choices.</figcaption></figure>

<p>As we can see, doing this allows us to avoid duplicate subsets.</p>

<p>It should be noted that we can only skip the duplicate values if we sorted the input array. This allows us to skip duplicates by using a while loop as long as the current value is equal to the next.</p>

<p>Therefore we must first sort the input array if there are duplicates, and then we can apply this backtracking algorithm.</p>

~~~cpp
vector<vector<int>> res;
void dfs(int i, vector<int>& nums, vector<int>& cur){
    if(i >= nums.size()){ // subset complete
        res.push_back(cur);
        return;
    }
    // decision to include i
    cur.push_back(nums[i]);
    dfs(i+1, nums, cur);
    // backtrack to exclude nums[i]
    cur.pop_back();
    while(i+1 < nums.size() && nums[i]==nums[i+1]) i++;
    dfs(i+1, nums, cur);
}

vector<vector<int>> subsets(vector<int>& nums){
    sort(nums.begin(), nums.end());
    res.clear();
    vector<int> cur;
    dfs(0, nums, cur);
    return res;
}
~~~

<details class="recall"><summary><small>Quick check</small>How many distinct subsets does [1, 2, 2] have?</summary><p>Six. Choose zero or one copy of 1 and zero, one or two copies of 2.</p></details>
