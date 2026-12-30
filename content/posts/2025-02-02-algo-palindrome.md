Algo Fundamentals — Longest palindromic substring
Dynamic programming
Trade repeated substring checks for expansion around odd and even centers.

<p>Palindrome problems can sometimes be solved with dynamic programming even though they don’t take the typical dp solution form.</p>

<p><strong>Consider the following problem</strong></p>

<p><strong>Q</strong> · Given a string S, return the length of the longest palindromic substring within S.</p>

<p>For starters let’s consider the subproblem within this, which is to check if a string is a palindrome.</p>

<p>This can be done by leveraging the symmetry of a palindrome with a two pointer approach. We can set a pointer to the first element in the string, and compare it with a pointer to the last element in a string, then shrinking our window and comparing elements. The code for this function would be as follows:</p>

~~~cpp
bool isPalindrome(string s){
    int l = 0;
    int r = int(s.size())-1;
    while(l < r){
        if(s[l]!=s[r]) return false;
        l++;
        r--;
    }
    return true;
}
~~~

<p>We can also check if a string is a palindrome by starting at the middle character of a string and working outwards. The important thing we need to handle in this case is if the string is even then we place the pointers in the two centre-most indices, and if it’s even then we can set both indices to the centre. The approach for this would be as follows:</p>

~~~cpp
bool isPalindrome(string s){
    int l = 0, r = int(s.size())-1;
    int mid = l + (r-l)/2;
    // place pointers in center
    if(s.size() % 2 == 0) l = mid, r = mid+1;
    else l = mid, r = mid;
    while(l >=0 && r < s.size()){
        if(s[l]!=s[r]) return false;
        l--, r++;
    }
    return true;
}
~~~

<p><strong>NOTE</strong> · this approach is important for coming up with the optimized approach to this problem</p>

## Brute Force

<p>Now going back to our original problem statement, we can deduce that the brute force solution is of O(n³) time complexity. Where it takes O(n²) time to go through all possible substrings, and O(n) times to check if each substring is a palindrome. This can be visualized as follows:</p>

<figure class="note"><img src="/figures/113.webp" alt="The brute-force trace tests candidate substrings for symmetry." loading="lazy" decoding="async"><figcaption>The brute-force trace tests candidate substrings for symmetry.</figcaption></figure>

<p><strong>The code for this approach would be as follows</strong></p>

~~~cpp
// Time: O(n^3), Space: O(n)
bool isPalindrome(string s){
    int l = 0, r = int(s.size())-1;
    int mid = l + (r-l)/2;
    // place pointers in center
    if(s.size() % 2 == 0) l = mid, r = mid+1;
    else l = mid, r = mid;
    while(l >=0 && r < s.size()){
        if(s[l]!=s[r]) return false;
        l--, r++;
    }
    return true;
}

string longestPalindrome(string s) {
    int maxPalindromeSize = 0;
    string res;
    for(int i = 0; i <s.size(); i++){
        for(int j = i; j < s.size(); j++){
            string sub = s.substr(i, j-i+1);
            if(isPalindrome(sub)){
                if(sub.size() >= maxPalindromeSize){
                    res = sub;
                    maxPalindromeSize = sub.size();
                }
            }
        }
    }
    return res;
}
~~~

## Optimized Approach

A palindrome stays a palindrome when I add equal characters to both ends. I can use that fact to avoid checking the whole interior again.

For example, once I have found “bab”, the substring “ababa” only needs a comparison between the two new a characters.

Choose each center once. Expand while the next two characters match, stopping at a mismatch or a string boundary.

An odd palindrome starts from a single character. An even one starts from a gap. There are 2n − 1 possible centers and each expansion costs at most O(n) time.

~~~cpp
// Time: O(n^2), Space: O(n)
string longestPalindrome(string s){
    int length = 0;
    string res;
    for(int i = 0; i < s.size(); i++){
        // odd length palindromes
        int l = i, r = i; // single middle element
        while(l >=0 && r < s.size() && s[l]==s[r]){
            if(r-l +1 > length){
                length = r-l +1;
                res = s.substr(l,r-l +1);
            }
            l--;
            r++;
        }
        // even length palindromes
        l = i, r = i+1; // two middle elements
        while(l >=0 && r < s.size() && s[l]==s[r]){
            if(r-l +1 > length){
                length = r-l +1;
                res = s.substr(l,r-l +1);
            }
            l--;
            r++;
        }
    }
    return res;
}
~~~

Expanding around centers costs O(n²) in the worst case. Manacher’s algorithm goes further by reusing palindrome radii inside a known matching interval, giving O(n) time.

<details class="recall"><summary><small>Quick check</small>Why check gaps between characters?</summary><p>The middle of “abba” lies between the two b characters. Single-character centers miss every even-length answer.</p></details>
