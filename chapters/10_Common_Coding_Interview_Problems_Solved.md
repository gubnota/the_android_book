# 10 Common Coding Interview Problems - Solved!

Welcome to this course! This chapter is designed to equip you with the knowledge and techniques needed to tackle some of the most popular coding interview problems. We will delve into 10 carefully chosen problems that cover various algorithms and data structures, enhancing your problem-solving skills and preparing you for your next technical interview. For each problem, we'll explore different approaches, analyze their complexities, and highlight key theoretical concepts.

---

## 1. Valid Anagrams

**Problem Description:** Given two strings, `s1` and `s2`, determine if they are anagrams of each other. Two strings are anagrams if they are made of the same characters with the same frequency, but possibly in a different order. For example, "danger" and "garden" are anagrams.

### Solution 1: Frequency Counting with Hash Tables

The core idea is that if two strings are anagrams, they must have identical character counts. We can compute the frequency of each character in both strings and then compare these frequency maps.

*   **Approach:**
    1.  First, check if both strings have the same length. If not, they cannot be anagrams.
    2.  Create two frequency maps (hash tables/dictionaries), one for `s1` and one for `s2`.
    3.  Populate `freq1` by iterating through `s1`: for each character, increment its count. If the character is new, initialize its count to 1.
    4.  Populate `freq2` similarly for `s2`.
    5.  Compare `freq1` and `freq2`. If they are identical (same keys with same values), the strings are anagrams.

*   **Data Structure:** A hash table (like a dictionary in Python or a HashMap in Java) is ideal for storing character frequencies, especially when the character set is large (e.g., Unicode characters). This allows for efficient O(1) average time complexity for insertions and lookups.

*   **Example:**
    *   `s1 = "listen"`
    *   `s2 = "silent"`
    *   `freq1` for "listen": `{'l':1, 'i':1, 's':1, 't':1, 'e':1, 'n':1}`
    *   `freq2` for "silent": `{'s':1, 'i':1, 'l':1, 'e':1, 'n':1, 't':1}`
    *   These frequency maps are identical, so "listen" and "silent" are anagrams.

*   **Python Optimization:** Python's `collections` module provides a `Counter` class that directly builds a frequency map from an iterable. You can then compare two `Counter` objects directly using the equality operator.
    ```python
    from collections import Counter

    def is_anagram_optimized(s1: str, s2: str) -> bool:
        return Counter(s1) == Counter(s2)
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N), where N is the length of the strings. We traverse each string once to build the frequency maps, and then iterate through the map keys (at most 26 for lowercase English, or more for Unicode, but still bounded by string length in worst case) to compare. Hash table operations (insertion, lookup) are O(1) on average.
    *   **Space Complexity:** O(N) in the worst case, as the hash table could store up to N distinct characters (e.g., if all characters are unique). More practically, it's O(Alphabet_Size), which is constant for a fixed alphabet (e.g., O(26) for lowercase English letters).

### Solution 2: Sorting

A simpler approach leverages the property that anagrams, when sorted lexicographically, will produce identical strings.

*   **Approach:**
    1.  Sort the characters of `s1`.
    2.  Sort the characters of `s2`.
    3.  Compare the two sorted strings. If they are identical, the original strings are anagrams.

*   **Implementation Details (Python):**
    ```python
    def is_anagram_sorted(s1: str, s2: str) -> bool:
        return sorted(s1) == sorted(s2)
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N log N), primarily dominated by the sorting operation (where N is the length of the string). We perform sorting twice.
    *   **Space Complexity:** O(N), as sorting usually requires auxiliary space to store the sorted copy of the string (depending on the sorting algorithm implementation).

---

## 2. First and Last Position in Sorted Array

**Problem Description:** Given a sorted array of integers `nums` and an integer `target`, find the starting and ending index of `target` in the array. If `target` is not found, return `[-1, -1]`.

### Solution 1: Linear Search

Since the array is sorted, all occurrences of the same value will be adjacent. We can leverage this property.

*   **Approach:**
    1.  Iterate through the array from the beginning to find the *first* occurrence of `target`. Store its index as `start_idx`.
    2.  If `target` is not found after iterating the entire array, return `[-1, -1]`.
    3.  Once `start_idx` is found, continue iterating from `start_idx + 1` to find the *last* occurrence. The `end_idx` will be the last position where `nums[i] == target`.
    4.  Return `[start_idx, end_idx]`. Note that if there's only one occurrence, `start_idx` and `end_idx` will be the same.

