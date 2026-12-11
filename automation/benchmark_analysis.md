**Engineering Report – xv6‑riscv Disk Block Allocation Experiment (allocbench)**  

---

### 1. Executive Summary
- The only measured policy for this run is **First‑Fit**.  
- First‑Fit achieved **100 % success** (48/48 calls) with **zero failures**.  
- It examined **49 480 bits** in total and accessed **48 bitmap blocks**.  
- No latency measurements were recorded, so allocation latency cannot be compared.  
- Because data for **Next‑Fit, Best‑Fit, and Worst‑Fit** are absent, any cross‑policy comparison is currently impossible.  

---

### 2. Data Overview  

| Metric                              | First‑Fit (only) |
|-------------------------------------|------------------|
| Calls                               | 48 |
| Successes                           | 48 |
| Failures                            | 0 |
| Total bits examined                 | 49 480 |
| Total bitmap blocks accessed        | 48 |
| Max bits examined in a single call  | 1 047 |

*No other allocation policies have been measured for this workload.*

---

### 3. Comparison of Policies  

| Task | Observation |
|------|-------------|
| **1. Compare First‑Fit, Next‑Fit, Best‑Fit, Worst‑Fit** | Only First‑Fit data exists. No data are available for Next‑Fit, Best‑Fit, or Worst‑Fit, so a direct comparison cannot be performed. |
| **2. Compare bits examined and bitmap blocks accessed** | First‑Fit examined 49 480 bits and accessed 48 bitmap blocks. No other policies’ values are present, thus no quantitative comparison is possible. |
| **3. Compare allocation latency** | Latency was not measured for any policy; comparison is **not applicable**. |
| **4. Compare success and failure counts** | First‑Fit succeeded on all 48 calls (0 % failure). No failure counts exist for the other policies, preventing a comparative assessment. |
| **5. Identify strongest and weakest results for each metric** | *Strongest*: First‑Fit (only policy with data). <br>*Weakest*: First‑Fit (only policy with data). <br>Because no alternative policies are measured, “strongest/weakest” is a trivial statement. |
| **6. Explain trade‑offs** | - **Bits examined vs. bitmap blocks accessed**: First‑Fit examined a relatively large number of bits (49 480) while accessing exactly one bitmap block per call (48 total). This suggests that the algorithm scans many bits within each block, possibly indicating a coarse‑grained search strategy. <br>- **Success rate**: 100 % success indicates that the policy successfully found a free block for every request under the given workload. <br>- **Failure rate**: 0 % failures – no evidence of inability to locate a free block. <br>- **Latency**: Not measured, so any discussion of time‑cost vs. space‑cost is speculative. <br>Without measurements for the other policies, we cannot assert whether First‑Fit’s trade‑offs (e.g., higher bit examination) are advantageous or detrimental relative to alternatives. |

---

### 4. Limitations & Assumptions  

- **Missing data**: The benchmark results for Next‑Fit, Best‑Fit, and Worst‑Fit were not supplied. Any claim about their performance would be speculative.  
- **Single workload**: The “allocbench” workload may not reflect all possible allocation patterns (e.g., varying request sizes, contention levels). Results may not generalize.  
- **No latency data**: Allocation time (CPU cycles, wall‑clock latency) was not captured, limiting analysis of efficiency.  

---

### 5. Recommendation for Next Experiment  

**Run the same “allocbench” workload with a different allocation policy (e.g., Next‑Fit) and record:**  

- Calls, successes, failures  
- Total bits examined and per‑call max bits examined  
- Total bitmap blocks accessed and per‑call block count  
- Allocation latency (if measurable)  

**Rationale:**  
- Adding a second policy will enable a concrete comparison of space‑search strategies (bits examined vs. block accesses) and reliability (success/failure rates).  
- Including latency measurements will allow assessment of the time‑cost trade‑off inherent in each policy.  

---

### 6. Conclusion  

The current dataset demonstrates that **First‑Fit** successfully allocates all 48 blocks without failure, at the cost of examining a substantial number of bits and accessing one bitmap block per call. Because no measurements exist for the alternative policies, we cannot yet determine which allocation strategy offers the best balance of search effort, bitmap usage, and performance. A follow‑up experiment that measures at least one additional policy (preferably with latency data) is the logical next step to advance the analysis.