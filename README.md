# PROJECT VICE 2026 – MISSION 02
## Longest Substring Without Repeating Characters

### 1. Problem Statement

Given a string, find the length of the longest substring that contains no repeating characters.

A substring is a continuous sequence of characters within a string.

### 2. Programming Language

Python 3.12.4

### 3. Approach – Sliding Window Technique

I have used the Sliding Window technique to solve this problem efficiently.

The main idea is to maintain a window containing only unique characters while traversing the string.

Two pointers are used:

- **Left:** Represents the starting position of the window.
- **Right:** Represents the ending position of the window.

A set is used to keep track of the characters currently present in the window.

**Steps followed:**

1. Initialise two pointers, left and right, at the beginning of the string.
2. Traverse the string using the right pointer.
3. Check whether the current character is already present in the set.
4. If a duplicate is found, remove characters from the left side until the duplicate is removed.
5. Add the current character to the set.
6. Calculate the current window length.
7. Update the maximum length whenever a longer valid substring is found.
8. Return the maximum length and the corresponding substring.

### 4. Time and Space Complexity

**Time Complexity: O(n)**

Each character is added to and removed from the set at most once. Therefore, the algorithm takes linear time.

**Space Complexity: O(min(n, k))**

The set stores only unique characters in the current window, where n is the string length and k is the number of possible distinct characters.

### 5. Test Cases and Results

| Input | Longest Substring | Expected Output |
|---|---|---|
| abcabcbb | abc | 3 |
| bbbbb | b | 1 |
| pwwkew | wke | 3 |
| abcd | abcd | 4 |
| aab | ab | 2 |
| dvdf | vdf | 3 |
| Empty string | Empty | 0 |

All seven test cases were executed and produced the expected results.

### 6. Conclusion

This problem helped me understand how the Sliding Window technique can be used to solve string-related problems efficiently.

By using two pointers and a set, I was able to avoid unnecessary repeated checks and achieve O(n) time complexity.