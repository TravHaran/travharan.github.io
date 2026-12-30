Algo Fundamentals — Choosing exactly k elements
Backtracking
Prune the subset tree and compare the number of leaves with the binomial coefficient.

<p>Suppose you are given two numbers n and k, return all possible combinations of size=k, choosing from values between 1 and n.</p>

<p>For example, if we are given numbers n = 5 and k = 2, that means we need to generate all combinations of numbers ranging from 1 to 5, but our combinations can only contain two elements.</p>

<p>To solve this problem we can model it using a binary decision tree, where just like the distinct subset problem we iterate through i = 1 to n, and choose whether to include i or not. We have two base cases here, where we know that if our combination size equals k then we need to add it to our result, and secondly if i exceeds n then we stop.</p>

<figure class="note"><img src="/figures/80.webp" alt="Choose a first element and then a larger partner from the remaining suffix." loading="lazy" decoding="async"><figcaption>Choose a first element and then a larger partner from the remaining suffix.</figcaption></figure>

<p>The general idea of the decision tree is shown above. Generating all combinations in this manner requires O(k × 2ⁿ) time complexity, since it takes O(k) time to build a single combination, and O(2ⁿ) to reach all possible combinations in the worst case. More realistically The space complexity is dependent on the recursive call stack which at most holds k items so the space complexity is O(k).</p>

~~~cpp
vector<vector<int>> res;
// Time: O(k*2^n)
void dfs(int i, int n, int k, vector<int>& cur){
    if(cur.size()==k){
        res.push_back(cur);
        return;
    }
    if(i > n) return;
    // decision to include i
    cur.push_back(i);
    dfs(i+1, n, k, cur);
    // backtrack to exclude i
    cur.pop_back();
    dfs(i+1, n, k, cur);
}

vector<vector<int>> combinations(int n, int k){
    res.clear();
    vector<int> cur;
    dfs(1, n, k, cur);
    return res;
}
~~~

Generating all subsets and keeping just the ones of size k explores choices I can rule out earlier. How many answers do I actually need?

There are C(n, k) = n! / (k! × (n − k)!) ways to choose k items. For five choose two that gives 120 / (2 × 6) = 10.

The count is one term of the full subset sum 2ⁿ. When building a combination I can stop the loop as soon as the remaining suffix is too short to fill the remaining slots.

<p>So in order to model this problem more efficiently we need to restructure our decision tree such that at each point in our decision tree we can choose to include any of the numbers ranging from i to n. To avoid duplicates in our decision tree every time we go to the left child we can only use numbers greater than i.</p>

<p><strong>Our decision tree will look as follows</strong></p>

<figure class="note"><img src="/figures/81.webp" alt="The ten unordered pairs of distinct numbers from 1 through 5." loading="lazy" decoding="async"><figcaption>The ten unordered pairs of distinct numbers from 1 through 5.</figcaption></figure>

<p>Based on this idea we can implement our optimized backtracking solution as follows:</p>

~~~cpp
vector<vector<int>> res;
// Time: O(k*nCk), where nCk is the binomial coefficient
void dfs(int i, int n, int k, vector<int>& cur){
    if(cur.size()==k){
        res.push_back(cur);
        return;
    }
    if(i > n) return;
    for(int j = i; j <= n - (k - int(cur.size())) + 1; j++){
        // include j
        cur.push_back(j);
        dfs(j+1, n, k, cur);
        // backtrack to exclude j
        cur.pop_back();
    }
}

vector<vector<int>> combinations(int n, int k){
    res.clear();
    vector<int> cur;
    dfs(1, n, k, cur);
    return res;
}
~~~

<details class="recall"><summary><small>Quick check</small>How many pairs can I choose from five values?</summary><p>Ten. Five choices times four partners counts each pair twice.</p></details>
