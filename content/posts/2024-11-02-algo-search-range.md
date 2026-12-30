Algo Fundamentals — Searching an answer space
Binary search
Find a hidden number using a comparison function instead of an array.

Imagine a guessing game. I’m given an inclusive interval of nonnegative integers and a function that tells me whether a guess is too high, too low or correct.

Let the hidden value be 10. Starting with [1, 16], I guess 8, then 12, then 10. There is no need to store sixteen values in an array.

## Steps

<p><strong>Initialize low and high</strong></p>

<ul>
<li>Instead of setting low to 0 and high to n-1, where n is the size of the array, set them to the start and end of your desired range.</li>
</ul>

Return the matching value. If the bounds cross first, return −1.

<p><strong>Custom Search Helper Function</strong></p>

<ul>
<li>We will use a custom function that will help us locate the value 10.</li>
</ul>

## Implementation

~~~cpp
int isCorrect(int n);
int binarySearchRange(int low, int high){
    while(low <= high){
        int mid = low + (high - low)/2;
        if(isCorrect(mid) > 0)
            high = mid-1; // search left
        else if(isCorrect(mid) < 0)
            low = mid+1; // search right
        else // target found
            return mid;
    }
    return -1;
}

int isCorrect(int n){
    if(n > 10) return 1; // too big
    else if(n < 10) return -1; // too small
    else return 0; // correct value
}
~~~

<p>Note that the helper function is a black box here, and can be used with custom logic to fit the application of the problem we’re trying to solve with binary search. So this approach can be used as a template.</p>

<details class="recall"><summary><small>Quick check</small>What must the comparison tell me?</summary><p>It must consistently rule out one side. An arbitrary yes or no test with no monotonicity cannot do that.</p></details>
