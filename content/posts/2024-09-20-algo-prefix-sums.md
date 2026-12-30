Algo Fundamentals — Answering range sums in constant time
Arrays
Precompute running totals and use one subtraction per query.

A prefix starts at index zero. If I know the total through each index, I can reuse those totals across queries.

<p>So the idea here is that given an array, compute the prefix sum at each index. Let’s explore this with an example:</p>

<figure class="note"><img src="/figures/7.webp" alt="The running totals for [2, −1, 3, −3, 4] are [2, 1, 4, 1, 5]." loading="lazy" decoding="async"><figcaption>The running totals for [2, −1, 3, −3, 4] are [2, 1, 4, 1, 5].</figcaption></figure>

<p>As we can see from the above example we can simply compute the running sum starting from the first index, giving us the prefix sum value at each index which we can use for our prefix sum array.</p>

<p>The prefix sum is extremely useful for eliminating repeated work for certain problems such as the following:</p>

<p>Given an array of values, design a data structure that can query the sum of elements between indices left and right inclusive where left &lt;= right.</p>

The right prefix includes everything from index zero through right. To keep the value at left, subtract only the prefix ending at left − 1.

For the example, sumRange(1, 3) = prefix[3] − prefix[0] = 1 − 2 = −1. If the range starts at 0, subtract zero. Building the table takes O(n) time and space. Each inclusive query then costs O(1).

~~~cpp
class NumArray {
public:
    vector<int> prefix;
    NumArray(vector<int>& nums) {
        int sum = 0;
        prefix = vector<int>(nums.size());
        for(int i = 0; i < nums.size(); i++){
            sum += nums[i];
            prefix[i] = sum;
        }
    }

    int sumRange(int left, int right) {
        int sum_to_left = (left==0)? 0 : prefix[left-1];
        int sum_to_right = prefix[right];
        return sum_to_right-sum_to_left;
    }
};
~~~

<details class="recall"><summary><small>Quick check</small>Which prefix do I subtract for [2, 4]?</summary><p>Subtract the prefix through index 1 from the prefix through index 4. With inclusive prefixes the left boundary itself belongs in the answer.</p></details>
