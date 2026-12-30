Algo Fundamentals — A stack of unanswered questions
Arrays
Find the next greater value for every index in one pass.

<small class="extension">Study extension</small>

Given [2, 1, 2, 4, 3], what is the first strictly larger value to the right of each position? Scanning a suffix per element can take O(n²). Instead I keep the indices whose answers I still owe.

## What stays on the stack?

The values decrease or stay equal from bottom to top. When 4 arrives, both 2s are still waiting. Neither has seen a larger value earlier, or it would already be gone.

<div class="data-table" tabindex="0"><table><tr><th>Read</th><th>Values waiting</th><th>New answers by index</th></tr><tr><td>2</td><td>2</td><td>—</td></tr><tr><td>1</td><td>2, 1</td><td>—</td></tr><tr><td>2</td><td>2, 2</td><td>1 → 2</td></tr><tr><td>4</td><td>4</td><td>2 → 4, 0 → 4</td></tr><tr><td>3</td><td>4, 3</td><td>—</td></tr></table></div>

~~~cpp
vector<int> nextGreater(const vector<int>& a) {
    vector<int> pending, answer(a.size(), -1);
    for (int i = 0; i < int(a.size()); ++i) {
        while (!pending.empty() && a[pending.back()] < a[i]) {
            answer[pending.back()] = a[i];
            pending.pop_back();
        }
        pending.push_back(i);
    }
    return answer;
}
~~~

The result is [4, 2, 4, −1, −1]. Here −1 means there is no larger value. Use indices or an optional result when −1 itself is a valid answer. Each index goes in once and comes out at most once. The nested loop costs O(n) total time and the stack can hold O(n) indices.

<details class="recall"><summary><small>Quick check</small>What changes if equal values also count?</summary><p>Pop on ≤ instead of &lt;. The stack then holds strictly decreasing values.</p></details>
