# answerscode

300 interview-style algorithm problems with original explanations, Python solutions, and a local viewer. Use it as a study companion while you solve the same problems on LeetCode.

The set is grouped by the patterns that show up most often in software engineering interviews: hashing, two pointers, sliding window, stacks, binary search, linked lists, trees, graphs, backtracking, tries, dynamic programming, and more.

## Quick start

```bash
git clone https://github.com/JosvierR/leetcode-300-sprint.git
cd leetcode-300-sprint
python scripts/serve_viewer.py
```

Open the URL printed in the terminal (usually http://127.0.0.1:8765/). If that port is taken, the server chooses the next free one.

The viewer lists every problem. Search or filter, then read the explanation on the left and the syntax-highlighted Python on the right.

No extra packages are required. Python 3.10+ is enough.

## What you get

Each of the 300 problems has its own folder with:

- **`README.md`** — original notes: pattern, brute force, interview solution, why it works, walkthrough, complexity, edge cases, common mistakes
- **`reference_solution.py`** — interview-quality Python 3 reference
- **`my_solution.py`** — a study copy of that solution so the viewer can show working code immediately; replace it with your own Accepted submission when you solve the problem on LeetCode

Titles, difficulties, and canonical URLs are included. LeetCode problem statements and official editorials are not copied.

## How to learn from this repo

1. Start the viewer with `python scripts/serve_viewer.py`.
2. Pick a category from [STUDY_GUIDE.md](STUDY_GUIDE.md) or go in order from 001.
3. Open the LeetCode link and attempt the problem yourself first.
4. Come back here to compare approaches, not to skip the struggle.
5. Optionally paste your Accepted code into `my_solution.py` and set `Personal Status` in that problem's README.
6. Run `python scripts/update_progress.py` to refresh your local checklist.

Looking at a reference before trying the problem will make the pattern stick less. Use this repo as the answer key after an honest attempt.

## Progress statuses

Fork the repo and track your own work. Statuses live in each problem README:

| Status | Meaning |
| ------ | ------- |
| `TODO` | Not attempted yet |
| `ATTEMPTED` | Tried, not finished |
| `REVIEW` | Needed a hint or read the reference |
| `SOLVED` | Produced an Accepted solution and understands it |
| `MASTERED` | Solved it again later without this repo |

Only `SOLVED` and `MASTERED` count as completed in the table below.

## Difficulty mix

Verified against public LeetCode metadata:

- Easy: 69
- Medium: 199
- Hard: 32

LeetCode sometimes changes difficulty labels. Trust the problem page if a label looks stale.

## Progress

<!-- PROGRESS_TABLE_START -->
| Category                           |        Completed | Total |
| ---------------------------------- | ----------------: | ----: |
| Arrays & Hashing                   |                 0 |   30 |
| Two Pointers                       |                 0 |   15 |
| Sliding Window                     |                 0 |   15 |
| Stack & Monotonic Stack            |                 0 |   20 |
| Binary Search                      |                 0 |   20 |
| Linked Lists                       |                 0 |   20 |
| Trees & BST                        |                 0 |   30 |
| Heap / Intervals / Greedy          |                 0 |   20 |
| Graphs                             |                 0 |   35 |
| Backtracking & Tries               |                 0 |   20 |
| 1-D Dynamic Programming            |                 0 |   25 |
| 2-D Dynamic Programming            |                 0 |   20 |
| Bit Manipulation / Math / Geometry |                 0 |   30 |
| TOTAL                              |                 0 |  300 |
<!-- PROGRESS_TABLE_END -->

## Problem list

<!-- PROBLEM_LIST_START -->
### Arrays & Hashing

- [ ] [001. Two Sum](solutions/arrays-hashing/001-two-sum/)
- [ ] [002. Contains Duplicate](solutions/arrays-hashing/002-contains-duplicate/)
- [ ] [003. Valid Anagram](solutions/arrays-hashing/003-valid-anagram/)
- [ ] [004. Group Anagrams](solutions/arrays-hashing/004-group-anagrams/)
- [ ] [005. Top K Frequent Elements](solutions/arrays-hashing/005-top-k-frequent-elements/)
- [ ] [006. Product of Array Except Self](solutions/arrays-hashing/006-product-of-array-except-self/)
- [ ] [007. Valid Sudoku](solutions/arrays-hashing/007-valid-sudoku/)
- [ ] [008. Longest Consecutive Sequence](solutions/arrays-hashing/008-longest-consecutive-sequence/)
- [ ] [009. Majority Element](solutions/arrays-hashing/009-majority-element/)
- [ ] [010. Missing Number](solutions/arrays-hashing/010-missing-number/)
- [ ] [011. Find All Numbers Disappeared in an Array](solutions/arrays-hashing/011-find-all-numbers-disappeared-in-an-array/)
- [ ] [012. Single Number](solutions/arrays-hashing/012-single-number/)
- [ ] [013. Intersection of Two Arrays](solutions/arrays-hashing/013-intersection-of-two-arrays/)
- [ ] [014. Intersection of Two Arrays II](solutions/arrays-hashing/014-intersection-of-two-arrays-ii/)
- [ ] [015. Happy Number](solutions/arrays-hashing/015-happy-number/)
- [ ] [016. Isomorphic Strings](solutions/arrays-hashing/016-isomorphic-strings/)
- [ ] [017. Word Pattern](solutions/arrays-hashing/017-word-pattern/)
- [ ] [018. Ransom Note](solutions/arrays-hashing/018-ransom-note/)
- [ ] [019. Roman to Integer](solutions/arrays-hashing/019-roman-to-integer/)
- [ ] [020. Integer to Roman](solutions/arrays-hashing/020-integer-to-roman/)
- [ ] [021. Longest Common Prefix](solutions/arrays-hashing/021-longest-common-prefix/)
- [ ] [022. First Missing Positive](solutions/arrays-hashing/022-first-missing-positive/)
- [ ] [023. Set Matrix Zeroes](solutions/arrays-hashing/023-set-matrix-zeroes/)
- [ ] [024. Rotate Image](solutions/arrays-hashing/024-rotate-image/)
- [ ] [025. Spiral Matrix](solutions/arrays-hashing/025-spiral-matrix/)
- [ ] [026. Spiral Matrix II](solutions/arrays-hashing/026-spiral-matrix-ii/)
- [ ] [027. Pascal's Triangle](solutions/arrays-hashing/027-pascal-s-triangle/)
- [ ] [028. Merge Sorted Array](solutions/arrays-hashing/028-merge-sorted-array/)
- [ ] [029. Remove Element](solutions/arrays-hashing/029-remove-element/)
- [ ] [030. Sort Colors](solutions/arrays-hashing/030-sort-colors/)

### Two Pointers

- [ ] [031. Valid Palindrome](solutions/two-pointers/031-valid-palindrome/)
- [ ] [032. Two Sum II Input Array Is Sorted](solutions/two-pointers/032-two-sum-ii-input-array-is-sorted/)
- [ ] [033. 3Sum](solutions/two-pointers/033-3sum/)
- [ ] [034. Container With Most Water](solutions/two-pointers/034-container-with-most-water/)
- [ ] [035. Trapping Rain Water](solutions/two-pointers/035-trapping-rain-water/)
- [ ] [036. Remove Duplicates from Sorted Array](solutions/two-pointers/036-remove-duplicates-from-sorted-array/)
- [ ] [037. Remove Duplicates from Sorted Array II](solutions/two-pointers/037-remove-duplicates-from-sorted-array-ii/)
- [ ] [038. Move Zeroes](solutions/two-pointers/038-move-zeroes/)
- [ ] [039. Squares of a Sorted Array](solutions/two-pointers/039-squares-of-a-sorted-array/)
- [ ] [040. Backspace String Compare](solutions/two-pointers/040-backspace-string-compare/)
- [ ] [041. Reverse String](solutions/two-pointers/041-reverse-string/)
- [ ] [042. Reverse Vowels of a String](solutions/two-pointers/042-reverse-vowels-of-a-string/)
- [ ] [043. Valid Palindrome II](solutions/two-pointers/043-valid-palindrome-ii/)
- [ ] [044. Boats to Save People](solutions/two-pointers/044-boats-to-save-people/)
- [ ] [045. 4Sum](solutions/two-pointers/045-4sum/)

### Sliding Window

- [ ] [046. Best Time to Buy and Sell Stock](solutions/sliding-window/046-best-time-to-buy-and-sell-stock/)
- [ ] [047. Longest Substring Without Repeating Characters](solutions/sliding-window/047-longest-substring-without-repeating-characters/)
- [ ] [048. Longest Repeating Character Replacement](solutions/sliding-window/048-longest-repeating-character-replacement/)
- [ ] [049. Permutation in String](solutions/sliding-window/049-permutation-in-string/)
- [ ] [050. Minimum Window Substring](solutions/sliding-window/050-minimum-window-substring/)
- [ ] [051. Sliding Window Maximum](solutions/sliding-window/051-sliding-window-maximum/)
- [ ] [052. Maximum Average Subarray I](solutions/sliding-window/052-maximum-average-subarray-i/)
- [ ] [053. Minimum Size Subarray Sum](solutions/sliding-window/053-minimum-size-subarray-sum/)
- [ ] [054. Fruit Into Baskets](solutions/sliding-window/054-fruit-into-baskets/)
- [ ] [055. Max Consecutive Ones III](solutions/sliding-window/055-max-consecutive-ones-iii/)
- [ ] [056. Subarray Product Less Than K](solutions/sliding-window/056-subarray-product-less-than-k/)
- [ ] [057. Find All Anagrams in a String](solutions/sliding-window/057-find-all-anagrams-in-a-string/)
- [ ] [058. Grumpy Bookstore Owner](solutions/sliding-window/058-grumpy-bookstore-owner/)
- [ ] [059. Frequency of the Most Frequent Element](solutions/sliding-window/059-frequency-of-the-most-frequent-element/)
- [ ] [060. Longest Subarray of 1's After Deleting One Element](solutions/sliding-window/060-longest-subarray-of-1s-after-deleting-one-element/)

### Stack & Monotonic Stack

- [ ] [061. Valid Parentheses](solutions/stack-monotonic/061-valid-parentheses/)
- [ ] [062. Min Stack](solutions/stack-monotonic/062-min-stack/)
- [ ] [063. Evaluate Reverse Polish Notation](solutions/stack-monotonic/063-evaluate-reverse-polish-notation/)
- [ ] [064. Generate Parentheses](solutions/stack-monotonic/064-generate-parentheses/)
- [ ] [065. Daily Temperatures](solutions/stack-monotonic/065-daily-temperatures/)
- [ ] [066. Car Fleet](solutions/stack-monotonic/066-car-fleet/)
- [ ] [067. Largest Rectangle in Histogram](solutions/stack-monotonic/067-largest-rectangle-in-histogram/)
- [ ] [068. Asteroid Collision](solutions/stack-monotonic/068-asteroid-collision/)
- [ ] [069. Decode String](solutions/stack-monotonic/069-decode-string/)
- [ ] [070. Simplify Path](solutions/stack-monotonic/070-simplify-path/)
- [ ] [071. Basic Calculator](solutions/stack-monotonic/071-basic-calculator/)
- [ ] [072. Basic Calculator II](solutions/stack-monotonic/072-basic-calculator-ii/)
- [ ] [073. Remove K Digits](solutions/stack-monotonic/073-remove-k-digits/)
- [ ] [074. 132 Pattern](solutions/stack-monotonic/074-132-pattern/)
- [ ] [075. Next Greater Element I](solutions/stack-monotonic/075-next-greater-element-i/)
- [ ] [076. Next Greater Element II](solutions/stack-monotonic/076-next-greater-element-ii/)
- [ ] [077. Online Stock Span](solutions/stack-monotonic/077-online-stock-span/)
- [ ] [078. Sum of Subarray Minimums](solutions/stack-monotonic/078-sum-of-subarray-minimums/)
- [ ] [079. Remove All Adjacent Duplicates In String](solutions/stack-monotonic/079-remove-all-adjacent-duplicates-in-string/)
- [ ] [080. Exclusive Time of Functions](solutions/stack-monotonic/080-exclusive-time-of-functions/)

### Binary Search

- [ ] [081. Binary Search](solutions/binary-search/081-binary-search/)
- [ ] [082. Search a 2D Matrix](solutions/binary-search/082-search-a-2d-matrix/)
- [ ] [083. Koko Eating Bananas](solutions/binary-search/083-koko-eating-bananas/)
- [ ] [084. Find Minimum in Rotated Sorted Array](solutions/binary-search/084-find-minimum-in-rotated-sorted-array/)
- [ ] [085. Search in Rotated Sorted Array](solutions/binary-search/085-search-in-rotated-sorted-array/)
- [ ] [086. Time Based Key Value Store](solutions/binary-search/086-time-based-key-value-store/)
- [ ] [087. Median of Two Sorted Arrays](solutions/binary-search/087-median-of-two-sorted-arrays/)
- [ ] [088. Search Insert Position](solutions/binary-search/088-search-insert-position/)
- [ ] [089. Find Peak Element](solutions/binary-search/089-find-peak-element/)
- [ ] [090. Search in Rotated Sorted Array II](solutions/binary-search/090-search-in-rotated-sorted-array-ii/)
- [ ] [091. Find First and Last Position of Element in Sorted Array](solutions/binary-search/091-find-first-and-last-position-of-element-in-sorted-array/)
- [ ] [092. Capacity To Ship Packages Within D Days](solutions/binary-search/092-capacity-to-ship-packages-within-d-days/)
- [ ] [093. Split Array Largest Sum](solutions/binary-search/093-split-array-largest-sum/)
- [ ] [094. Minimum Number of Days to Make m Bouquets](solutions/binary-search/094-minimum-number-of-days-to-make-m-bouquets/)
- [ ] [095. Successful Pairs of Spells and Potions](solutions/binary-search/095-successful-pairs-of-spells-and-potions/)
- [ ] [096. Kth Missing Positive Number](solutions/binary-search/096-kth-missing-positive-number/)
- [ ] [097. Peak Index in a Mountain Array](solutions/binary-search/097-peak-index-in-a-mountain-array/)
- [ ] [098. Find K Closest Elements](solutions/binary-search/098-find-k-closest-elements/)
- [ ] [099. Sqrt(x)](solutions/binary-search/099-sqrtx/)
- [ ] [100. Guess Number Higher or Lower](solutions/binary-search/100-guess-number-higher-or-lower/)

### Linked Lists

- [ ] [101. Reverse Linked List](solutions/linked-list/101-reverse-linked-list/)
- [ ] [102. Merge Two Sorted Lists](solutions/linked-list/102-merge-two-sorted-lists/)
- [ ] [103. Reorder List](solutions/linked-list/103-reorder-list/)
- [ ] [104. Remove Nth Node From End of List](solutions/linked-list/104-remove-nth-node-from-end-of-list/)
- [ ] [105. Copy List with Random Pointer](solutions/linked-list/105-copy-list-with-random-pointer/)
- [ ] [106. Add Two Numbers](solutions/linked-list/106-add-two-numbers/)
- [ ] [107. Linked List Cycle](solutions/linked-list/107-linked-list-cycle/)
- [ ] [108. Find the Duplicate Number](solutions/linked-list/108-find-the-duplicate-number/)
- [ ] [109. LRU Cache](solutions/linked-list/109-lru-cache/)
- [ ] [110. Merge k Sorted Lists](solutions/linked-list/110-merge-k-sorted-lists/)
- [ ] [111. Middle of the Linked List](solutions/linked-list/111-middle-of-the-linked-list/)
- [ ] [112. Palindrome Linked List](solutions/linked-list/112-palindrome-linked-list/)
- [ ] [113. Intersection of Two Linked Lists](solutions/linked-list/113-intersection-of-two-linked-lists/)
- [ ] [114. Swap Nodes in Pairs](solutions/linked-list/114-swap-nodes-in-pairs/)
- [ ] [115. Reverse Nodes in k Group](solutions/linked-list/115-reverse-nodes-in-k-group/)
- [ ] [116. Sort List](solutions/linked-list/116-sort-list/)
- [ ] [117. Rotate List](solutions/linked-list/117-rotate-list/)
- [ ] [118. Partition List](solutions/linked-list/118-partition-list/)
- [ ] [119. Design Linked List](solutions/linked-list/119-design-linked-list/)
- [ ] [120. Remove Duplicates from Sorted List II](solutions/linked-list/120-remove-duplicates-from-sorted-list-ii/)

### Trees & BST

- [ ] [121. Invert Binary Tree](solutions/trees-bst/121-invert-binary-tree/)
- [ ] [122. Maximum Depth of Binary Tree](solutions/trees-bst/122-maximum-depth-of-binary-tree/)
- [ ] [123. Diameter of Binary Tree](solutions/trees-bst/123-diameter-of-binary-tree/)
- [ ] [124. Balanced Binary Tree](solutions/trees-bst/124-balanced-binary-tree/)
- [ ] [125. Same Tree](solutions/trees-bst/125-same-tree/)
- [ ] [126. Subtree of Another Tree](solutions/trees-bst/126-subtree-of-another-tree/)
- [ ] [127. Lowest Common Ancestor of a Binary Search Tree](solutions/trees-bst/127-lowest-common-ancestor-of-a-binary-search-tree/)
- [ ] [128. Binary Tree Level Order Traversal](solutions/trees-bst/128-binary-tree-level-order-traversal/)
- [ ] [129. Binary Tree Right Side View](solutions/trees-bst/129-binary-tree-right-side-view/)
- [ ] [130. Count Good Nodes in Binary Tree](solutions/trees-bst/130-count-good-nodes-in-binary-tree/)
- [ ] [131. Validate Binary Search Tree](solutions/trees-bst/131-validate-binary-search-tree/)
- [ ] [132. Kth Smallest Element in a BST](solutions/trees-bst/132-kth-smallest-element-in-a-bst/)
- [ ] [133. Construct Binary Tree from Preorder and Inorder Traversal](solutions/trees-bst/133-construct-binary-tree-from-preorder-and-inorder-traversal/)
- [ ] [134. Binary Tree Maximum Path Sum](solutions/trees-bst/134-binary-tree-maximum-path-sum/)
- [ ] [135. Serialize and Deserialize Binary Tree](solutions/trees-bst/135-serialize-and-deserialize-binary-tree/)
- [ ] [136. Symmetric Tree](solutions/trees-bst/136-symmetric-tree/)
- [ ] [137. Path Sum](solutions/trees-bst/137-path-sum/)
- [ ] [138. Path Sum II](solutions/trees-bst/138-path-sum-ii/)
- [ ] [139. Sum Root to Leaf Numbers](solutions/trees-bst/139-sum-root-to-leaf-numbers/)
- [ ] [140. Flatten Binary Tree to Linked List](solutions/trees-bst/140-flatten-binary-tree-to-linked-list/)
- [ ] [141. Populating Next Right Pointers in Each Node](solutions/trees-bst/141-populating-next-right-pointers-in-each-node/)
- [ ] [142. Binary Search Tree Iterator](solutions/trees-bst/142-binary-search-tree-iterator/)
- [ ] [143. Lowest Common Ancestor of a Binary Tree](solutions/trees-bst/143-lowest-common-ancestor-of-a-binary-tree/)
- [ ] [144. Convert Sorted Array to Binary Search Tree](solutions/trees-bst/144-convert-sorted-array-to-binary-search-tree/)
- [ ] [145. Delete Node in a BST](solutions/trees-bst/145-delete-node-in-a-bst/)
- [ ] [146. Insert into a Binary Search Tree](solutions/trees-bst/146-insert-into-a-binary-search-tree/)
- [ ] [147. Range Sum of BST](solutions/trees-bst/147-range-sum-of-bst/)
- [ ] [148. All Nodes Distance K in Binary Tree](solutions/trees-bst/148-all-nodes-distance-k-in-binary-tree/)
- [ ] [149. Vertical Order Traversal of a Binary Tree](solutions/trees-bst/149-vertical-order-traversal-of-a-binary-tree/)
- [ ] [150. House Robber III](solutions/trees-bst/150-house-robber-iii/)

### Heap / Intervals / Greedy

- [ ] [151. Kth Largest Element in an Array](solutions/heap-intervals-greedy/151-kth-largest-element-in-an-array/)
- [ ] [152. K Closest Points to Origin](solutions/heap-intervals-greedy/152-k-closest-points-to-origin/)
- [ ] [153. Find Median from Data Stream](solutions/heap-intervals-greedy/153-find-median-from-data-stream/)
- [ ] [154. Task Scheduler](solutions/heap-intervals-greedy/154-task-scheduler/)
- [ ] [155. Design Twitter](solutions/heap-intervals-greedy/155-design-twitter/)
- [ ] [156. Last Stone Weight](solutions/heap-intervals-greedy/156-last-stone-weight/)
- [ ] [157. Merge Intervals](solutions/heap-intervals-greedy/157-merge-intervals/)
- [ ] [158. Insert Interval](solutions/heap-intervals-greedy/158-insert-interval/)
- [ ] [159. Non overlapping Intervals](solutions/heap-intervals-greedy/159-non-overlapping-intervals/)
- [ ] [160. My Calendar I](solutions/heap-intervals-greedy/160-my-calendar-i/)
- [ ] [161. Divide Intervals Into Minimum Number of Groups](solutions/heap-intervals-greedy/161-divide-intervals-into-minimum-number-of-groups/)
- [ ] [162. Minimum Number of Arrows to Burst Balloons](solutions/heap-intervals-greedy/162-minimum-number-of-arrows-to-burst-balloons/)
- [ ] [163. Jump Game](solutions/heap-intervals-greedy/163-jump-game/)
- [ ] [164. Jump Game II](solutions/heap-intervals-greedy/164-jump-game-ii/)
- [ ] [165. Gas Station](solutions/heap-intervals-greedy/165-gas-station/)
- [ ] [166. Hand of Straights](solutions/heap-intervals-greedy/166-hand-of-straights/)
- [ ] [167. Partition Labels](solutions/heap-intervals-greedy/167-partition-labels/)
- [ ] [168. Merge Triplets to Form Target Triplet](solutions/heap-intervals-greedy/168-merge-triplets-to-form-target-triplet/)
- [ ] [169. Maximum Subarray](solutions/heap-intervals-greedy/169-maximum-subarray/)
- [ ] [170. Maximum Product Subarray](solutions/heap-intervals-greedy/170-maximum-product-subarray/)

### Graphs

- [ ] [171. Number of Islands](solutions/graphs/171-number-of-islands/)
- [ ] [172. Clone Graph](solutions/graphs/172-clone-graph/)
- [ ] [173. Max Area of Island](solutions/graphs/173-max-area-of-island/)
- [ ] [174. Pacific Atlantic Water Flow](solutions/graphs/174-pacific-atlantic-water-flow/)
- [ ] [175. Surrounded Regions](solutions/graphs/175-surrounded-regions/)
- [ ] [176. Rotting Oranges](solutions/graphs/176-rotting-oranges/)
- [ ] [177. As Far from Land as Possible](solutions/graphs/177-as-far-from-land-as-possible/)
- [ ] [178. Course Schedule](solutions/graphs/178-course-schedule/)
- [ ] [179. Course Schedule II](solutions/graphs/179-course-schedule-ii/)
- [ ] [180. Find Center of Star Graph](solutions/graphs/180-find-center-of-star-graph/)
- [ ] [181. Find Eventual Safe States](solutions/graphs/181-find-eventual-safe-states/)
- [ ] [182. Redundant Connection](solutions/graphs/182-redundant-connection/)
- [ ] [183. Word Ladder](solutions/graphs/183-word-ladder/)
- [ ] [184. Reconstruct Itinerary](solutions/graphs/184-reconstruct-itinerary/)
- [ ] [185. Min Cost to Connect All Points](solutions/graphs/185-min-cost-to-connect-all-points/)
- [ ] [186. Network Delay Time](solutions/graphs/186-network-delay-time/)
- [ ] [187. Swim in Rising Water](solutions/graphs/187-swim-in-rising-water/)
- [ ] [188. All Paths From Source to Target](solutions/graphs/188-all-paths-from-source-to-target/)
- [ ] [189. Cheapest Flights Within K Stops](solutions/graphs/189-cheapest-flights-within-k-stops/)
- [ ] [190. Open the Lock](solutions/graphs/190-open-the-lock/)
- [ ] [191. Keys and Rooms](solutions/graphs/191-keys-and-rooms/)
- [ ] [192. Evaluate Division](solutions/graphs/192-evaluate-division/)
- [ ] [193. Accounts Merge](solutions/graphs/193-accounts-merge/)
- [ ] [194. Is Graph Bipartite?](solutions/graphs/194-is-graph-bipartite/)
- [ ] [195. Possible Bipartition](solutions/graphs/195-possible-bipartition/)
- [ ] [196. Shortest Path in Binary Matrix](solutions/graphs/196-shortest-path-in-binary-matrix/)
- [ ] [197. 01 Matrix](solutions/graphs/197-01-matrix/)
- [ ] [198. Number of Provinces](solutions/graphs/198-number-of-provinces/)
- [ ] [199. Detonate the Maximum Bombs](solutions/graphs/199-detonate-the-maximum-bombs/)
- [ ] [200. Path With Minimum Effort](solutions/graphs/200-path-with-minimum-effort/)
- [ ] [201. Find if Path Exists in Graph](solutions/graphs/201-find-if-path-exists-in-graph/)
- [ ] [202. Minimum Height Trees](solutions/graphs/202-minimum-height-trees/)
- [ ] [203. Critical Connections in a Network](solutions/graphs/203-critical-connections-in-a-network/)
- [ ] [204. Shortest Path Visiting All Nodes](solutions/graphs/204-shortest-path-visiting-all-nodes/)
- [ ] [205. Path with Maximum Probability](solutions/graphs/205-path-with-maximum-probability/)

### Backtracking & Tries

- [ ] [206. Subsets](solutions/backtracking-tries/206-subsets/)
- [ ] [207. Combination Sum](solutions/backtracking-tries/207-combination-sum/)
- [ ] [208. Permutations](solutions/backtracking-tries/208-permutations/)
- [ ] [209. Subsets II](solutions/backtracking-tries/209-subsets-ii/)
- [ ] [210. Combination Sum II](solutions/backtracking-tries/210-combination-sum-ii/)
- [ ] [211. Word Search](solutions/backtracking-tries/211-word-search/)
- [ ] [212. Palindrome Partitioning](solutions/backtracking-tries/212-palindrome-partitioning/)
- [ ] [213. Letter Combinations of a Phone Number](solutions/backtracking-tries/213-letter-combinations-of-a-phone-number/)
- [ ] [214. N Queens](solutions/backtracking-tries/214-n-queens/)
- [ ] [215. N Queens II](solutions/backtracking-tries/215-n-queens-ii/)
- [ ] [216. Combinations](solutions/backtracking-tries/216-combinations/)
- [ ] [217. Permutations II](solutions/backtracking-tries/217-permutations-ii/)
- [ ] [218. Restore IP Addresses](solutions/backtracking-tries/218-restore-ip-addresses/)
- [ ] [219. Partition to K Equal Sum Subsets](solutions/backtracking-tries/219-partition-to-k-equal-sum-subsets/)
- [ ] [220. Matchsticks to Square](solutions/backtracking-tries/220-matchsticks-to-square/)
- [ ] [221. Implement Trie Prefix Tree](solutions/backtracking-tries/221-implement-trie-prefix-tree/)
- [ ] [222. Design Add and Search Words Data Structure](solutions/backtracking-tries/222-design-add-and-search-words-data-structure/)
- [ ] [223. Word Search II](solutions/backtracking-tries/223-word-search-ii/)
- [ ] [224. Maximum XOR of Two Numbers in an Array](solutions/backtracking-tries/224-maximum-xor-of-two-numbers-in-an-array/)
- [ ] [225. Replace Words](solutions/backtracking-tries/225-replace-words/)

### 1-D Dynamic Programming

- [ ] [226. Climbing Stairs](solutions/dynamic-programming-1d/226-climbing-stairs/)
- [ ] [227. Min Cost Climbing Stairs](solutions/dynamic-programming-1d/227-min-cost-climbing-stairs/)
- [ ] [228. House Robber](solutions/dynamic-programming-1d/228-house-robber/)
- [ ] [229. House Robber II](solutions/dynamic-programming-1d/229-house-robber-ii/)
- [ ] [230. Longest Palindromic Substring](solutions/dynamic-programming-1d/230-longest-palindromic-substring/)
- [ ] [231. Palindromic Substrings](solutions/dynamic-programming-1d/231-palindromic-substrings/)
- [ ] [232. Decode Ways](solutions/dynamic-programming-1d/232-decode-ways/)
- [ ] [233. Coin Change](solutions/dynamic-programming-1d/233-coin-change/)
- [ ] [234. Arithmetic Slices](solutions/dynamic-programming-1d/234-arithmetic-slices/)
- [ ] [235. Word Break](solutions/dynamic-programming-1d/235-word-break/)
- [ ] [236. Longest Increasing Subsequence](solutions/dynamic-programming-1d/236-longest-increasing-subsequence/)
- [ ] [237. Partition Equal Subset Sum](solutions/dynamic-programming-1d/237-partition-equal-subset-sum/)
- [ ] [238. Perfect Squares](solutions/dynamic-programming-1d/238-perfect-squares/)
- [ ] [239. Combination Sum IV](solutions/dynamic-programming-1d/239-combination-sum-iv/)
- [ ] [240. Delete and Earn](solutions/dynamic-programming-1d/240-delete-and-earn/)
- [ ] [241. Integer Break](solutions/dynamic-programming-1d/241-integer-break/)
- [ ] [242. Number of Longest Increasing Subsequence](solutions/dynamic-programming-1d/242-number-of-longest-increasing-subsequence/)
- [ ] [243. Maximum Sum Circular Subarray](solutions/dynamic-programming-1d/243-maximum-sum-circular-subarray/)
- [ ] [244. Solving Questions With Brainpower](solutions/dynamic-programming-1d/244-solving-questions-with-brainpower/)
- [ ] [245. Min Cost For Tickets](solutions/dynamic-programming-1d/245-min-cost-for-tickets/)
- [ ] [246. Best Time to Buy and Sell Stock with Cooldown](solutions/dynamic-programming-1d/246-best-time-to-buy-and-sell-stock-with-cooldown/)
- [ ] [247. Best Time to Buy and Sell Stock II](solutions/dynamic-programming-1d/247-best-time-to-buy-and-sell-stock-ii/)
- [ ] [248. Best Time to Buy and Sell Stock III](solutions/dynamic-programming-1d/248-best-time-to-buy-and-sell-stock-iii/)
- [ ] [249. Best Time to Buy and Sell Stock IV](solutions/dynamic-programming-1d/249-best-time-to-buy-and-sell-stock-iv/)
- [ ] [250. Fibonacci Number](solutions/dynamic-programming-1d/250-fibonacci-number/)

### 2-D Dynamic Programming

- [ ] [251. Unique Paths](solutions/dynamic-programming-2d/251-unique-paths/)
- [ ] [252. Unique Paths II](solutions/dynamic-programming-2d/252-unique-paths-ii/)
- [ ] [253. Longest Common Subsequence](solutions/dynamic-programming-2d/253-longest-common-subsequence/)
- [ ] [254. Best Time to Buy and Sell Stock with Transaction Fee](solutions/dynamic-programming-2d/254-best-time-to-buy-and-sell-stock-with-transaction-fee/)
- [ ] [255. Edit Distance](solutions/dynamic-programming-2d/255-edit-distance/)
- [ ] [256. Distinct Subsequences](solutions/dynamic-programming-2d/256-distinct-subsequences/)
- [ ] [257. Regular Expression Matching](solutions/dynamic-programming-2d/257-regular-expression-matching/)
- [ ] [258. Interleaving String](solutions/dynamic-programming-2d/258-interleaving-string/)
- [ ] [259. Burst Balloons](solutions/dynamic-programming-2d/259-burst-balloons/)
- [ ] [260. Coin Change II](solutions/dynamic-programming-2d/260-coin-change-ii/)
- [ ] [261. Target Sum](solutions/dynamic-programming-2d/261-target-sum/)
- [ ] [262. Triangle](solutions/dynamic-programming-2d/262-triangle/)
- [ ] [263. Minimum Path Sum](solutions/dynamic-programming-2d/263-minimum-path-sum/)
- [ ] [264. Dungeon Game](solutions/dynamic-programming-2d/264-dungeon-game/)
- [ ] [265. Maximal Square](solutions/dynamic-programming-2d/265-maximal-square/)
- [ ] [266. Longest Increasing Path in a Matrix](solutions/dynamic-programming-2d/266-longest-increasing-path-in-a-matrix/)
- [ ] [267. Stone Game](solutions/dynamic-programming-2d/267-stone-game/)
- [ ] [268. Stone Game II](solutions/dynamic-programming-2d/268-stone-game-ii/)
- [ ] [269. Ones and Zeroes](solutions/dynamic-programming-2d/269-ones-and-zeroes/)
- [ ] [270. Profitable Schemes](solutions/dynamic-programming-2d/270-profitable-schemes/)

### Bit Manipulation / Math / Geometry

- [ ] [271. Number of 1 Bits](solutions/bit-math-geometry/271-number-of-1-bits/)
- [ ] [272. Counting Bits](solutions/bit-math-geometry/272-counting-bits/)
- [ ] [273. Reverse Bits](solutions/bit-math-geometry/273-reverse-bits/)
- [ ] [274. Sum of Two Integers](solutions/bit-math-geometry/274-sum-of-two-integers/)
- [ ] [275. Reverse Integer](solutions/bit-math-geometry/275-reverse-integer/)
- [ ] [276. Pow(x, n)](solutions/bit-math-geometry/276-powx-n/)
- [ ] [277. Multiply Strings](solutions/bit-math-geometry/277-multiply-strings/)
- [ ] [278. Plus One](solutions/bit-math-geometry/278-plus-one/)
- [ ] [279. Add Binary](solutions/bit-math-geometry/279-add-binary/)
- [ ] [280. Excel Sheet Column Number](solutions/bit-math-geometry/280-excel-sheet-column-number/)
- [ ] [281. Factorial Trailing Zeroes](solutions/bit-math-geometry/281-factorial-trailing-zeroes/)
- [ ] [282. Palindrome Number](solutions/bit-math-geometry/282-palindrome-number/)
- [ ] [283. Rotate Array](solutions/bit-math-geometry/283-rotate-array/)
- [ ] [284. Max Points on a Line](solutions/bit-math-geometry/284-max-points-on-a-line/)
- [ ] [285. Detect Squares](solutions/bit-math-geometry/285-detect-squares/)
- [ ] [286. Rectangle Area](solutions/bit-math-geometry/286-rectangle-area/)
- [ ] [287. Ugly Number](solutions/bit-math-geometry/287-ugly-number/)
- [ ] [288. Add Digits](solutions/bit-math-geometry/288-add-digits/)
- [ ] [289. Random Pick with Weight](solutions/bit-math-geometry/289-random-pick-with-weight/)
- [ ] [290. Insert Delete GetRandom O(1)](solutions/bit-math-geometry/290-insert-delete-getrandom-o1/)
- [ ] [291. Shuffle an Array](solutions/bit-math-geometry/291-shuffle-an-array/)
- [ ] [292. Find the Difference](solutions/bit-math-geometry/292-find-the-difference/)
- [ ] [293. Hamming Distance](solutions/bit-math-geometry/293-hamming-distance/)
- [ ] [294. Bitwise AND of Numbers Range](solutions/bit-math-geometry/294-bitwise-and-of-numbers-range/)
- [ ] [295. Sum of Two Squares](solutions/bit-math-geometry/295-sum-of-two-squares/)
- [ ] [296. Valid Number](solutions/bit-math-geometry/296-valid-number/)
- [ ] [297. Fraction to Recurring Decimal](solutions/bit-math-geometry/297-fraction-to-recurring-decimal/)
- [ ] [298. String to Integer atoi](solutions/bit-math-geometry/298-string-to-integer-atoi/)
- [ ] [299. Count Primes](solutions/bit-math-geometry/299-count-primes/)
- [ ] [300. Robot Bounded In Circle](solutions/bit-math-geometry/300-robot-bounded-in-circle/)
<!-- PROBLEM_LIST_END -->

## Repository layout

```text
leetcode-300-sprint/
├── README.md
├── STUDY_GUIDE.md
├── CONTRIBUTING.md
├── PROBLEM_TEMPLATE.md
├── problems.json
├── problems.csv
├── progress.json
├── scripts/
└── solutions/
```

Each problem lives in `solutions/<pattern>/<sprint>-<slug>/` and always contains:

- `README.md` — original study notes
- `reference_solution.py` — interview-quality reference implementation
- `my_solution.py` — study copy of the solution (replace with your own code as you go)

## Scripts

```bash
python scripts/serve_viewer.py
python scripts/next_problem.py
python scripts/next_problem.py --category graphs
python scripts/next_problem.py --difficulty medium
python scripts/problem.py 47
python scripts/update_progress.py
python scripts/validate_repo.py
```

`python scripts/serve_viewer.py` starts **answerscode**: explanation on the left, terminal-style Python on the right, `my_solution.py` auto-filled.

See [scripts/README.md](scripts/README.md) for details.

## Study order

Problems are ordered by pattern. Stay in a category until the idea feels automatic, then move on. [STUDY_GUIDE.md](STUDY_GUIDE.md) explains how to recognize each pattern in an interview.

## Contributing

Fixes to explanations or reference code are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Keep solutions readable and interview-quality. Do not paste LeetCode statements, editorials, or premium content.

## License and sources

Problem titles, numbers, difficulties, and canonical URLs are used for identification only. Problem statements, official editorials, and premium content are not copied. Explanations and reference implementations in this repository are independently written.
