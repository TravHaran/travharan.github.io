Algo Fundamentals — Permutations by swapping or counting
Backtracking
Rearrange distinct values in place and handle repeated values with a frequency table.

<p>permutations can be a bit more complicated than combinations. The main difference between permutations and combinations is that the order of the items matters in permutations, but not in combinations:</p>

<p>Permutations involve re-arranging a group of items in a specific order. Combinations involve selecting a group of items from a set, without regard to order. Mathematically permutations are defined by nPr (whereas combinations are defined by nCr). The formula for a permutation defined by nPr is shown below:</p>

<p><strong>Consider the following problem</strong></p>

<p>Given a list of unique numbers return all possible distinct permutations.</p>

<p>So for example if we were given the array [1, 2, 3].</p>

<p>We need to find all possible ways to rearrange this array.</p>

<p>One clever way to think of this is to think of each position in the array as a fixed slot, so if we fix arr[0] with value 1, then we know we can rearrange the remaining parts of the array as [1, 2, 3], and [1, 3, 2]. Now we can also generate permutations with arr[0] = 2, which gives us [2, 1, 3] and [2, 3, 1]. We can also repeat this for arr[0] fixed at value 3, giving us [3, 1, 2], and [3, 2, 1].</p>

<p><strong>This is illustrated in the decision tree shown below</strong></p>

<figure class="note"><img src="/figures/82.webp" alt="Three choices, then two, then one give six permutations." loading="lazy" decoding="async"><figcaption>Three choices, then two, then one give six permutations.</figcaption></figure>

<p>So the key idea here is to think of each position in the list as a "slot" that needs to be filled. To generate all permutations, we try placing each possible element in this slot, one at a time. Once an element is placed at the current slot, we "fix" it there and then recursively arrange the remaining elements in the following slots.</p>

<p>For a given position start, we generate different configurations by swapping the element at start with each subsequent element (including itself). By swapping elements in-place, we are temporarily reordering the array to create a new configuration. After exploring that configuration, we "undo" the swap to restore the original order, which is essential for exploring other configurations in the recursive tree.</p>

<p><strong>The swapping solution allows us to explore each possible arrangement by</strong></p>

<ul>
<li>Fixing an element in each slot via swapping.</li>
<li>Recursively arranging the remaining elements.</li>
<li>Backtracking by reversing each swap, ensuring the original list order is preserved at each level of recursion.</li>
</ul>

<p>This in-place swapping method has an optimized memory usage and eliminates the need for making copies of each permutation at every recursive call.</p>

There are n! permutations of n distinct values, and each copy costs O(n). The total time is O(n × n!).

<p>The space complexity is also O(n×n!) due to the storage of all permutations, with an additional O(n) space for the recursive call stack.</p>

~~~cpp
vector<vector<int>> res;
void dfs(vector<int>& nums, int start){
    if(start == nums.size()){
        res.push_back(nums);
        return;
    }
    for(int i = start; i < nums.size(); i++){
        // fix start by swapping
        swap(nums[i], nums[start]);
        dfs(nums, start+1); // rearrange remaining elements
        // backtrack by undoing swap
        swap(nums[i], nums[start]);
    }
}

vector<vector<int>> permute(vector<int>& nums){
    res = {};
    dfs(nums, 0);
    return res;
}
~~~

<p>Now suppose the problem got a bit more complicated and instead we were asked to find all distinct permutations in a list that may contain duplicates.</p>

<p>The solution for generating unique permutations using a frequency count leverages backtracking and an unordered map to efficiently manage duplicates. By first counting the occurrences of each unique element in the input list, the algorithm avoids generating repeated permutations. The backtracking function constructs permutations recursively by checking the count of each element: if an element is available (count &gt; 0), it is added to the current permutation, and its count is decremented. Upon returning from recursion, the element is removed from the current permutation, and its count is incremented back, allowing it to be used in future permutations. This approach ensures all generated permutations are unique and efficiently handles duplicates, achieving an overall time complexity of O(n!) for generating permutations while maintaining a space complexity of O(n) for the result storage and current permutation.</p>

<p><strong>Handling Duplicates</strong></p>

<ul>
<li>Since the algorithm constructs permutations by decrementing the count of each element, it inherently avoids generating duplicate permutations. When an element has a count of zero, it won't be included in future permutations until it is incremented back.</li>
<li>This approach ensures that each unique permutation is built from a distinct combination of available elements.</li>
</ul>

<p>The following is the implementation of this approach.</p>

~~~cpp
vector<vector<int>> res;
void dfs(unordered_map<int, int>& counter, int n, vector<int>& comb){
    if(comb.size()==n){
        res.push_back(comb);
        return;
    }
    for(auto& [el, count] : counter){
        if(count==0) continue; // we've used up the element
        // use element
        comb.push_back(el);
        count--;
        dfs(counter, n, comb);
        // backtrack and remove element
        comb.pop_back();
        count++;
    }
}

vector<vector<int>> permuteUnique(vector<int>& nums){
    int N = nums.size();
    res = {};
    unordered_map<int, int> counter;
    // get frequency count
    for(auto n : nums) counter[n]++;
    vector<int> comb;
    dfs(counter, N, comb);
    return res;
}
~~~

<details class="recall"><summary><small>Quick check</small>How many distinct orders does [A, A, B] have?</summary><p>Three. Divide 3! by 2! to account for the two identical A values.</p></details>
