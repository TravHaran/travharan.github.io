Algo Fundamentals — Radix sort and bucket sort
Sorting
Compare stable digit passes with grouping values into intervals.

<small class="extension">Study extension</small>

## Radix sort

Take [31, 12, 21, 13]. First sort on the units digit, preserving ties. On the tens pass, 12 must still precede 13.

<div class="data-table" tabindex="0"><table><tr><th>Pass</th><th>Order</th></tr><tr><td>Input</td><td>31, 12, 21, 13</td></tr><tr><td>Ones</td><td>31, 21, 12, 13</td></tr><tr><td>Tens</td><td>12, 13, 21, 31</td></tr></table></div>

~~~cpp
void radixSort(vector<unsigned>& a) {
    if (a.empty()) return;
    unsigned high = *max_element(a.begin(), a.end());
    for (unsigned place = 1; high / place > 0;) {
        array<vector<unsigned>, 10> bins;
        for (auto x : a) bins[(x / place) % 10].push_back(x);
        size_t i = 0;
        for (auto& bin : bins)
            for (auto x : bin) a[i++] = x;
        if (place > high / 10) break;
        place *= 10;
    }
}
~~~

Appending in encounter order makes each pass stable. With d digits and b bins the cost is O(d(n + b)) time and O(n + b) space.

## Bucket Sort

For values in [0, 1), put 0.17 in the first quarter, 0.28 in the second, and 0.91 and 0.82 in the fourth. Each bucket covers a disjoint interval. Sort each locally, then concatenate in bucket order.

~~~cpp
void bucketSort(vector<double>& a) {
    vector<vector<double>> bins(a.size());
    for (double x : a) {
        if (!(x >= 0 && x < 1)) throw invalid_argument("Outside [0,1)");
        size_t index = min(size_t(x * a.size()), a.size() - 1);
        bins[index].push_back(x);
    }
    size_t i = 0;
    for (auto& bin : bins) {
        sort(bin.begin(), bin.end());
        for (double x : bin) a[i++] = x;
    }
}
~~~

For independent uniform samples and n bins, expected work is linear. If all keys fall into one bin, the local comparison sort can take O(n log n).

<details class="recall"><summary><small>Quick check</small>Why must each least-significant-digit pass be stable?</summary><p>Equal higher digits must preserve the ordering already established on lower digits.</p></details>
