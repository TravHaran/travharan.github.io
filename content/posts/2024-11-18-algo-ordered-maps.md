Algo Fundamentals — Ordered sets and maps in C++
Trees
Choose between sorted keys and sorted key-value pairs.

## Keeping keys in order

<p>Sets and maps are common data structures implemented with BSTs. More specifically std::set and std::map in C++, are collections that store unique elements (in std::set) or key-value pairs (in std::map).</p>

<p>They are commonly implemented with self-balancing binary search trees (typically Red-Black Trees in C++). Here’s a breakdown:</p>

## 1. Binary Search Tree Foundation

<ul>
<li><strong>Set</strong> · Stores unique elements in sorted order.</li>
<li><strong>Map</strong> · Stores key-value pairs in sorted order by key, where each key is unique.</li>
<li>In both, operations like insertion, deletion, and lookup rely on the binary search tree structure, allowing efficient searches.</li>
</ul>

## 2. Key Operations and Complexity

<ul>
<li>The self-balancing property of Red-Black Trees ensures that these operations remain efficient.</li>
<li><strong>Time Complexity</strong> · Insertion, deletion, and search all operate in O(log n) time due to the tree’s balanced structure.</li>
<li><strong>Space Complexity</strong> · They generally require O(n) space to store n elements.</li>
</ul>

## 3. Set (std::set)

<ul>
<li>Stores each element once, maintaining sorted order.</li>
<li>Insertion and lookup are based on value comparison.</li>
<li>Useful for finding, inserting, or deleting elements while keeping everything sorted.</li>
</ul>

## 4. Map (std::map)

<ul>
<li>Each entry consists of a unique key and an associated value.</li>
<li>Insertion and lookup use the key for comparison, allowing retrieval of values by key in O(log n) time.</li>
<li>Supports functions like find (to locate a key), insert, and erase.</li>
</ul>

~~~cpp
set<int> keys{9, 3, 6};
auto it = keys.lower_bound(4);  // points to 6
map<int, string> names{{3, "A"}, {6, "B"}};
if (it != keys.end()) cout << names.at(*it); // B
~~~

A member lower_bound uses the tree directly. Accessing a missing map key with square brackets inserts a default value. Use find when lookup should leave the map untouched.

<details class="recall"><summary><small>Quick check</small>How do I find the first key at least 17?</summary><p>Call lower_bound(17) on the container and check against end() before reading the result.</p></details>
