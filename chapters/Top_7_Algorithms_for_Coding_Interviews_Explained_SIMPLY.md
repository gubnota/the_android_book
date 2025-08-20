# Top 7 Algorithms for Coding Interviews Explained SIMPLY

Navigating coding interviews often requires a solid grasp of fundamental algorithms. This chapter delves into seven of the most critical algorithms frequently encountered in technical interviews, providing a clear understanding of what they are, how they work, when to use them, and their efficiency. A basic understanding of data structures (like arrays, linked lists, trees, and graphs) and time complexity (Big O notation) will be beneficial as we proceed.

## Search Algorithms

Search algorithms are designed to locate a specific element or traverse all elements within a data structure. We'll begin with three foundational search algorithms: Binary Search, Depth-First Search (DFS), and Breadth-First Search (BFS).

### Binary Search

Binary Search is an efficient algorithm for finding the position of a specific element within a **sorted list or array**. Its core principle is to repeatedly divide the search interval in half.

**How it Works:**
Imagine playing a guessing game where you need to find a number between 1 and 100, and with each guess, you're told if the correct number is higher or lower.

1.  **Start in the Middle:** Instead of checking numbers one by one (a "linear search," which is `O(n)`), pick the middle number (e.g., 50 for 1-100).
2.  **Eliminate Half:** If the target is higher than your guess, you know it must be in the upper half. If it's lower, it's in the lower half. You've effectively eliminated half of the remaining possibilities.
3.  **Repeat:** Continue this process, always guessing the middle of the *remaining* possible range, until you find the target.

**Efficiency:**
Consider finding a number in a range of 1 to 10,000.
*   **Linear Search:** In the worst case, you might need 10,000 guesses.
*   **Binary Search:** This algorithm has a time complexity of `O(log n)`. For a range of 10,000 elements, `log₂ (10,000)` is approximately 13.3. This means it would take at most 14 guesses in the worst case – a stark improvement over 10,000.

**When to Use:**
Binary Search is almost always the optimal choice for searching in a **sorted collection**. If you encounter a problem involving searching for a value or an index in a sorted array or list, Binary Search should be your go-to.

### Depth-First Search (DFS)

Depth-First Search (DFS) is an algorithm used for traversing or searching tree or graph data structures. The idea is to go as deep as possible along each branch before backtracking.

**How it Works:**
Think of exploring a maze. You pick a path and follow it as far as you can go. If you hit a dead end, you backtrack to the last junction and try a different unexplored path.

1.  **Start at Root/Node:** Begin at a designated starting node (often called the "root" in a tree).
2.  **Explore Deeply:** Follow one path as far as possible, visiting each node along the way.
3.  **Track Visited Nodes:** Maintain a "visited" set or array to prevent cycles and re-processing nodes.
4.  **Backtrack:** When you hit a node with no unvisited neighbors (or a leaf node in a tree), return to the previous node and explore an unvisited branch from there. This process continues until all reachable nodes have been visited. DFS is naturally implemented using recursion (which implicitly uses a stack) or an explicit stack.

**Efficiency:**
The time complexity of DFS is `O(V + E)`, where `V` is the number of vertices (nodes) and `E` is the number of edges (connections). This is because, in the worst case, every vertex and every edge will be visited once.

**When to Use:**
*   Finding a path between two nodes in a graph.
*   Detecting cycles in a graph.
*   Topological sorting.
*   Solving puzzles like mazes.
*   When memory is a concern (DFS might use less memory than BFS on very wide graphs).

### Breadth-First Search (BFS)

Breadth-First Search (BFS) is another algorithm for traversing or searching tree or graph data structures. Unlike DFS, BFS explores all the neighbor nodes at the present depth level before moving on to the nodes at the next depth level.

**How it Works:**
Imagine ripples expanding in a pond. The first ripple hits all immediate neighbors, then the second ripple hits all neighbors of those immediate neighbors, and so on.

1.  **Start at Root/Node:** Begin at a designated starting node.
2.  **Explore Level by Level:** Visit all direct neighbors of the starting node, then all their unvisited neighbors, and so on.
3.  **Track Visited Nodes:** Like DFS, maintain a "visited" set to avoid re-processing nodes.
4.  **Use a Queue:** BFS uses a queue data structure to keep track of nodes to visit next. When a node is visited, its unvisited neighbors are added to the queue. The algorithm then processes nodes from the front of the queue.