*   **Implementation Details:**
    ```python
    def find_range_linear(nums: list[int], target: int) -> list[int]:
        start_idx = -1
        n = len(nums)

        # Find first occurrence
        for i in range(n):
            if nums[i] == target:
                start_idx = i
                break
        
        if start_idx == -1:
            return [-1, -1]
        
        # Find last occurrence
        end_idx = start_idx
        while end_idx + 1 < n and nums[end_idx + 1] == target:
            end_idx += 1
            
        return [start_idx, end_idx]
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N), where N is the number of elements in the array. In the worst case (e.g., `target` is not present, or all elements are `target`), we traverse the entire array.
    *   **Space Complexity:** O(1), as we only use a few constant extra variables.

### Solution 2: Binary Search (Optimal)

Given that the array is sorted, binary search is a natural choice. We can adapt binary search to find the *first* and *last* occurrences efficiently.

*   **Approach:**
    We will implement two helper functions using binary search: `find_first_occurrence` and `find_last_occurrence`.

    *   **`find_first_occurrence(nums, target)`:**
        *   Perform standard binary search.
        *   If `nums[mid] == target`: This *could* be the first occurrence. Store `mid` as a potential answer and try to find an *earlier* one by searching in the left half (`right = mid - 1`).
        *   If `nums[mid] < target`: The first occurrence (if any) must be in the right half (`left = mid + 1`).
        *   If `nums[mid] > target`: The first occurrence (if any) must be in the left half (`right = mid - 1`).

    *   **`find_last_occurrence(nums, target)`:**
        *   Perform standard binary search.
        *   If `nums[mid] == target`: This *could* be the last occurrence. Store `mid` as a potential answer and try to find a *later* one by searching in the right half (`left = mid + 1`).
        *   If `nums[mid] < target`: The last occurrence (if any) must be in the right half (`left = mid + 1`).
        *   If `nums[mid] > target`: The last occurrence (if any) must be in the left half (`right = mid - 1`).

    *   **Main Function:**
        1.  Call `find_first_occurrence`.
        2.  Call `find_last_occurrence`.
        3.  Return the results as a list.

*   **Implementation Details:**
    ```python
    def find_first_occurrence(nums: list[int], target: int) -> int:
        idx = -1
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                idx = mid  # Potential first occurrence
                right = mid - 1 # Try to find an earlier one
            elif nums[mid] < target:
                left = mid + 1
            else: # nums[mid] > target
                right = mid - 1
        return idx

    def find_last_occurrence(nums: list[int], target: int) -> int:
        idx = -1
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                idx = mid   # Potential last occurrence
                left = mid + 1  # Try to find a later one
            elif nums[mid] < target:
                left = mid + 1
            else: # nums[mid] > target
                right = mid - 1
        return idx

    def search_range(nums: list[int], target: int) -> list[int]:
        if not nums:
            return [-1, -1]

        start = find_first_occurrence(nums, target)
        if start == -1: # Target not found at all
            return [-1, -1]
        
        end = find_last_occurrence(nums, target)
        return [start, end]
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** O(log N). Each binary search operation reduces the search space by half, taking O(log N) time. Since we perform two binary searches, the total time complexity remains O(log N).
    *   **Space Complexity:** O(1), as we use only a few constant extra variables.

*   **Importance:** Binary search is a fundamental algorithm for sorted data and is frequently tested. Mastering its variations (finding first/last occurrence, peak element, etc.) is crucial.

---

## 3. Kth Largest Element

**Problem Description:** Given an unsorted array of integers `nums` and an integer `k`, find the `k`-th largest element in the array. This is the `k`-th largest element in sorted order, not the `k`-th distinct element.

### Solution 1: Repeated Maximum Removal (Brute Force)

A straightforward, but inefficient, approach is to repeatedly find and remove the maximum element from the array.

*   **Approach:**
    1.  Repeat `k-1` times:
        *   Find the maximum element in the current array.
        *   Remove that maximum element.
    2.  After `k-1` removals, the maximum element remaining in the array will be the `k`-th largest element of the original array.

*   **Complexity Analysis:**
    *   **Time Complexity:** O(K * N). Finding the maximum element in an unsorted array takes O(N) time. Removing an element from an array can also take O(N) time in the worst case (if elements need to be shifted). Since this process is repeated `K-1` times, the total time complexity is roughly O(K * N).
    *   **Space Complexity:** O(1) (if modification in-place) or O(N) (if creating new arrays for removal).

### Solution 2: Sorting

Sorting the array allows us to directly access the `k`-th largest element.

*   **Approach:**
    1.  Sort the given array `nums` in ascending order.
    2.  The `k`-th largest element will be at index `len(nums) - k`.

*   **Implementation Details (Python):**
    ```python
    def find_kth_largest_sorted(nums: list[int], k: int) -> int:
        nums.sort() # Sorts in-place
        return nums[len(nums) - k]
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N log N), dominated by the sorting algorithm (where N is the number of elements).
    *   **Space Complexity:** O(log N) or O(N) depending on the sort implementation (e.g., Timsort in Python uses O(N) in worst-case for auxiliary space).

### Solution 3: Priority Queue (Heap) - Optimal

A priority queue (or heap) is an excellent data structure for problems involving finding the Kth largest/smallest elements efficiently.

*   **Approach:**
    1.  Build a max-heap (if using a language with a default max-heap) from all elements of the array. Building a heap takes O(N) time.
    2.  Extract the maximum element `k-1` times. Each extraction (pop) from a heap takes O(log N) time and maintains the heap property.
    3.  After `k-1` extractions, the element at the top of the heap is the `k`-th largest element. Extract it.

*   **Python `heapq` module:** Python's `heapq` module implements a min-heap. To simulate a max-heap, we can store elements as their negative values.
    *   Convert all elements in `nums` to their negatives: `[-x for x in nums]`.
    *   Use `heapq.heapify()` to convert this list into a min-heap. Now the smallest (most negative) element will be at the root, effectively the largest positive original value.
    *   Perform `k-1` `heapq.heappop()` operations.
    *   The `k`-th largest element will be the result of the next `heapq.heappop()`, remember to negate it back to get the original value.

*   **Implementation Details (Python):**
    ```python
    import heapq

    def find_kth_largest_heap(nums: list[int], k: int) -> int:
        # Create a min-heap of negative numbers to simulate a max-heap
        max_heap = [-num for num in nums]
        heapq.heapify(max_heap) # O(N)

        # Pop k-1 largest elements (most negative)
        for _ in range(k - 1):
            heapq.heappop(max_heap) # O(log N)

        # The next element popped is the k-th largest
        return -heapq.heappop(max_heap)
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N + K log N). O(N) to build the heap, and O(K log N) for `K` pop operations. Since `K` cannot exceed `N`, this simplifies to O(N log N) in the worst case (when `K` is close to `N`) but can be closer to O(N) when `K` is small.
    *   **Space Complexity:** O(N) to store the heap.

---

## 4. Symmetric Tree

**Problem Description:** Given a binary tree, determine if it is symmetric (i.e., a mirror image of itself). This means its left and right subtrees must be mirror images of each other.

### Solution: Recursive Depth-First Search (DFS)

The problem lends itself naturally to a recursive solution using Depth-First Search (DFS). The core idea is to check if two subtrees are mirrors of each other.

*   **Core Idea:** A tree is symmetric if:
    1.  Its root's left child's value matches its root's right child's value.
    2.  The left subtree of the left child is a mirror of the right subtree of the right child.
    3.  The right subtree of the left child is a mirror of the left subtree of the right child.

