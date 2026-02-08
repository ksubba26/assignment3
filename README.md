## Summary of Findings

### 1. Randomized Quicksort

#### Theoretical Analysis
- Expected average-case time complexity: **O(n log n)**.
- Random pivot selection ensures that all input permutations are equally likely.
- This prevents consistently poor pivot choices and avoids worst-case behavior caused by adversarial inputs.

#### Empirical Observations
- Performed consistently across all input types.
- Execution time remained stable for random, sorted, reverse-sorted, and repeated-element arrays.
- Demonstrated greater robustness compared to Deterministic Quicksort.

---

### 2. Deterministic Quicksort (First Element Pivot)

#### Theoretical Analysis
- Average-case time complexity: **O(n log n)** on random inputs.
- Worst-case time complexity: **O(n²)** when the array is already sorted or reverse-sorted.

#### Empirical Observations
- Performance degraded significantly on sorted and reverse-sorted arrays.
- Highly sensitive to input order.
- Confirms the theoretical vulnerability to unbalanced partitions.

---

### 3. Hash Table with Chaining

#### Theoretical Analysis
Under the assumption of simple uniform hashing:
- **Insert:** O(1 + α)
- **Search:** O(1 + α)
- **Delete:** O(1 + α)

Where **α (load factor)** = number of elements / number of slots.

#### Empirical Observations
- All operations executed correctly.
- Collisions were handled efficiently using chaining.
- Performance remained near constant-time for small load factors.
- Demonstrated the importance of maintaining a low load factor to ensure efficiency.

---

## Key Conclusions
- Randomization improves algorithm reliability by eliminating input-dependent worst cases.
- Randomized Quicksort is more robust than Deterministic Quicksort in practice.
- Hash tables with chaining offer efficient average-case performance when the load factor is controlled.
- Combining theoretical analysis with empirical testing provides a deeper understanding of algorithm behavior and scalability.
