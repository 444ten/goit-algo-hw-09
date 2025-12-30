# Greedy Algorithm vs Dynamic Programming for Coin Change

## Overview
This project compares two approaches to solving the "Coin Change" problem using a standard set of coins: `[50, 25, 10, 5, 2, 1]`.

1.  **Greedy Algorithm**: Iteratively selects the largest denomination.
2.  **Dynamic Programming (DP)**: Calculates the globally optimal solution by solving sub-problems.

## Complexity Analysis

| Algorithm | Time Complexity | Space Complexity |
| :--- | :--- | :--- |
| **Greedy** | **O(N)** | **O(1)** |
| **Dynamic Programming** | **O(A * N)** | **O(A)** |

*Where `N` is the number of coin denominations (6) and `A` is the target amount.*

## Performance Benchmarks

The following results were obtained by measuring execution time (in seconds) for various amounts.

| Amount | Greedy Time (sec) | DP Time (sec) | Difference Factor |
| :--- | :--- | :--- | :--- |
| **113** | 0.000026 | 0.002063 | ~79x slower |
| **1,000** | 0.000021 | 0.022601 | ~1,076x slower |
| **5,000** | 0.000027 | 0.119202 | ~4,414x slower |
| **10,000** | 0.000023 | 0.234914 | ~10,213x slower |

## Conclusions

### 1. Efficiency
* **Greedy Algorithm:** As shown in the table, the execution time for the greedy algorithm remains **constant** (~0.00002s) regardless of whether the amount is 113 or 10,000. It depends only on the number of coin types, not the amount itself.
* **Dynamic Programming:** The execution time grows **linearly** with the amount.
    * From 1,000 to 5,000 (5x increase in amount), the time increased from ~0.02s to ~0.12s (approx. 6x).
    * At 10,000, the DP algorithm takes ~0.23s, which is **over 10,000 times slower** than the greedy approach.

### 2. Scalability
For very large sums (e.g., 1,000,000+), the Greedy algorithm will still execute instantly, while the DP algorithm will consume significant memory (to store the `dp` table) and processing time, making it impractical for simple currency systems.

### 3. Accuracy
In this specific coin system (`50, 25, 10, 5, 2, 1`), the Greedy algorithm always yields the optimal result (minimized coin count), matching the DP result perfectly but with vastly superior performance.