*   **Recursive Function `is_mirror(node1, node2)`:**
    This helper function checks if `node1` and `node2` are mirrors of each other.

    *   **Base Cases:**
        *   If both `node1` and `node2` are `None` (empty), they are symmetric. Return `True`.
        *   If one of them is `None` but the other is not, they are not symmetric. Return `False`.
        *   If both exist but their values (`node1.val` and `node2.val`) are different, they are not symmetric. Return `False`.

    *   **Recursive Step:**
        If the base cases don't return `False`, it means `node1` and `node2` both exist and have the same value. Now, recursively check their children for mirror symmetry:
        `return is_mirror(node1.left, node2.right) AND is_mirror(node1.right, node2.left)`

*   **Main Function `is_symmetric(root)`:**
    1.  If the `root` is `None` (empty tree), it is considered symmetric. Return `True`.
    2.  Otherwise, call the `is_mirror` helper function on the root's immediate children: `is_mirror(root.left, root.right)`.

*   **Example Walkthrough:**
    Consider a tree `[1, 2, 2, 3, 4, 4, 3]`.
    *   `is_symmetric(root)` calls `is_mirror(root.left, root.right)`.
    *   `node1` is `root.left` (value 2), `node2` is `root.right` (value 2).
    *   They are not `None` and have same value (2).
    *   Recursively call: `is_mirror(node1.left, node2.right)` (i.e., `is_mirror(3, 3)`) AND `is_mirror(node1.right, node2.left)` (i.e., `is_mirror(4, 4)`).
    *   Both `is_mirror(3,3)` and `is_mirror(4,4)` will recursively evaluate to `True`.
    *   Therefore, the initial call `is_symmetric(root)` returns `True`.