**Efficiency:**
Similar to DFS, the time complexity of BFS is `O(V + E)`. Every vertex and every edge is visited at most once.

**When to Use:**
*   Finding the shortest path in an **unweighted** graph.
*   Network broadcasting.
*   Web crawlers.
*   Finding all nodes within a certain distance from a source node.
*   Solving puzzles where the shortest solution is desired (e.g., Rubik's Cube state space).

## Sorting Algorithms

Sorting algorithms arrange elements of a list or array into a specific order, typically ascending or descending. We'll explore three important sorting algorithms: Insertion Sort, Merge Sort, and Quick Sort.

### Insertion Sort

Insertion Sort is a simple sorting algorithm that builds the final sorted array (or list) one item at a time. It's akin to sorting a hand of playing cards: you take one card at a time and insert it into its correct position among the cards already sorted.

**How it Works:**

1.  **Iterate:** Start from the second element of the list.
2.  **Compare and Shift:** Compare the current element with elements before it. If the current element is smaller, shift the larger elements one position to the right to make space.
3.  **Insert:** Insert the current element into its correct sorted position.
4.  **Repeat:** Continue this process for all elements until the entire list is sorted.

**Efficiency:**
*   **Best Case:** `O(n)` - Occurs when the array is already sorted. The algorithm simply iterates through the array once.
*   **Worst Case:** `O(n^2)` - Occurs when the array is sorted in reverse order. Each element needs to be compared and shifted across a significant portion of the already-sorted part.

**When to Use:**
*   For small lists (hundreds of elements or less).
*   For lists that are already mostly sorted, as its best-case performance is excellent.
*   When simplicity of implementation is prioritized.

### Merge Sort

Merge Sort is an efficient, comparison-based sorting algorithm that falls under the "divide and conquer" paradigm. It's a recursive algorithm that continuously divides an unsorted list into two halves until it has single-element lists, and then repeatedly merges these sub-lists to produce new sorted sub-lists until there is only one sorted list remaining.

**How it Works:**

1.  **Divide:** Recursively split the unsorted list into two halves until you have sub-lists containing only one element (a single element is considered sorted).
2.  **Conquer (Merge):** Repeatedly merge these sub-lists to produce new sorted sub-lists. The merging process compares elements from the two sub-lists and places them into a new combined list in sorted order.
3.  **Combine:** Continue merging until there is only one sorted list remaining.

**Efficiency:**
Merge Sort has a consistent time complexity of `O(n log n)` in best, average, and worst cases. This makes it a very reliable sorting algorithm for various inputs.

**When to Use:**
*   For large lists, where its `O(n log n)` performance significantly outperforms `O(n^2)` algorithms.
*   When a stable sort is required (a stable sort preserves the relative order of equal elements).
*   For sorting linked lists efficiently, as it doesn't require random access.

### Quick Sort

Quick Sort is another highly efficient, comparison-based sorting algorithm that also uses the "divide and conquer" approach and is recursive. It's often considered one of the fastest sorting algorithms in practice.

**How it Works:**

1.  **Pick a Pivot:** Select an element from the array, called the "pivot." (Choosing a good pivot is crucial for performance).
2.  **Partition:** Rearrange the array such that all elements less than the pivot come before it, and all elements greater than the pivot come after it. Elements equal to the pivot can go on either side. The pivot is now in its final sorted position.
3.  **Recurse:** Recursively apply the above steps to the sub-array of elements smaller than the pivot and the sub-array of elements greater than the pivot.
4.  **Combine (Implicit):** The combining step is implicit; once all sub-arrays are sorted, the entire array is sorted.

**Efficiency:**
*   **Best/Average Case:** `O(n log n)` - This occurs when the pivot selection consistently divides the array into roughly equal halves.
*   **Worst Case:** `O(n^2)` - This occurs when the pivot selection consistently leads to highly unbalanced partitions (e.g., always picking the smallest or largest element as the pivot). While rare with good pivot strategies, it's a possibility.

**Why Quick Sort is Often Preferred:**
Despite its worst-case `O(n^2)` complexity, Quick Sort is often faster than Merge Sort in practice due to:
*   **Constant Factors:** The inner loop of Quick Sort can be highly optimized, leading to smaller constant factors in its `O(n log n)` performance.
*   **In-Place Sorting (typically):** Quick Sort can often be implemented in-place, meaning it requires minimal additional memory (`O(log n)` space complexity due to recursion stack for typical implementations, `O(1)` for tail-call optimized versions). Merge Sort, conversely, generally requires `O(n)` auxiliary space.

**When to Use:**
*   For general-purpose sorting where average-case performance is critical.
*   When memory usage needs to be minimized (due to its in-place nature).
*   It's the default sorting algorithm used in many standard library implementations.

**Drawback:** Quick Sort's performance is highly dependent on effective pivot selection and its implementation is generally more complex than Merge Sort's.

## Special Type: Greedy Algorithms

Greedy algorithms are a class of algorithms that make the best possible choice at every local decision point, hoping that these locally optimal choices will lead to a globally optimal solution. They do not typically consider the long-term consequences of their choices.

**What they Are:**
A greedy algorithm builds a solution piece by piece, always choosing the next piece that offers the most obvious, immediate benefit. It never reconsiders its choices.

**When NOT to Use (Example of Failure):**
Greedy algorithms are not always guaranteed to find the globally optimal solution. For many problems, a locally optimal choice can lead to a suboptimal overall solution.

Consider a classic **coin change problem** where you want to make change for 30 cents using the following coin denominations: 25 cents, 10 cents, 4 cents, 1 cent.

*   **Greedy Approach:** Always pick the largest coin possible first.
    *   Pick 25 cents (remaining: 5 cents)
    *   Pick 1 cent (remaining: 4 cents)
    *   Pick 1 cent (remaining: 3 cents)
    *   Pick 1 cent (remaining: 2 cents)
    *   Pick 1 cent (remaining: 1 cent)
    *   Pick 1 cent (remaining: 0 cents)
    Total: 6 coins (one 25-cent, five 1-cent coins).

*   **Optimal Approach:**
    *   Pick 10 cents (remaining: 20 cents)
    *   Pick 10 cents (remaining: 10 cents)
    *   Pick 10 cents (remaining: 0 cents)
    Total: 3 coins (three 10-cent coins).

In this example, the greedy choice of picking the 25-cent coin first led to using more coins overall (6 vs. 3), demonstrating that a locally optimal choice (largest coin) can result in a suboptimal global solution.

**When to Use:**
Greedy algorithms shine when finding the truly optimal solution is computationally infeasible due to an enormous number of possibilities, or when the problem structure inherently allows for a globally optimal solution through local choices (though proving this property can be complex).

**Example: The Traveling Salesman Problem (TSP)**
Given a list of cities and the distances between each pair of cities, the Traveling Salesman Problem asks for the shortest possible route that visits each city exactly once and returns to the origin city. Finding the absolute shortest path for large numbers of cities is an NP-hard problem, meaning it's computationally intractable (the number of possible routes grows factorially).

For problems like TSP, where finding the absolute optimal solution is practically impossible for large inputs, a greedy approach can provide a very good, though not necessarily perfect, approximate solution.

**Greedy Approach to TSP (Nearest Neighbor Heuristic):**
1.  **Arbitrary Start:** Choose any city as the starting point.
2.  **Closest Next:** From the current city, always choose the unvisited city that is closest.
3.  **Repeat:** Continue this until all cities are visited.
4.  **Return:** Return to the starting city.

This "nearest neighbor" greedy heuristic will not guarantee the absolute shortest path, but it will quickly provide a path that is significantly better than a random one, and often good enough for practical purposes where exact optimality is unreachable.

**Summary of Greedy Algorithms:**
Greedy algorithms are valuable when:
*   An exact optimal solution is computationally too expensive or impossible.
*   A good, reasonably accurate approximation is acceptable.
*   The problem exhibits a "greedy choice property" and "optimal substructure" that allows local optimal choices to lead to a global optimum (e.g., Dijkstra's algorithm for shortest paths in non-negative weighted graphs, or the activity selection problem).

---

These seven algorithms (Binary Search, DFS, BFS, Insertion Sort, Merge Sort, Quick Sort, and the concept of Greedy Algorithms) form the backbone of many common interview questions and real-world computational challenges. Mastering their principles, complexities, and application scenarios will significantly boost your problem-solving abilities.