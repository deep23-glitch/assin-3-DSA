# Sorting Algorithms Performance Report

## 1. Introduction
This experiment analyzes the performance of three sorting algorithms: **Insertion Sort**, **Merge Sort**, and **Quick Sort**.  
Datasets of sizes **1000, 5000, and 10000** were generated in three forms: **random, sorted, and reverse sorted**. Execution times were recorded and compared with theoretical time complexities.

---

## 2. Observed Performance vs Theory

### Insertion Sort
- **Theory:**  
  - Best Case: O(n) (already sorted)  
  - Average/Worst Case: O(n^2)
- **Observation:**  
  - Very fast on **sorted data**  
  - Much slower on **random and reverse data**, especially for larger sizes  
- **Conclusion:** Matches theory—performance degrades significantly as input size increases unless data is nearly sorted.

### Merge Sort
- **Theory:**  
  - Best, Average, Worst Case: O(n log n)
- **Observation:**  
  - Consistent performance across all dataset types  
  - Slight overhead due to recursion and extra memory usage  
- **Conclusion:** Matches theory—stable and predictable performance regardless of input order.

### Quick Sort
- **Theory:**  
  - Average Case: O(n log n)  
  - Worst Case: O(n^2)
- **Observation:**  
  - Very fast on **random data**  
  - Slower on **sorted and reverse datasets**
- **Conclusion:** Matches theory—performance depends heavily on pivot selection.

---

## 3. Quick Sort Worst-Case Note
Quick Sort’s worst case occurs when the pivot selection is poor.  
- Example: choosing the **first or last element as pivot** on an already sorted array  
- This results in highly unbalanced partitions  
- Time complexity degrades to **O(n^2)**

---

## 4. Stability Comparison
- **Insertion Sort:** Stable  
- **Merge Sort:** Stable  
- **Quick Sort:** Not stable  

---

## 5. In-place Nature
- **Insertion Sort:** In-place  
- **Merge Sort:** Not in-place  
- **Quick Sort:** In-place  

---

## 6. Conclusion
- **Insertion Sort** is suitable for small or nearly sorted datasets  
- **Merge Sort** is reliable for large datasets with consistent performance  
- **Quick Sort** is generally the fastest but can degrade in worst-case scenarios  

Overall, the experimental results closely align with theoretical expectations.