*   **Implementation Details:**
    ```python
    # Definition for a binary tree node.
    class TreeNode:
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right

    def is_symmetric(root: TreeNode) -> bool:
        if not root:
            return True # An empty tree is symmetric

        def is_mirror(node1: TreeNode, node2: TreeNode) -> bool:
            # Base Case 1: Both nodes are None (empty), symmetric
            if not node1 and not node2:
                return True
            # Base Case 2: One node is None, the other is not, not symmetric
            if not node1 or not node2:
                return False
            # Base Case 3: Both exist but have different values, not symmetric
            if node1.val != node2.val:
                return False

            # Recursive Step: Check if outer children are mirrors AND inner children are mirrors
            return is_mirror(node1.left, node2.right) and \
                   is_mirror(node1.right, node2.left)

        return is_mirror(root.left, root.right)
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N), where N is the number of nodes in the tree. Each node is visited exactly once during the DFS traversal.
    *   **Space Complexity:** O(H), where H is the height of the tree. This is due to the recursion call stack. In the worst case (a skewed tree), H can be N, leading to O(N) space. For a balanced tree, H is O(log N), leading to O(log N) space.

*   **Importance:** This problem is a classic example of applying recursion and DFS to tree problems. Understanding how to break down tree problems into smaller, similar subproblems is crucial.

---

## 5. Generate Parentheses

**Problem Description:** Given an integer `n`, generate all valid combinations of `n` pairs of parentheses. A valid combination must ensure every opening parenthesis has a corresponding closing parenthesis, and no closing parenthesis appears without an unused opening parenthesis before it.

### Validity Check for Parentheses

Before generating, it's useful to understand how to check if a parenthesis string is valid. We can use a simple counter (`diff`) representing `(open_count - close_count)`.
*   Initialize `diff = 0`.
*   Iterate through the string:
    *   If `(`: `diff++`.
    *   If `)`: `diff--`.
    *   If `diff` ever becomes negative, the string is invalid (closing parenthesis without an open one).
*   After iterating, if `diff != 0`, the string is invalid (unclosed opening parentheses).
*   If `diff == 0` and never went negative, the string is valid.

### Solution: Backtracking

This problem is a classic application of the backtracking algorithm. We build the string character by character, exploring all possibilities, but "backtrack" (undo the last choice) if a path leads to an invalid state.

*   **Approach:**
    We'll use a recursive helper function that tracks:
    *   `open_count`: Number of opening parentheses currently added.
    *   `close_count`: Number of closing parentheses currently added.
    *   `current_combo`: The string built so far.
    *   `result_list`: List to store valid combinations.
    *   `n`: The total number of pairs required.

*   **Recursive `backtrack` Function Logic:**

    1.  **Base Case:** If `len(current_combo) == 2 * n` (we've placed all `2n` parentheses):
        *   If `open_count == close_count` (which implies `diff == 0`), `current_combo` is valid. Add it to `result_list`.
        *   Return.

    2.  **Recursive Steps (Choices):**

        *   **Choice 1: Add an opening parenthesis `(`:**
            *   **Condition:** Only if `open_count < n` (we haven't used all `n` opening parentheses yet).
            *   Add `(` to `current_combo`.
            *   Recursively call `backtrack(open_count + 1, close_count, current_combo + '(', result_list, n)`.
            *   *(No explicit "undo" needed with string concatenation/passing new strings, but conceptually, if building with mutable structures, one would append and then pop/remove.)*

        *   **Choice 2: Add a closing parenthesis `)`:**
            *   **Condition:** Only if `close_count < open_count` (we can only add a closing parenthesis if there's an unmatched opening one). This ensures `diff` never becomes negative.
            *   Add `)` to `current_combo`.
            *   Recursively call `backtrack(open_count, close_count + 1, current_combo + ')', result_list, n)`.

*   **Main Function:**
    1.  Initialize an empty `result_list`.
    2.  Call `backtrack(0, 0, "", result_list, n)`.
    3.  Return `result_list`.

*   **Example (n=3):**
    The recursion tree shows paths, some pruned early due to invalid conditions (e.g., `))` immediately). Only paths ending with `open_count == close_count == n` are valid.
    `""`
    `(` (open=1, close=0)
    `((` (open=2, close=0)
    `(((` (open=3, close=0)
    `((()` (open=3, close=1)
    `((())` (open=3, close=2)
    `((()))` (open=3, close=3) -> Valid! Add "((()))"

    Backtrack from `((())` to `((()`
    `(()))` (open=2, close=2) -> This path is invalid earlier, `close_count` cannot exceed `open_count`

*   **Implementation Details:**
    ```python
    def generate_parenthesis(n: int) -> list[str]:
        result = []

        def backtrack(open_count: int, close_count: int, current_combo: str):
            # Base Case: If we have placed all 2*n parentheses
            if len(current_combo) == 2 * n:
                result.append(current_combo)
                return

            # Choice 1: Add an opening parenthesis
            # Condition: We haven't used all 'n' opening parentheses yet
            if open_count < n:
                backtrack(open_count + 1, close_count, current_combo + "(")

            # Choice 2: Add a closing parenthesis
            # Condition: We can only add a closing parenthesis if there's an unmatched opening one
            if close_count < open_count:
                backtrack(open_count, close_count + 1, current_combo + ")")

        backtrack(0, 0, "")
        return result
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** The number of valid parenthesis sequences is given by the `n`-th Catalan number, C_n = (1 / (n+1)) * (2n choose n). Each sequence has length `2n`. So, the complexity is roughly O(C_n * 2n). The upper bound for C_n is approximately 4^n / (n^(3/2) * sqrt(pi)). Therefore, a loose upper bound is O(N * 4^N).
    *   **Space Complexity:** O(N * C_n) for storing all the valid combinations, and O(N) for the recursion stack depth (max length of `current_combo`).

*   **Importance:** Backtracking is a powerful technique for problems that involve exploring all possible combinations or permutations under certain constraints. It is fundamental for solving many combinatorial problems.

---

## 6. Gas Station

**Problem Description:** Given two arrays, `gas` and `cost`, representing the amount of gas at station `i` and the cost to travel from station `i` to `i+1` (circularly). Find the index of the starting gas station from which you can complete a full circular tour without running out of gas. If no such station exists, return -1. The answer is guaranteed to be unique if it exists.

### Solution 1: Brute Force Simulation

The most straightforward approach is to simulate the journey from each possible starting station.

*   **Approach:**
    1.  For each station `i` from `0` to `n-1`:
        *   Assume `i` is the starting station.
        *   Initialize `current_gas = 0`.
        *   Start a simulated journey, moving through `n` stations in a circular manner (using modulo operator `(current_station + 1) % n`).
        *   At each station `j`:
            *   Add `gas[j]` to `current_gas`.
            *   Subtract `cost[j]` from `current_gas`.
            *   If `current_gas` ever drops below zero, this starting station `i` is invalid. Break the inner simulation and move to the next starting station candidate.
        *   If the simulation completes `n` steps without `current_gas` dropping below zero, then `i` is a valid starting station. Return `i`.
    2.  If no valid starting station is found after trying all `n` possibilities, return `-1`.

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N^2). We iterate through `N` potential starting stations. For each station, we simulate a full `N`-station journey.
    *   **Space Complexity:** O(1), as we only use a few constant variables.

### Solution 2: Optimized Greedy (Single Pass) - Optimal

This problem has a clever greedy solution that can find the answer in a single pass.

*   **Key Insight:**
    1.  If the total gas available across all stations (`sum(gas)`) is less than the total cost to travel all segments (`sum(cost)`), then it's impossible to complete any circular tour. Return -1. This is a necessary condition.
    2.  If we start at station `S` and run out of gas at station `I` (where `I` is reached after `S`), then no station between `S` (inclusive) and `I` (inclusive) can be a valid starting point. The *next* potential starting point must be `I + 1`. This is because if starting at `S` (which had some gas surplus before `I`) failed, starting at any `S'` (between `S` and `I`) would have even less gas when reaching `I`, thus failing earlier or at `I`.

*   **Approach:**
    1.  Calculate `total_gas_diff = sum(gas[i] - cost[i] for i in range(n))`. If `total_gas_diff < 0`, return -1.
    2.  Initialize `current_tank = 0` (gas in tank) and `start_station_idx = 0`.
    3.  Iterate `i` from `0` to `n-1`:
        *   `current_tank += gas[i] - cost[i]`
        *   If `current_tank < 0`:
            *   This means we ran out of gas trying to reach station `i+1` (from station `i`).
            *   So, station `i` (and all stations before it back to `start_station_idx`) cannot be the starting point.
            *   Set `start_station_idx = i + 1` (the next potential starting point).
            *   Reset `current_tank = 0` (as we are conceptually starting fresh from `i+1`).
    4.  After the loop, `start_station_idx` will be the unique valid starting station. (The initial `total_gas_diff` check ensures `start_station_idx` will always be a valid index if one exists).

*   **Implementation Details:**
    ```python
    def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
        n = len(gas)
        total_gas_diff = 0
        current_tank = 0
        start_station_idx = 0

        for i in range(n):
            total_gas_diff += gas[i] - cost[i]
            current_tank += gas[i] - cost[i]

            # If current_tank becomes negative, it means we can't reach station i+1
            # from our current start_station_idx.
            # So, we reset and try starting from the next station (i+1).
            if current_tank < 0:
                current_tank = 0
                start_station_idx = i + 1
        
        # If total_gas_diff is negative, it's impossible to complete the circuit.
        # Otherwise, the accumulated start_station_idx is the answer.
        if total_gas_diff < 0:
            return -1
        else:
            return start_station_idx
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N), as we iterate through the stations only once.
    *   **Space Complexity:** O(1), as we use only a few constant extra variables.

---

## 7. Kth Permutation

**Problem Description:** Given `n` (a number of elements from 1 to `n`) and `k` (the `k`-th permutation), find the `k`-th lexicographically ordered permutation of the numbers from 1 to `n`. For example, with `n=3` and `k=3`, the permutations are "123", "132", "213", "231", "312", "321". The 3rd one is "213".

### Solution 1: Brute Force (Generate All Permutations)

The simplest, but highly inefficient, approach is to generate all permutations and then pick the `k`-th one.

*   **Approach:**
    1.  Generate all `n!` permutations of numbers from 1 to `n`.
    2.  Sort these permutations lexicographically.
    3.  Return the permutation at index `k-1` (since permutations are typically 0-indexed in lists).

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N * N!). Generating `N!` permutations of length `N` takes factorial time. For example, `itertools.permutations` in Python generates them, and converting each to a string or list for storage contributes to this.
    *   **Space Complexity:** O(N * N!) to store all generated permutations. This rapidly becomes prohibitive for even small `N` (e.g., 10! is 3.6 million).

### Solution 2: Mathematical Approach (Factoradic Number System) - Optimal

This problem can be solved efficiently by leveraging the concept of factorials to determine which digit goes into each position of the permutation.

*   **Key Idea:**
    The numbers 1 to `N` can form `N!` permutations.
    *   The first `(N-1)!` permutations will start with the smallest available digit.
    *   The next `(N-1)!` permutations will start with the second smallest available digit, and so on.
    *   We can determine which block (and thus which starting digit) the `k`-th permutation falls into by dividing `k` by `(N-1)!`. We then update `k` using modulo and repeat the process for the remaining digits.

*   **Approach:**
    1.  Adjust `k` to be 0-indexed: `k = k - 1`.
    2.  Create a list of available digits: `digits = [1, 2, ..., n]`.
    3.  Pre-calculate factorials up to `(n-1)!`. Store `fact[i]` as `i!`.
    4.  Initialize an empty list `result` to build the permutation.
    5.  Loop `n` times (for each position in the permutation, from left to right):
        *   Calculate `block_size = fact[n - 1 - current_pos]`. (For the first position, this is `fact[n-1]`).
        *   Determine `index_in_digits = k // block_size`. This `index` tells us which of the *remaining* available digits should be placed at the current position.
        *   Append `digits[index_in_digits]` to `result`.
        *   Remove `digits[index_in_digits]` from `digits` (as it's now used).
        *   Update `k = k % block_size` for the next iteration.
        *   Decrement `n` or adjust `current_pos` for factorials if `fact` array built upfront. (The simpler way is to decrement `n` and use `fact[n-1]` in the loop.)

*   **Example Walkthrough (`n=4, k=16`):**
    *   `k = 16 - 1 = 15` (0-indexed)
    *   `digits = [1, 2, 3, 4]`
    *   Factorials: `fact = [1, 1, 2, 6, 24]` (0! to 4!)

    **Iteration 1 (Finding the 1st digit):**
    *   Remaining digits: 4. `block_size = fact[4-1] = fact[3] = 6`.
    *   `index_in_digits = 15 // 6 = 2`.
    *   The digit at index 2 in `digits` is `3`. Add `3` to `result`.
    *   `result = ["3"]`, `digits = [1, 2, 4]`
    *   `k = 15 % 6 = 3`.

    **Iteration 2 (Finding the 2nd digit):**
    *   Remaining digits: 3. `block_size = fact[3-1] = fact[2] = 2`.
    *   `index_in_digits = 3 // 2 = 1`.
    *   The digit at index 1 in `digits` is `2`. Add `2` to `result`.
    *   `result = ["3", "2"]`, `digits = [1, 4]`
    *   `k = 3 % 2 = 1`.

    **Iteration 3 (Finding the 3rd digit):**
    *   Remaining digits: 2. `block_size = fact[2-1] = fact[1] = 1`.
    *   `index_in_digits = 1 // 1 = 1`.
    *   The digit at index 1 in `digits` is `4`. Add `4` to `result`.
    *   `result = ["3", "2", "4"]`, `digits = [1]`
    *   `k = 1 % 1 = 0`.

    **Iteration 4 (Finding the 4th digit):**
    *   Remaining digits: 1. `block_size = fact[1-1] = fact[0] = 1`.
    *   `index_in_digits = 0 // 1 = 0`.
    *   The digit at index 0 in `digits` is `1`. Add `1` to `result`.
    *   `result = ["3", "2", "4", "1"]`, `digits = []`
    *   `k = 0 % 1 = 0`.

    Process ends. The 16th permutation is "3241".

*   **Implementation Details:**
    ```python
    import math

    def get_permutation(n: int, k: int) -> str:
        # Adjust k to be 0-indexed
        k -= 1

        # List of available digits
        digits = [str(i) for i in range(1, n + 1)]

        # Pre-calculate factorials
        factorials = [1] * (n + 1)
        for i in range(1, n + 1):
            factorials[i] = factorials[i-1] * i
        
        # Build the permutation
        result = []
        for i in range(n - 1, -1, -1): # From n-1 down to 0 for factorial index
            block_size = factorials[i]
            
            # Find the index of the digit to pick
            idx = k // block_size
            result.append(digits.pop(idx))
            
            # Update k for the next iteration
            k %= block_size
            
        return "".join(result)
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N^2). We iterate `N` times. Inside the loop, `pop(idx)` from a list takes O(N) time in Python (as elements need to be shifted). Calculating factorials takes O(N).
    *   **Space Complexity:** O(N) for `digits` list and `factorials` array.

---

## 8. Minimum Window Substring

**Problem Description:** Given two strings `s` and `t`, find the shortest substring of `s` that contains all characters of `t`. If no such substring exists, return an empty string.

### Validity Check for Substrings

To check if a substring of `s` contains all characters of `t`, we can compare their character frequencies. A substring `sub` is valid if, for every distinct character `ch` in `t`, `sub` has at least `t_freq[ch]` occurrences of `ch`.

### Solution 1: Brute Force (All Substrings)

The most straightforward, but inefficient, approach involves checking every possible substring of `s`.

*   **Approach:**
    1.  Handle edge cases: if `t` is empty, return `""`. If `s` is shorter than `t`, return `""`.
    2.  Generate `t_freq` (frequency map for characters in `t`).
    3.  Initialize `min_window_str = ""`.
    4.  Iterate `start_idx` from `0` to `len(s) - 1`.
    5.  For each `start_idx`, iterate `end_idx` from `start_idx` to `len(s) - 1`.
    6.  Extract the current substring `sub = s[start_idx : end_idx + 1]`.
    7.  Generate `sub_freq` (frequency map for `sub`).
    8.  Check if `sub` is a valid window (i.e., `sub_freq` meets `t_freq` requirements).
    9.  If valid, and `sub` is shorter than `min_window_str` (or `min_window_str` is empty), update `min_window_str = sub`.
    10. After checking all substrings, return `min_window_str`.

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N^3 * M). There are O(N^2) substrings. Extracting a substring of length up to N takes O(N). Building its frequency map takes O(N). Checking validity against `t_freq` takes O(M) (where M is number of unique chars in T, max 26 or alphabet size). So, O(N^2 * (N + N + M)) which simplifies to O(N^3).
    *   **Space Complexity:** O(N + M) for storing frequency maps and substrings.

### Solution 2: Sliding Window (Variable Length / Optimal)

This problem can be solved efficiently using a variable-sized sliding window. The idea is to expand the window from the right until it contains all characters of `t`, then contract it from the left to find the shortest valid window.

*   **Key Optimizations:**
    1.  **Efficient Frequency Tracking:** Instead of rebuilding the frequency map for each substring, maintain a `window_freq` map and update it incrementally (O(1) per character).
    2.  **Efficient Validity Check:** Use a `satisfied_count` to track how many *distinct* characters from `t` have met their required frequency within the current window. When `satisfied_count` equals the number of distinct characters in `t`, the window is valid. This check is O(1).

*   **Approach:**
    1.  Handle edge cases: If `t` is empty, return `""`.
    2.  Create `t_freq` (frequency map for `t`). Calculate `required_chars = len(t_freq)`.
    3.  Initialize `left = 0`, `right = 0`.
    4.  Initialize `window_freq = {}` (current window's character frequencies), `satisfied_count = 0`.
    5.  Initialize `min_len = float('inf')` and `min_start_idx = 0`.
    6.  Iterate `right` from `0` to `len(s) - 1` (expanding the window from the right):
        *   Add `s[right]` to `window_freq` (increment its count).
        *   If `s[right]` is in `t_freq` AND `window_freq[s[right]] == t_freq[s[right]]`: increment `satisfied_count`. This means a required character's count has just been met.
        *   **While `satisfied_count == required_chars` (current window is valid):**
            *   Calculate `current_window_len = right - left + 1`.
            *   If `current_window_len < min_len`: update `min_len = current_window_len` and `min_start_idx = left`.
            *   **Contract the window from the left:**
                *   Get `char_at_left = s[left]`.
                *   Decrement `window_freq[char_at_left]`.
                *   If `char_at_left` was in `t_freq` AND `window_freq[char_at_left] < t_freq[char_at_left]`: decrement `satisfied_count`. This means a required character's count has just fallen below its requirement, making the window invalid.
                *   Increment `left` (slide the window).
    7.  After the loop, if `min_len` is still `float('inf')`, no valid window was found; return `""`.
    8.  Otherwise, return `s[min_start_idx : min_start_idx + min_len]`.

*   **Implementation Details:**
    ```python
    from collections import Counter

    def min_window(s: str, t: str) -> str:
        if not t:
            return ""
        if len(s) < len(t):
            return ""

        t_freq = Counter(t)
        
        window_freq = {}
        satisfied_count = 0  # Number of distinct chars in t whose frequency requirements are met
        
        min_len = float('inf')
        min_start_idx = 0
        
        left = 0
        for right in range(len(s)):
            char_right = s[right]
            
            window_freq[char_right] = window_freq.get(char_right, 0) + 1
            
            if char_right in t_freq and window_freq[char_right] == t_freq[char_right]:
                satisfied_count += 1
            
            # While the window is valid (all required characters are present with enough frequency)
            while satisfied_count == len(t_freq):
                current_window_len = right - left + 1
                if current_window_len < min_len:
                    min_len = current_window_len
                    min_start_idx = left
                
                char_left = s[left]
                window_freq[char_left] -= 1
                
                # If removing char_left makes its count fall below t's requirement
                if char_left in t_freq and window_freq[char_left] < t_freq[char_left]:
                    satisfied_count -= 1
                
                left += 1 # Shrink window from left
                
        if min_len == float('inf'):
            return ""
        else:
            return s[min_start_idx : min_start_idx + min_len]
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N + M). The `right` pointer traverses `S` once (O(N)). The `left` pointer also traverses `S` at most once (O(N)). Hash table operations take O(1) on average. `Counter(t)` takes O(M). Therefore, the total time complexity is linear.
    *   **Space Complexity:** O(M). `t_freq` and `window_freq` store character counts. In the worst case, they store counts for all unique characters in `t` (at most M unique characters, where M is length of T) plus potentially unique characters from `s` not in `t` (at most O(Alphabet_Size)). If we consider `M` to be number of distinct characters in `t`, then it's O(M). More generally, O(Alphabet_Size).

---

## 9. Largest Rectangle in Histogram

**Problem Description:** Given an array of integers `heights` representing the height of each bar in a histogram, where each bar has a width of 1, find the area of the largest rectangle in the histogram. A rectangle's height is limited by the shortest bar within its horizontal span. This problem is a classic and has several approaches, ranging from brute force to highly optimized solutions.

### Solution 1: Brute Force (Iterate All Possible Rectangles - O(N^3))

The most straightforward approach is to consider every possible pair of bars as the left and right boundaries of a rectangle, and then find the minimum height within that range.

*   **Approach:**
    1.  Initialize `max_area = 0`.
    2.  Iterate `left_idx` from `0` to `n-1` (start of rectangle).
    3.  For each `left_idx`, iterate `right_idx` from `left_idx` to `n-1` (end of rectangle).
    4.  Within the range `[left_idx, right_idx]`:
        *   Find `min_height = min(heights[k] for k in range(left_idx, right_idx + 1))`.
        *   Calculate `current_width = right_idx - left_idx + 1`.
        *   Calculate `current_area = min_height * current_width`.
        *   Update `max_area = max(max_area, current_area)`.
    5.  Return `max_area`.

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N^3). There are O(N^2) pairs of `(left_idx, right_idx)`. For each pair, finding `min_height` takes O(N).
    *   **Space Complexity:** O(1).

### Solution 2: Optimized Brute Force (Fixing a Bar as Minimum Height - O(N^2))

This approach optimizes the brute force by fixing each bar as the potential *minimum height* of a rectangle and expanding outwards.

*   **Logic:**
    The height of any potential largest rectangle will always be equal to the height of one of the bars it encompasses. If it were shorter, it could be made taller, and if it were taller than any bar it spans, it wouldn't be a valid rectangle. For each bar in the histogram, we can imagine it as the "bottleneck" bar, meaning the rectangle's height is determined by this bar's height. From this bar, we can expand outwards to the left and to the right as long as the bars encountered are taller than or equal to the current bar's height. The width of this rectangle will be the total span covered.

*   **Algorithm Steps:**
    1.  Initialize `max_area = 0`.
    2.  Iterate through each bar `i` from `0` to `n-1` (where `n` is the number of bars).
        *   Let `current_height` be `heights[i]`.
        *   Initialize `left` to `i` and `right` to `i`.
        *   **Expand Left:** While `left - 1` is a valid index and `heights[left - 1]` is greater than or equal to `current_height`, decrement `left`.
        *   **Expand Right:** While `right + 1` is a valid index and `heights[right + 1]` is greater than or equal to `current_height`, increment `right`.
        *   Calculate the `width` as `(right - left + 1)`. The `+1` is crucial because both `left` and `right` indices are included in the rectangle.
        *   Calculate the `current_area` as `current_height * width`.
        *   Update `max_area = max(max_area, current_area)`.
    3.  After iterating through all bars, return `max_area`.

*   **Example:** `heights = [2, 1, 5, 6, 2, 3]`
    *   If `i = 2`, `heights[i] = 5`.
        *   Expand left: `heights[1]=1` (smaller), so `L=2`.
        *   Expand right: `heights[3]=6` (larger), `heights[4]=2` (smaller). So `R=3`.
        *   Area for bar `heights[2]=5`: `5 * (3 - 2 + 1) = 5 * 2 = 10`.

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N^2). We iterate through `N` bars. For each bar, expanding left and right can take up to O(N) time in the worst case (e.g., a sorted array like `[1, 2, 3, 4, 5]`).
    *   **Space Complexity:** O(1).

### Solution 3: Divide and Conquer (Recursive)

This approach leverages interesting properties of the shortest bar within any given range.

*   **Key Properties of the Shortest Bar:**
    1.  **Full Expansion:** A rectangle starting its height from the shortest bar in a given range can expand across the entire range, as there are no shorter bars to stop its expansion.
    2.  **Wall Effect:** The shortest bar acts like a "wall." Any rectangle *taller* than it cannot pass through it. Therefore, any such taller rectangle must exist entirely to its left or entirely to its right.
    3.  **Potential Maximum:** Even if the shortest bar has a small height, its wide span (across the entire histogram or a large sub-segment) might make it the largest possible rectangle.

*   **Logic:**
    Based on these properties, we can design a recursive divide-and-conquer algorithm:

    1.  **Find Shortest Bar:** In the current segment of the histogram (defined by `low` and `high` indices), find the bar with the minimum height. Let its index be `pos_min`.
    2.  **Calculate Area for Shortest Bar:** The area of a rectangle whose height is `heights[pos_min]` and whose width spans the entire current segment (`high - low + 1`) is a candidate for the maximum area.
    3.  **Recurse on Sub-problems:**
        *   Recursively find the largest rectangle in the segment to the left of `pos_min` (from `low` to `pos_min - 1`).
        *   Recursively find the largest rectangle in the segment to the right of `pos_min` (from `pos_min + 1` to `high`).
    4.  **Combine Results:** The overall largest rectangle for the current segment will be the maximum of these three values.

*   **Base Cases:**
    *   If the current segment is empty (`low > high`), return 0 (no rectangle possible).
    *   If the current segment has only one bar (`low == high`), return the height of that bar (`heights[low]`).

*   **Complexity Analysis:**
    *   **Time Complexity:**
        *   **Best Case: O(n log n).** This occurs when the shortest bar is consistently found near the middle of the current range, effectively dividing the problem into two roughly equal halves. The recurrence relation is `T(n) = 2T(n/2) + O(n)` (where `O(n)` is for finding the minimum in the current range), which resolves to O(n log n) by the Master Theorem.
        *   **Worst Case: O(n^2).** This happens if the shortest bar is always at one of the ends (e.g., an increasing or decreasing sequence of heights). In this scenario, one recursive call works on an empty range, and the other on a range of size `n-1`. The recurrence relation becomes `T(n) = T(n-1) + O(n)`, which resolves to O(n^2).
    *   **Space Complexity:** O(n) in the worst case for the recursion stack, or O(log n) in the best case.

*   **Optimization with Segment Tree:**
    The bottleneck in the worst-case O(n^2) scenario is the O(n) cost of finding the minimum bar in each recursive step. This can be optimized by using a Segment Tree or Sparse Table for Range Minimum Query (RMQ). Building a Segment Tree takes O(n) time, and subsequent RMQ operations take O(log n) time. With this optimization, finding the minimum height becomes O(log n), making the recurrence `T(n) = 2T(n/2) + O(log n)`. This resolves to an overall O(n log n) time complexity.

### Solution 4: Monotonic Stack (Two-Pass - O(N))

This solution uses a monotonic stack to efficiently pre-compute the "next smaller" elements to the left and right for each bar.

*   **Intuition:**
    We want to find, for each bar `i`, the largest index `j < i` such that `heights[j] < heights[i]`, and the smallest index `k > i` such that `heights[k] < heights[i]`. These `j` and `k` would be the boundaries for the rectangle defined by `heights[i]`.

*   **Logic:**
    1.  Create an array `left_smaller` of size `n`. Initialize with -1.
    2.  Create an array `right_smaller` of size `n`. Initialize with `n`.
    3.  Use a stack to store indices of bars.

    *   **Pass 1: Calculate `left_smaller` (Iterate from left to right):**
        *   Iterate `i` from `0` to `n-1`:
            *   While the stack is not empty and the height of the bar at the stack's top (`heights[stack[-1]]`) is greater than or equal to `heights[i]`, pop elements from the stack.
            *   If the stack is not empty after popping, `left_smaller[i]` is `stack[-1]`.
            *   Push `i` onto the stack.
        
    *   **Pass 2: Calculate `right_smaller` (Iterate from right to left):**
        *   Clear the stack.
        *   Iterate `i` from `n-1` down to `0`:
            *   While the stack is not empty and the height of the bar at the stack's top (`heights[stack[-1]]`) is greater than or equal to `heights[i]`, pop elements from the stack.
            *   If the stack is not empty after popping, `right_smaller[i]` is `stack[-1]`.
            *   Push `i` onto the stack.

    *   **Final Pass: Calculate Maximum Area:**
        *   Initialize `max_area = 0`.
        *   Iterate `i` from `0` to `n-1`:
            *   `width = right_smaller[i] - left_smaller[i] - 1`.
            *   `area = heights[i] * width`.
            *   Update `max_area = max(max_area, area)`.
    4.  Return `max_area`.

*   **Example (Conceptual):** `heights = [2, 1, 5, 6, 2, 3]`
    *   `n = 6`
    *   After `left_smaller` computation: `left_smaller = [-1, -1, 1, 2, 1, 4]`
        *   For `heights[2]=5`: `left_smaller[2]=1` (bar at index 1, height 1)
    *   After `right_smaller` computation: `right_smaller = [1, 6, 4, 4, 6, 6]`
        *   For `heights[2]=5`: `right_smaller[2]=4` (bar at index 4, height 2)
    *   For `heights[2]=5`: `width = 4 - 1 - 1 = 2`. `Area = 5 * 2 = 10`.
    *   For `heights[1]=1`: `left_smaller[1]=-1`, `right_smaller[1]=6`. `width = 6 - (-1) - 1 = 6`. `Area = 1 * 6 = 6`. (This is the largest rectangle using height 1).

*   **Implementation Details:**
    ```python
    def largest_rectangle_area(heights: list[int]) -> int:
        n = len(heights)
        left_smaller = [-1] * n
        right_smaller = [n] * n
        stack = [] # Stores indices

        # Calculate left_smaller
        for i in range(n):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                left_smaller[i] = stack[-1]
            stack.append(i)
        
        stack = [] # Reset stack

        # Calculate right_smaller
        for i in range(n - 1, -1, -1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                right_smaller[i] = stack[-1]
            stack.append(i)
        
        max_area = 0
        for i in range(n):
            width = right_smaller[i] - left_smaller[i] - 1
            area = heights[i] * width
            max_area = max(max_area, area)
            
        return max_area
    ```

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N). Each element is pushed onto and popped from the stack at most once in each pass. The two passes for `left_smaller` and `right_smaller` take O(N). The final pass to calculate areas also takes O(N).
    *   **Space Complexity:** O(N) for the `left_smaller`, `right_smaller` arrays, and the stack.

### Solution 5: Monotonic Stack (Single-Pass Optimal - O(N))

This is the most efficient and elegant solution, combining the logic of finding the "next smaller element" and area calculation into a single pass.

*   **Core Idea:**
    We iterate through the bars, maintaining a stack of bar indices in increasing order of height. When we encounter a bar that is shorter than the bar at the top of the stack, it means the bars currently in the stack (which are taller than the current bar) can no longer extend to the right past the current bar's position. This allows us to calculate the areas for those popped bars.

    The crucial insight for width calculation is that when a bar `j` is popped from the stack because `heights[i]` is smaller, the rectangle defined by `heights[j]` extends from the bar immediately to the left of the *new* stack top (after `j` is popped) up to `i-1`.

*   **Logic:**
    1.  Initialize `max_area = 0`.
    2.  Initialize an empty `stack`. The stack will store indices of bars in increasing order of height.
    3.  To handle cases where the largest rectangle extends to the very end of the histogram, append a "sentinel" bar of height 0 to the `heights` array. This ensures all bars remaining in the stack at the end are processed. Let `N` be the original length of `heights`.
    4.  Iterate `i` from `0` to `N` (including the sentinel):
        *   While the stack is not empty and `heights[stack[-1]] >= heights[i]`:
            *   Pop `h_idx = stack.pop()`.
            *   `current_height = heights[h_idx]`.
            *   The `left_boundary` for this `current_height` is the index of the bar currently at `stack[-1]` (if stack not empty) or -1 (if stack is empty).
            *   `width = i - left_boundary - 1`.
            *   `area = current_height * width`.
            *   Update `max_area = max(max_area, area)`.
        *   Push `i` onto the stack.

5.  After the loop finishes (when all bars, including the sentinel, have been processed), return `max_area`.

*   **Complexity Analysis:**
    *   **Time Complexity:** O(N). Each bar's index is pushed onto the stack exactly once and popped from the stack at most once. All other operations within the loop are constant time.
    *   **Space Complexity:** O(N). In the worst case (e.g., a strictly increasing sequence of heights), the stack could hold all `N` bar indices.

---

This concludes our exploration of these common coding interview problems. By understanding the various solutions and their underlying algorithmic principles, you are better equipped to approach and solve a wide range of similar challenges. Remember to practice these patterns and apply them to new problems.