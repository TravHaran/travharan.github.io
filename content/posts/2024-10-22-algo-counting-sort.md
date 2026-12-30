Algo Fundamentals — Counting keys instead of comparing them
Sorting
Rebuild a sequence from frequencies, then preserve the order of equal keys.

<p>counting sort is a non-comparative sorting algorithm ideal for sorting integers within a known, small range. Instead of comparing elements like comparison-based sorts (e.g., QuickSort or MergeSort), Counting Sort works by counting the occurrences of each unique element and then using that count to place elements in their correct position in the output array.</p>

<p><strong>The idea is simple</strong></p>

<ul>
<li>You count how many times each number appears.</li>
<li>Then, you use these counts to place the numbers in their correct sorted order in the output array.</li>
</ul>

<p>This is very efficient when the input values fall within a limited range.</p>

## How Counting Sort Works

<ul>
<li><strong>Determine the Range</strong> · Identify the minimum and maximum values in the input array. This step helps in creating a count array of the appropriate size.</li>
<li><strong>Create a Count Array</strong> · Create an array (count[]) where each index represents a number in the input range, and the value at each index is the frequency of that number.</li>
<li><strong>Count the Frequencies</strong> · Traverse through the input array, and for each element, increment its corresponding index in the count array.</li>
<li><strong>Place Elements in Output Array</strong> · Based on the count array, construct the output array by placing each element the number of times it appears.</li>
</ul>

<p><strong>Let’s see this with an example as follows</strong></p>

<figure class="note"><img src="/figures/40.webp" alt="Offset frequencies by the minimum, 1, and write out each key the indicated number of times." loading="lazy" decoding="async"><figcaption>Offset frequencies by the minimum, 1, and write out each key the indicated number of times.</figcaption></figure>

<p>So for the input array [4, 2, 2, 8, 3, 3, 1], we can extract our range of values by getting the max and min values, which in this case gives us a range of 1 to 8. Therefore we create a count array spanning the range of elements, and then linear scan through our input array and update the frequency of each unique element.</p>

<p>For the final step we will fill in our output sorted array by iterating through our count array, and with a nested loop at each iteration that places the element the number of times it appears.</p>

~~~cpp
void countingSort(vector<int>& nums){
    if (nums.empty()) return;
    // find range of input values
    int minVal = *std::min_element(nums.begin(), nums.end());
    int maxVal = *std::max_element(nums.begin(), nums.end());
    int range = maxVal - minVal + 1;
    // create the count array and store frequencies
    vector<int> count(range, 0);
    for(auto& n : nums) count[n-minVal]++;
    // place elements in original array
    int idx = 0;
    for(int i = 0; i < count.size(); i++){
        while(count[i] > 0){
            nums[idx++] = i+minVal;
            count[i]--;
        }
    }
}
~~~

<p>This version of Counting Sort is not stable because when we fill the output array, we place elements directly based on their frequencies without considering their original order in the input array. In a stable version, you would need to modify the process to ensure that elements with the same value appear in the same order they did in the input. Without this, the relative order of equal elements may be scrambled, making it unstable.</p>

## Steps to Make Counting Sort Stable

<ul>
<li><strong>Count Frequencies</strong> · First, we count the occurrences of each element, just as in the non-stable version.</li>
<li><strong>Compute Cumulative Counts</strong> · Instead of only storing the frequencies in the count[] array, we modify it to store the cumulative counts (i.e., the running total of the number of elements less than or equal to each value). After computing the cumulative counts, each index in the count[] array represents the position of the last occurrence of a value in the sorted array. This allows us to know where the last occurrence of each element should be placed in the output array, ensuring stable placement.</li>
<li><strong>Fill the Output Array in Reverse</strong> · To ensure stability, we traverse the input array from right to left. For each element, we place it in the correct position in the output array (based on the cumulative counts), and then decrement its count in the count[] array. Traversing in reverse preserves the relative order of elements.</li>
</ul>

~~~cpp
void countingSort(vector<int>& nums){
    if (nums.empty()) return;
    // find range of input values
    int minVal = *std::min_element(nums.begin(), nums.end());
    int maxVal = *std::max_element(nums.begin(), nums.end());
    int range = maxVal - minVal + 1;
    // create the count array and store frequencies
    vector<int> count(range, 0);
    for(auto& n : nums) count[n-minVal]++;
    // modify count array to store cumulative frequencies
    for(int i = 1; i < count.size(); i++)
        count[i] += count[i-1];
    // place elements in output array in reverse
    vector<int> output(nums.size());
    for(int i = int(nums.size())-1; i >= 0; i--){
        int n = nums[i]; // get element from unsorted array
        // get the position of output array
        int pos = count[n-minVal]-1;
        // place element in calculated position
        output[pos] = n;
        // decrement the count of this number
        count[nums[i]-minVal]--;
    }
    // copy output array back to input
    nums = output;
}
~~~

## Time Complexity

<ul>
<li><strong>Counting Frequencies</strong> · O(n) where n is the number of elements in the input array.</li>
<li><strong>Filling the Output Array</strong> · O(k) for copying elements to the output array.</li>
<li><strong>Total Time Complexity</strong> · O(n+k), where n is the number of elements and k is the range of the input values (i.e., max - min).</li>
</ul>

## Space Complexity

<ul>
<li><strong>Count Array</strong> · O(k) where k is the range of the input values.</li>
<li><strong>Output Array</strong> · O(n), where n is the number of elements.</li>
<li><strong>Total Space Complexity</strong> · O(n+k), where n is the input size and k is the range of values.</li>
</ul>

<p>Note that for non-stable counting sort the space complexity is just O(k) as the output array is only necessary to maintain stability.</p>

## Efficiency

<p>Counting Sort is efficient when the range k is not significantly larger than the number of elements n. If the range is much larger than the input size, Counting Sort can become inefficient due to the large size of the count array. Therefore, it works best when the input values are confined to a relatively small range.</p>

<details class="recall"><summary><small>Quick check</small>When would I avoid a count array?</summary><p>Two keys a billion apart can require a billion counters. The range matters as much as the number of items.</p></details>
