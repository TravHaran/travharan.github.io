Algo Fundamentals — Hash maps, collisions and frequencies
Hashing
Follow a key to a bucket, build a frequency table and implement separate chaining.

<p>Hash maps (also known as hash tables) are a widely used data structure that provides a way to store key-value pairs for efficient data retrieval. They are designed to offer fast access, insertion, and deletion operations. Here’s a detailed breakdown of how hash maps work, their properties, and their common uses.</p>

## Basic Concepts

<p><strong>Key-Value Pairs</strong></p>

<ul>
<li>A hash map stores data in pairs consisting of a key and a value. The key is unique, and it is used to access the corresponding value.</li>
<li>For example, in a hash map representing a phone book, the key could be a person's name, and the value could be their phone number.</li>
</ul>

<p><strong>Hash Function</strong></p>

<ul>
<li>A hash function takes a key and computes an index (or hash code) in the underlying array where the value associated with that key will be stored.</li>
<li>The hash function is crucial for performance. It should distribute keys uniformly across the array to minimize collisions (when two keys hash to the same index).</li>
</ul>

<p><strong>Buckets</strong></p>

<ul>
<li>The underlying structure of a hash map is typically an array, where each index can point to a bucket (which can be a linked list, another array, or another data structure).</li>
<li>When a key is hashed, the resulting index points to a specific bucket in which the key-value pair is stored.</li>
</ul>

## Operations

<p><strong>Insertion</strong></p>

<ul>
<li>To insert a key-value pair, the hash map applies the hash function to the key to find the appropriate index. If there’s no collision, the pair is added directly. If there is a collision, the new key-value pair can be added to the corresponding bucket.</li>
</ul>

<p><strong>Lookup</strong></p>

<ul>
<li>To retrieve a value by its key, the hash map again applies the hash function to the key to find the index. If the key is present, the corresponding value is returned. If the key is not found, the operation returns a "not found" indication.</li>
</ul>

<p><strong>Deletion</strong></p>

<ul>
<li>To delete a key-value pair, the hash map finds the index using the hash function and removes the pair from the corresponding bucket.</li>
</ul>

## Performance

<p><strong>Average Case</strong></p>

<ul>
<li><strong>Insertion</strong> · O(1)</li>
<li><strong>Lookup</strong> · O(1)</li>
<li><strong>Deletion</strong> · O(1)</li>
</ul>

<p><strong>Worst Case</strong></p>

<ul>
<li>If many keys hash to the same index (high collision), performance can degrade to O(n) for these operations, where n is the number of elements. However, a well-designed hash function and dynamic resizing can mitigate this issue.</li>
</ul>

## Resizing

<ul>
<li>As the number of elements in a hash map grows, its performance can decline due to increased collisions. To handle this, hash maps typically resize (rehash) when a certain load factor is exceeded (e.g., the number of elements divided by the size of the array).</li>
<li>During resizing, the hash map creates a new larger array and rehashes all existing elements to new indices based on the new size.</li>
</ul>

## Pros

<ul>
<li><strong>Fast Access</strong> · Hash maps allow for average O(1) time complexity for insertions, deletions, and lookups.</li>
<li><strong>Flexible Key Types</strong> · You can use different data types as keys, provided that they can be hashed.</li>
<li><strong>Dynamic Size</strong> · Hash maps can dynamically resize to accommodate more elements.</li>
</ul>

## Cons

<ul>
<li><strong>Memory Overhead</strong> · Due to potential empty buckets and the need for resizing, hash maps may consume more memory compared to other data structures like arrays or linked lists.</li>
<li><strong>Collisions</strong> · Performance can degrade if many keys hash to the same index.</li>
<li><strong>Order</strong> · Hash maps do not maintain the order of elements (though some implementations, like map in C++, maintain the insertion order). If you want to maintain sorted order a tree map is a better datastructure.In c++ this is called map, it maintains the elements in a sorted order based on the keys. It is implemented as a balanced binary search tree (typically a Red-Black Tree). The time complexity for insertion, deletion, and lookup is O(log n) due to the tree structure.</li>
</ul>

## Common Uses

<ul>
<li><strong>Counting Frequencies</strong> · For instance, counting occurrences of elements in an array.</li>
<li><strong>Caching</strong> · Storing computed values to avoid recalculating them.</li>
<li><strong>Implementing Sets</strong> · Using keys to represent unique elements.</li>
</ul>

## Conclusion

<ul>
<li><strong>unordered_map</strong> · a Hash Map which allows fast access without guaranteed order. O(1)</li>
<li><strong>map</strong> · a Tree Map which maintains a sorted order of keys, with slightly slower access times. O(log n)</li>
</ul>

## Hash Usage

<p>A common usage of hash maps is to generate a frequency count of the elements in an array.</p>

A single pass is enough.

~~~cpp
unordered_map<int, int> getFrequencies(vector<int>& nums){
    unordered_map<int, int> counter;
    for(auto n : nums) counter[n]++;
    return counter;
}
~~~

A lookup takes expected O(1) time. The map uses O(u) space for u distinct keys.

## Hash Implementation

<small class="extension">Study extension</small>

## Implementing a bucket

Take keys 3 and 11 with eight buckets and an identity hash. Both land in bucket 3. I have to compare the original keys in that bucket before deciding whether to increment a count.

~~~cpp
class Counts {
    array<vector<pair<int, int>>, 8> buckets;
public:
    int add(int key) {
        auto& bucket = buckets[unsigned(key) % buckets.size()];
        for (auto& [k, count] : bucket)
            if (k == key) return ++count;
        bucket.push_back({key, 1});
        return 1;
    }
};
~~~

After adding 3, 11, 3 the bucket holds (3, 2) and (11, 1). This tiny table has fixed capacity in buckets. A growing table would redistribute the entries when the load factor gets too high.

<details class="recall"><summary><small>Quick check</small>Why can a lookup take linear time?</summary><p>All keys can land in the same bucket. A chained implementation may have to inspect every entry.</p></details>
