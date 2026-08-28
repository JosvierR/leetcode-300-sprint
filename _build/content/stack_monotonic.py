"""Content for sprints 061-080."""

PROBLEMS = {
    61: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def isValid(self, s: str) -> bool:
        closing_to_opening = {")": "(", "]": "[", "}": "{"}
        stack = []
        for char in s:
            if char in closing_to_opening:
                if not stack or stack[-1] != closing_to_opening[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)
        return not stack
""",
        "plain": """A string of brackets is valid when every closer matches the most recent unmatched opener of the same type, and nothing is left unmatched at the end. Openers can nest, but they cannot cross: a closer must pair with the innermost still-open bracket.""",
        "pattern": """This is the textbook stack problem. The last opener that has not been closed is the only one a closer is allowed to match, which is exactly LIFO order.""",
        "brute": """Enumerate every pairing of openers and closers and check that pairs nest correctly. The number of pairings grows with Catalan numbers, so this is slower and harder to implement than a linear scan.""",
        "brute_complexity": ("O(C_n * n)", "O(n)"),
        "optimal": """Scan left to right. Push every opener. On a closer, the stack top must be the matching opener; otherwise the string is invalid. Pop that opener and continue. At the end the stack must be empty so no opener was left hanging.""",
        "why": """Validity is a last-in-first-out property of unmatched openers. The stack stores exactly the unmatched prefix. A closer is legal only if it cancels the current top; any other closer would cross or mismatch. An empty stack at the end means every push had a matching pop.""",
        "walkthrough": """s = '{[()]}'

- '{': push. stack = ['{']
- '[': push. stack = ['{', '[']
- '(': push. stack = ['{', '[', '(']
- ')': top is '(', match, pop. stack = ['{', '[']
- ']': top is '[', match, pop. stack = ['{']
- '}': top is '{', match, pop. stack = []

Empty stack, so the string is valid. Contrast with '{[(])}': after '(', the next ']' does not match '(', so we reject immediately.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Empty string is valid.",
            "A closer with an empty stack is invalid.",
            "A leftover opener at the end is invalid.",
            "Same-type nesting '([])' is valid; crossing '([)]' is not.",
        ],
        "mistakes": [
            "Using a counter instead of a stack, which cannot detect crossing pairs.",
            "Forgetting to check the stack is empty after the scan.",
            "Comparing the closer to a hardcoded opener instead of a map, and missing one of the three types.",
        ],
        "takeaway": """Unmatched openers live on a stack; a closer is valid only when it pops the current top.""",
    },
    62: {
        "imports": "from typing import List, Tuple",
        "helpers": "",
        "code": """class MinStack:
    def __init__(self):
        self.stack: List[Tuple[int, int]] = []

    def push(self, val: int) -> None:
        current_min = val if not self.stack else min(val, self.stack[-1][1])
        self.stack.append((val, current_min))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
""",
        "plain": """Design a stack that supports the usual push, pop, and top, plus retrieving the minimum value among current elements, all in constant time. Values can repeat, and the minimum can change when the current min is popped.""",
        "pattern": """Each element needs to know the minimum of the prefix of the stack that includes itself. Storing that running min beside the value turns getMin into a peek.""",
        "brute": """Keep a plain stack. For getMin, scan every element. That is O(n) per query, which fails the constant-time requirement.""",
        "brute_complexity": ("O(n) per getMin", "O(n)"),
        "optimal": """Store pairs (value, min_of_stack_after_this_push). On push, the new min is min(val, previous pair's min), or val if the stack is empty. pop, top, and getMin all read or discard the last pair.""",
        "why": """The minimum of a stack is determined only by the values still present. After a push, the new minimum is a function of the previous minimum and the new value. After a pop, the previous pair already recorded the minimum of the remaining prefix, so we never recompute.""",
        "walkthrough": """push(4) -> stack [(4, 4)]
push(2) -> min(2, 4) = 2, stack [(4, 4), (2, 2)]
push(3) -> min(3, 2) = 2, stack [(4, 4), (2, 2), (3, 2)]
getMin() -> 2
pop()    -> remove (3, 2); getMin still 2
pop()    -> remove (2, 2); getMin now 4 from (4, 4)

The min rides along with each snapshot of the stack, so popping restores the previous min automatically.""",
        "complexity": ("O(1) per operation", "O(n)"),
        "edges": [
            "The first push is the min by definition.",
            "Duplicate mins: popping one copy must leave the other.",
            "Negative values; min is not always a small positive.",
            "top and getMin after a sequence of pops that change the min.",
        ],
        "mistakes": [
            "Keeping a single min variable and not restoring the previous min on pop.",
            "Using a heap for getMin, which makes pop no longer O(1) unless you also delete by value.",
            "Returning the pair instead of splitting value and min in top vs getMin.",
        ],
        "takeaway": """Pair each value with the min of the stack at that depth so getMin is a peek, not a scan.""",
        "alternatives": """A second stack that only pushes when the new value is <= the current min (and pops when the popped value equals that min) uses less extra space in the best case, but pairs are simpler to get right with duplicates.""",
    },
    63: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack: List[int] = []
        for token in tokens:
            if token in {"+", "-", "*", "/"}:
                right = stack.pop()
                left = stack.pop()
                if token == "+":
                    stack.append(left + right)
                elif token == "-":
                    stack.append(left - right)
                elif token == "*":
                    stack.append(left * right)
                else:
                    stack.append(int(left / right))
            else:
                stack.append(int(token))
        return stack[-1]
""",
        "plain": """Evaluate an arithmetic expression written in reverse Polish notation: operators come after their two operands. Tokens are integers or one of +, -, *, /. Division truncates toward zero.""",
        "pattern": """RPN is already in evaluation order. A stack holds values that are waiting for an operator. Each operator consumes the two most recent values.""",
        "brute": """Rewrite the token list into an infix tree and evaluate recursively. Correct, but you rebuild structure that RPN already encoded.""",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": """Scan tokens. Push numbers. On an operator, pop the right operand, then the left, apply the operator, and push the result. The last remaining value is the answer. Use int(left / right) so Python truncates toward zero instead of flooring.""",
        "why": """In postfix, every operator applies to the two most recently completed sub-expressions, which sit at the top of the stack. Evaluation never needs lookahead. Operand order matters for - and /: the first pop is the right-hand side.""",
        "walkthrough": """tokens = ['5', '3', '-', '2', '*']  meaning (5 - 3) * 2

- '5': push 5. stack = [5]
- '3': push 3. stack = [5, 3]
- '-': right=3, left=5, push 2. stack = [2]
- '2': push 2. stack = [2, 2]
- '*': right=2, left=2, push 4. stack = [4]

Answer 4. For division, ['7', '-3', '/'] yields int(7 / -3) = int(-2.333...) = -2, not Python's floor-div -3.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "A single number with no operators.",
            "Negative operands and division toward zero.",
            "Subtraction and division are not commutative; pop order is right then left.",
            "Deeply nested postfix that keeps many pending operands.",
        ],
        "mistakes": [
            "Using // which floors negatives instead of truncating toward zero.",
            "Popping left before right, which flips subtraction and division.",
            "Treating multi-digit strings as operators because they contain a minus sign; negatives arrive as number tokens like '-2'.",
        ],
        "takeaway": """Postfix evaluation is a stack of numbers: operators always consume the last two results.""",
    },
    64: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result: List[str] = []
        path: List[str] = []

        def dfs(opened: int, closed: int) -> None:
            if len(path) == 2 * n:
                result.append("".join(path))
                return
            if opened < n:
                path.append("(")
                dfs(opened + 1, closed)
                path.pop()
            if closed < opened:
                path.append(")")
                dfs(opened, closed + 1)
                path.pop()

        dfs(0, 0)
        return result
""",
        "plain": """Given n pairs, list every string of n '(' and n ')' that is correctly matched. Order of the list does not matter, but every valid nesting shape should appear once.""",
        "pattern": """This sits in the stack category because validity is a stack property, but the interview solution is backtracking: grow a path while maintaining counts of open and close so the path is always a valid prefix.""",
        "brute": """Generate every string of 2n characters from '(' and ')', then filter with a stack checker. There are 2^(2n) candidates, most invalid.""",
        "brute_complexity": ("O(2^{2n} * n)", "O(n)"),
        "optimal": """DFS with two counters. You may append '(' if opened < n. You may append ')' if closed < opened (never more closers than openers in any prefix). The path list is the current partial string and acts like a stack: append to go deeper, pop to backtrack. When the path length hits 2n, record a copy.""",
        "why": """A prefix is valid iff it has no unmatched closer (closed <= opened) and it does not use more than n openers. Those two inequalities generate exactly the Catalan-many well-formed strings and never produce a dead invalid suffix. Backtracking explores the binary choice at each step without repeating work.""",
        "walkthrough": """n = 2. Start path=[], opened=0, closed=0.

Must open first: path='(', opened=1.
From here two choices:
- open again: path='((', then close twice -> '(())'
- close: path='()', opened=1, closed=1, then must open: '()(', then close: '()()'

The tree never tries ')(' because closed < opened fails at the start. Result: ['(())', '()()'].""",
        "complexity": ("O(4^n / sqrt(n))", "O(n)"),
        "edges": [
            "n = 1 yields only '()'.",
            "n = 0 if allowed yields [''].",
            "Do not reuse the same path buffer without copying when you store a result.",
        ],
        "mistakes": [
            "Allowing closed > opened, which emits invalid strings.",
            "Comparing closed < n instead of closed < opened, which permits crossing.",
            "Forgetting to pop on backtrack, so later branches share leftover characters.",
        ],
        "takeaway": """Generate only valid prefixes: open while you have quota, close only when a matching opener is still unmatched.""",
        "alternatives": """An explicit stack of characters is the same path array. Closing the problem with a BFS of prefixes also works but uses more memory for the queue of strings.""",
    },
    65: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        answer = [0] * n
        stack: List[int] = []
        for day, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                prev = stack.pop()
                answer[prev] = day - prev
            stack.append(day)
        return answer
""",
        "plain": """For each day, how many days until a strictly warmer temperature appears? If none exists, that day is 0. You need the wait, not the warmer value itself.""",
        "pattern": """Next-greater-element on indices. A monotonic decreasing stack of unresolved days: temperatures from bottom to top never increase. The current day is the first warmer day for everyone you can pop.""",
        "brute": """For each day i, scan i+1, i+2, ... until you find a larger temperature. Worst case O(n^2) on a strictly falling series.""",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": """Walk left to right holding indices of days still waiting for a warmer day. Invariant: stack temperatures are strictly decreasing. When today's temp is greater than the top, pop: today is that day's next warmer, so answer = today - popped_index. Then push today. Days left on the stack at the end never warm up; they already have 0.""",
        "why": """A pop discovers the nearest strictly greater temperature to the right. Anyone skipped between the popped day and today was colder than the popped day, so they could not have been a warmer day for it. Each index is pushed once and popped at most once.""",
        "walkthrough": """temperatures = [70, 72, 68, 75]

day 0, 70: stack empty, push 0. stack=[0]
day 1, 72: 70 < 72, pop 0, answer[0]=1. push 1. stack=[1], answer=[1,0,0,0]
day 2, 68: 72 < 68? no. push 2. stack=[1,2]
day 3, 75: 68 < 75, pop 2, answer[2]=1; 72 < 75, pop 1, answer[1]=2. push 3.

answer = [1, 2, 1, 0]. Day 3 never pops, so it stays 0.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Strictly decreasing array: all zeros.",
            "Strictly increasing array: all ones except the last zero.",
            "Equal temperatures do not count as warmer; do not pop on ties.",
            "Single day: [0].",
        ],
        "mistakes": [
            "Storing temperatures instead of indices, then you cannot compute the day gap.",
            "Using <= and popping on equal days, which is the wrong next-greater.",
            "Writing the warmer temperature into the answer instead of the wait.",
        ],
        "takeaway": """A decreasing index stack turns 'next warmer day' into: the current day is the answer for every index you pop.""",
    },
    66: {
        "imports": "from typing import List, Tuple",
        "helpers": "",
        "code": """class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars: List[Tuple[int, int]] = sorted(zip(position, speed), reverse=True)
        stack: List[float] = []
        for pos, spd in cars:
            time = (target - pos) / spd
            if not stack or time > stack[-1]:
                stack.append(time)
        return len(stack)
""",
        "plain": """Cars drive toward a finish line on a single lane. A faster car that catches a slower one in front must match its speed from then on, forming a fleet. Fleets cannot pass. Count how many fleets arrive at the target.""",
        "pattern": """Process cars from closest to the target backward. The stack of arrival times is monotonic increasing: a new car is a new fleet only when it would arrive strictly later than the fleet immediately ahead.""",
        "brute": """Simulate time until every car reaches the target, merging whenever a rear car's position meets the one in front. Fine-grained simulation is messy with fractional times.""",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": """Sort by position descending (nearest to target first). Each car's solo arrival time is (target - position) / speed. Scan that order. If this car's time is <= the arrival time of the fleet ahead (stack top), it catches that fleet before the target and disappears into it. If its time is strictly greater, it never catches, so push a new fleet time. The stack length is the fleet count.""",
        "why": """A car can only collide with someone in front. After sorting, 'in front' means already processed. Catching is equivalent to arriving no later than that front fleet. Pop is not even needed: joining means we simply do not push. Invariant: stack times are strictly increasing, each entry a fleet that the cars behind still have not swallowed.""",
        "walkthrough": """target = 10, cars (pos, speed) = (0, 2), (4, 1), (6, 3)

Sort by pos descending: (6, 3), (4, 1), (0, 2)
times: (10-6)/3 = 1.333, (10-4)/1 = 6, (10-0)/2 = 5

- time 1.333: stack empty, push. stack=[1.333]
- time 6: 6 > 1.333, never catches, push. stack=[1.333, 6]
- time 5: 5 > 6? no. Catches the pos-4 fleet, do not push.

Two fleets. The back car arrives at t=5, the middle at t=6, so the back car meets the middle before the line and they merge.""",
        "complexity": ("O(n log n)", "O(n)"),
        "edges": [
            "One car is one fleet.",
            "Equal arrival times count as one fleet.",
            "A slow car nearest the target blocks everyone behind who would arrive later.",
            "A fast car that still arrives later than the front remains a separate fleet.",
        ],
        "mistakes": [
            "Sorting by speed instead of position.",
            "Processing from the start of the road instead of from the target.",
            "Using integer division for arrival time and merging the wrong cars.",
            "Pushing even when time <= stack top, which double-counts a merged fleet.",
        ],
        "takeaway": """From the finish line backward, a car is a new fleet only if it is strictly slower to arrive than the fleet in front of it.""",
    },
    67: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack: List[int] = [-1]
        max_area = 0
        n = len(heights)
        for i in range(n + 1):
            current = heights[i] if i < n else 0
            while stack[-1] != -1 and heights[stack[-1]] > current:
                height = heights[stack.pop()]
                width = i - stack[-1] - 1
                max_area = max(max_area, height * width)
            stack.append(i)
        return max_area
""",
        "plain": """Bars stand side by side with given heights and width 1. A rectangle uses a contiguous run of bars and cannot be taller than the shortest bar in that run. Return the maximum area of any such rectangle.""",
        "pattern": """Monotonic increasing stack of indices. For each bar we need the first strictly shorter bar on the left and on the right; those bounds are the largest width where this bar can be the limiting height. A pop discovers those two bounds at once.""",
        "brute": """For every pair of endpoints L, R, take min(heights[L..R]) * (R - L + 1). O(n^2) if you maintain the running min as R grows from each L.""",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": """Keep a stack of indices whose heights are strictly increasing, seeded with sentinel index -1 (a virtual bar of height -inf / previous-less of the first real bar). Scan i from 0 to n, treating heights[n] as a sentinel 0 so leftover bars flush.

Invariant: heights at stack indices increase. When current height is smaller than the top, the increasing run breaks. Pop index j:
- i is the first strictly shorter bar to the right of j (next less).
- the new stack top is the first strictly shorter bar to the left of j (previous less), or -1.
- the largest rectangle with height heights[j] as the shortest bar has width i - stack[-1] - 1.

Then push i. The sentinel 0 at the end forces every remaining bar to pop as if a zero-height bar sat just past the histogram.""",
        "why": """Any max rectangle has some bar that is its shortest. For that bar j, you should extend left and right until you hit a strictly shorter bar; going further would drop the height below heights[j]. The monotonic stack finds, for every j, those two nearest-strictly-less indices in amortized O(1). Equal bars stay on the stack when we use a strict '>' pop; the leftmost equal still expands across the run when it finally pops, so area is not undercounted.""",
        "walkthrough": """heights = [3, 2, 4, 1]. Sentinel current=0 at i=4. stack starts at [-1].

i=0, current=3: increasing, push 0. stack=[-1, 0]
i=1, current=2: 3 > 2, pop 0. height=3, previous less=-1, width=1-(-1)-1=1, area=3.
  push 1. stack=[-1, 1]
i=2, current=4: 2 > 4? no. push 2. stack=[-1, 1, 2]
i=3, current=1: 4 > 1, pop 2. height=4, previous less=1, width=3-1-1=1, area=4.
  2 > 1, pop 1. height=2, previous less=-1, width=3-(-1)-1=3, area=6.
  push 3. stack=[-1, 3]
i=4, current=0: 1 > 0, pop 3. height=1, width=4-(-1)-1=4, area=4.

Max is 6, the rectangle of height 2 spanning the first three bars. The pop of index 1 is the key: right bound i=3 (the bar of 1) and left bound -1, so width 3.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "All bars equal: the full width times that height, produced when the sentinel pops the leftmost bar.",
            "Single bar: area equals its height.",
            "Strictly decreasing: each pop has width 1 until later shorter sentinels widen shorter bars.",
            "Zeros in the middle split the histogram; a 0 pops everything and then sits as a previous-less wall.",
            "Empty input: loop runs once with sentinel 0 and stack [-1], area 0.",
        ],
        "mistakes": [
            "Forgetting the trailing 0 sentinel, which leaves the increasing suffix unprocessed.",
            "Using width = i - popped_index instead of i - new_top - 1, which ignores how far left the bar can extend.",
            "Omitting the -1 left sentinel, so the first pop has no previous-less index.",
            "Popping on >= vs > inconsistently without checking equal-height runs.",
            "Mutating the input by appending 0 if the caller still needs the original array.",
        ],
        "takeaway": """For each popped bar, the current index is next-less and the new stack top is previous-less; width is the gap between those two sentinels.""",
        "alternatives": """Divide and conquer: the min bar splits the range; the answer is max(min*width, left, right). Average O(n log n), worst O(n^2) on sorted input. Segment trees can find range minima in O(n log n). The monotonic stack is the expected interview solution.""",
    },
    68: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack: List[int] = []
        for rock in asteroids:
            alive = True
            while alive and stack and stack[-1] > 0 and rock < 0:
                if stack[-1] < -rock:
                    stack.pop()
                    continue
                if stack[-1] == -rock:
                    stack.pop()
                alive = False
            if alive:
                stack.append(rock)
        return stack
""",
        "plain": """Asteroids move on a line. Positive values go right, negatives go left, magnitude is size. Two collide only if a right-going one is immediately followed (in the remaining line) by a left-going one. The smaller explodes; equal sizes both explode. Same-direction rocks never meet, and a left-goer followed by a right-goer fly apart.""",
        "pattern": """The surviving prefix is a stack. A new left-moving rock can only collide with right-moving rocks at the top. Keep exploding the top while it is smaller, until the new rock dies, both die, or the top is left-moving / empty.""",
        "brute": """Repeatedly scan the array and remove the first colliding pair until a pass finds none. Each pass is O(n) and there can be O(n) explosions.""",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": """Push rocks as they come. Collision is possible only when the stack top is positive and the new rock is negative. Compare sizes: pop the top if it is smaller and keep going; if equal, pop and kill the new rock; if the top is larger, only the new rock dies. Otherwise append. Left-moving rocks and empty stack never collide with a new right-mover.""",
        "why": """After processing a prefix, the stack is a stable sequence: some number of left-movers, then right-movers (or one of those groups empty). A new right-mover just joins the right-going suffix. A new left-mover must fight that suffix from the nearest opponent outward. Each rock is pushed once and popped at most once.""",
        "walkthrough": """asteroids = [4, 5, -3, -6, 2]

- 4: push. [4]
- 5: same direction, push. [4, 5]
- -3: collides with 5. 5 > 3, -3 dies. [4, 5]
- -6: collides with 5. 5 < 6, pop 5. Still alive, collides with 4. 4 < 6, pop 4. Stack empty, push -6. [-6]
- 2: opposite directions but they move apart (left then right). Push. [-6, 2]

Survivors [-6, 2].""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "All positive or all negative: no collisions.",
            "Equal magnitude: both explode, stack does not keep either.",
            "[-2, 1] does not collide.",
            "A large left-mover can destroy an entire right-going suffix.",
        ],
        "mistakes": [
            "Colliding when the top is negative and the new rock is positive.",
            "Comparing stack[-1] < rock instead of stack[-1] < -rock, mixing signed values.",
            "Breaking after one explosion instead of continuing the while loop.",
            "Pushing a rock that already died in an equal-size collision.",
        ],
        "takeaway": """Only a right-going top versus a new left-going rock collides; resolve that duel in a loop before pushing.""",
    },
    69: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def decodeString(self, s: str) -> str:
        count_stack = []
        string_stack = []
        current = []
        k = 0
        for char in s:
            if char.isdigit():
                k = k * 10 + int(char)
            elif char == "[":
                count_stack.append(k)
                string_stack.append("".join(current))
                current = []
                k = 0
            elif char == "]":
                decoded = "".join(current) * count_stack.pop()
                current = list(string_stack.pop() + decoded)
            else:
                current.append(char)
        return "".join(current)
""",
        "plain": """Encoded strings mix letters with k[substring] meaning 'repeat that substring k times'. Encodings nest. Multi-digit k is allowed. Decode to the fully expanded string.""",
        "pattern": """Nested brackets are a stack. At each '[', freeze the string built so far and the repeat count; inside the brackets, start a fresh current string. At ']', repeat the inner string and append it to the frozen outer string.""",
        "brute": """Repeatedly find the innermost k[...] with a scan and replace it in the string until no brackets remain. Each pass copies the whole string.""",
        "brute_complexity": ("O(n * output)", "O(output)"),
        "optimal": """One left-to-right pass with two stacks. Digits accumulate into k (because counts can be 10+). On '[': push k and the current string, then reset both. On a letter: append to current. On ']': pop the count, expand current that many times, and concatenate onto the popped outer string. That concatenation becomes the new current, which may itself sit inside a further pair.""",
        "why": """Each bracket pair is a frame: an outer prefix plus a pending multiplier. The two stacks restore that frame exactly when the matching closer arrives. Letters always belong to the innermost unfinished frame, which is `current`.""",
        "walkthrough": """s = '2[ab3[c]]'

- '2': k=2
- '[': push count 2, push string ''. current='', k=0
- 'a','b': current='ab'
- '3': k=3
- '[': push count 3, push 'ab'. current='', k=0
- 'c': current='c'
- ']': 'c'*3='ccc', outer='ab' -> current='abccc'
- ']': 'abccc'*2='abcccabccc', outer='' -> current='abcccabccc'

Answer 'abcccabccc'.""",
        "complexity": ("O(output)", "O(output)"),
        "edges": [
            "Nested encodings.",
            "Multi-digit counts such as 10[a].",
            "Letters outside any brackets.",
            "k[empty] if it appears; repeating an empty inner string.",
        ],
        "mistakes": [
            "Treating k as a single digit, so 12[a] becomes 1 and 2[a].",
            "Forgetting to reset k after '['.",
            "Using one stack and mixing ints with strings without a clear protocol.",
            "Reversing concatenation order: inner expansion must append to the outer prefix, not prepend.",
        ],
        "takeaway": """On '[' save (prefix, k) and start a new inner string; on ']' repeat the inner string and glue it back onto the saved prefix.""",
        "alternatives": """A recursive descent parser: parse() consumes letters, or a number plus bracketed recursive parse. Same complexity; the two-stack version is the usual iterative interview write-up.""",
    },
    70: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def simplifyPath(self, path: str) -> str:
        parts = []
        for token in path.split("/"):
            if token == "" or token == ".":
                continue
            if token == "..":
                if parts:
                    parts.pop()
            else:
                parts.append(token)
        return "/" + "/".join(parts)
""",
        "plain": """Turn a Unix absolute path into its canonical form: no '.', no '..', no extra slashes, and it always starts with a single '/'. '..' climbs to the parent, and climbing above root stays at root.""",
        "pattern": """Split on '/' and treat the remaining tokens as a stack of directory names. '.' and empty tokens (from '//' or a trailing slash) are no-ops. '..' pops if possible.""",
        "brute": """Walk the string character by character, maintaining the same stack. Splitting first is just a cleaner tokenizer.""",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": """path.split('/') yields names, empty strings, '.', and '..'. Skip empties and '.'. On '..', pop if the stack is not empty. Any other token is a real directory name, including names that contain dots like 'a.b'. Join the stack with '/' and prefix a leading slash. An empty stack means root: '/'.""",
        "why": """Canonicalization is exactly 'apply directory changes in order'. The stack is the list of directories still on the path after each change. Root has no parent, so popping an empty stack is ignored.""",
        "walkthrough": """path = '/a/./b/../../c/'

tokens: '', 'a', '.', 'b', '..', '..', 'c', ''
- skip ''
- push a. ['a']
- skip '.'
- push b. ['a', 'b']
- '..' pop b. ['a']
- '..' pop a. []
- push c. ['c']
- skip ''

Join -> '/c'.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Root only: '/' or '///' or '/.' or '/..' all become '/'.",
            "Trailing slash is dropped.",
            "Directory names that look like '...' are real names, not parents.",
            "Hidden names like '.hidden' are real (they are not exactly '.' or '..').",
        ],
        "mistakes": [
            "Treating any token that starts with '.' as special.",
            "Popping '..' at root and introducing an error instead of staying at '/'.",
            "Returning an empty string for root instead of '/'.",
            "Not splitting on '/', then mishandling '//' .",
        ],
        "takeaway": """Tokenize on slashes; the stack of names is the canonical path, with '..' as pop.""",
    },
    71: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def calculate(self, s: str) -> int:
        stack: List[int] = []
        result = 0
        sign = 1
        num = 0
        for char in s:
            if char.isdigit():
                num = num * 10 + int(char)
            elif char in "+-":
                result += sign * num
                num = 0
                sign = 1 if char == "+" else -1
            elif char == "(":
                stack.append(result)
                stack.append(sign)
                result = 0
                sign = 1
                num = 0
            elif char == ")":
                result += sign * num
                num = 0
                result *= stack.pop()
                result += stack.pop()
        result += sign * num
        return result
""",
        "plain": """Evaluate an expression with non-negative integers, '+', '-', parentheses, and spaces. There is no '*', '/', or unary plus as a separate token, but a minus before a group such as '-(1+2)' is in scope. Parentheses can nest.""",
        "pattern": """A running result and a sign describe the current (innermost) scope. The stack stores the frozen result and sign of the outer scope when a '(' opens a new one. Only + and - exist, so every number is added as sign * number.""",
        "brute": """Recursively find matching parentheses, evaluate the inside, replace the group with that value, and repeat. Correct but heavier to implement under interview time.""",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": """Maintain result (sum so far in this scope), sign (+1 or -1 for the next number), and num (the number currently being parsed).

- Digit: num = num * 10 + digit.
- '+' / '-': commit sign * num into result, reset num, set sign to +1 or -1.
- '(': the current scope is interrupted. Push result, then push sign. Reset result=0, sign=1, num=0 so the inside starts a fresh sum.
- ')': commit the last number inside, then pop the outer sign and multiply (this applies the minus in '-(...)'), then pop the outer result and add.
- Spaces: ignore.
- After the loop: commit the trailing number.

The stack always holds pairs (outer_result, outer_sign) from not-yet-closed '('.""",
        "why": """Addition is associative once every term is reduced to a signed integer. Parentheses only change which terms are grouped before an outer sign applies. Pushing (result, sign) on '(' is a scope switch: the inner expression evaluates independently, then the saved sign scales it, and the saved result resumes. Unary-looking minus is just an operator with num=0: seeing '-' commits 0 and sets sign=-1, so the next number or group is subtracted.""",
        "walkthrough": """s = '8-(3-2)+1'

char  result  sign  num  stack         notes
8     0       1     8    []
-     8       -1    0    []            commit +8
(     0       1     0    [8, -1]       freeze outer 8 with sign -1
3     0       1     3    [8, -1]
-     3       -1    0    [8, -1]       commit +3 inside
2     3       -1    2    [8, -1]
)     1 then 7  (sign leftover unused because num=0)
      Inside: result=3+(-1)*2=1.
      * popped sign -1 -> -1, + popped 8 -> 7.
+     7       1     0    []            commit leftover num 0, sign becomes +
1     7       1     1    []
end   8                                commit +1

8 - (3 - 2) + 1 = 8. Nested signs work because the inner '-' only affects the inner result; the outer '-' scales the whole inner result.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Spaces anywhere between tokens.",
            "Multi-digit numbers.",
            "Leading minus on a group: '-(2+3)'.",
            "Nested parentheses: '((1))'.",
            "Expression that is a single number.",
            "Empty groups are not given; still reset num on '(' so stale digits cannot leak.",
        ],
        "mistakes": [
            "Pushing only the result and forgetting the sign, so '-(1+2)' becomes +3.",
            "Popping in the wrong order: you must pop sign first if you pushed result then sign.",
            "Forgetting to add sign * num after the loop, dropping the last number.",
            "Resetting sign incorrectly inside parentheses so inner '+' is ignored.",
            "Building numbers without * 10, so 12 is treated as 1 then 2.",
            "Trying to handle '*' here; this problem is + - and parens only.",
        ],
        "takeaway": """On '(' push (result, sign) and start a new sum at 0; on ')' fold sign*inner back into the saved outer result.""",
        "alternatives": """Recursive descent: parse an expression as signed terms, and a term is a number or '(' expression ')'. Same linear scan with the call stack instead of an explicit one.""",
    },
    72: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def calculate(self, s: str) -> int:
        stack: List[int] = []
        num = 0
        op = "+"
        for i, char in enumerate(s):
            if char.isdigit():
                num = num * 10 + int(char)
            if (not char.isdigit() and char != " ") or i == len(s) - 1:
                if op == "+":
                    stack.append(num)
                elif op == "-":
                    stack.append(-num)
                elif op == "*":
                    stack.append(stack.pop() * num)
                else:
                    stack.append(int(stack.pop() / num))
                op = char
                num = 0
        return sum(stack)
""",
        "plain": """Evaluate an expression with non-negative integers, '+', '-', '*', '/', and spaces. No parentheses. '*' and '/' bind tighter than '+' and '-'. Division truncates toward zero.""",
        "pattern": """A stack of terms that are already signed. High-precedence * and / collapse immediately with the previous term. Low-precedence + and - only choose the sign of the next term, which is pushed and summed at the end.""",
        "brute": """Tokenize, then run two passes: first all * and /, then + and -. Extra lists, same idea.""",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": """Track the last operator `op` (start as '+') and the number just finished. Whenever you hit a new operator (or the end of the string), apply `op` to `num`:
- '+': push num
- '-': push -num
- '*': push pop() * num
- '/': push int(pop() / num) to truncate toward zero

Then set op to the operator you just saw and reset num. Spaces are skipped for parsing but the end-of-string check still flushes the last number. The answer is the sum of the stack.""",
        "why": """After expanding '-', every expression is a sum of terms, and a term is a product/quotient chain. Applying * and / immediately reduces a term to one integer. '+' and '-' only start a new term (positive or negative). No parentheses means you never need a second scope.""",
        "walkthrough": """s = '3+2*2-8/3'

op starts as '+'.
- finish 3 with op '+': push 3. stack=[3]. op='+'
- finish 2 with op '+': push 2. stack=[3,2]. op='*'
- finish 2 with op '*': pop 2, push 4. stack=[3,4]. op='-'
- finish 8 with op '-': push -8. stack=[3,4,-8]. op='/'
- finish 3 with op '/': pop -8, int(-8/3)=int(-2.666)=-2. stack=[3,4,-2]

sum = 5. Check: 3 + 4 - 2 = 5, and 8/3 truncates to 2.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Spaces around operators.",
            "Division truncating toward zero, including negative terms from a prior minus.",
            "A trailing number with no operator after it.",
            "Single number.",
            "Mix of * and / in a chain: they apply left to right because each collapses immediately.",
        ],
        "mistakes": [
            "Using //, which floors negatives (int(-3/2) is -1; -3//2 is -2).",
            "Applying + as eagerly as *, which breaks precedence.",
            "Not flushing the last number when the string ends on a digit.",
            "Forgetting that '-' pushes a negative term rather than subtracting later from a running total incorrectly with * mixed in.",
        ],
        "takeaway": """Push signed terms for + and -; collapse the top term immediately for * and /; sum the stack.""",
    },
    73: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        for digit in num:
            while k and stack and stack[-1] > digit:
                stack.pop()
                k -= 1
            stack.append(digit)
        if k:
            stack = stack[:-k]
        result = "".join(stack).lstrip("0")
        return result if result else "0"
""",
        "plain": """Delete exactly k digits from a number given as a string so the remaining digits stay in order and form the smallest possible integer. Leading zeros in the result collapse, and an empty remainder is '0'.""",
        "pattern": """Monotonic increasing stack of digits. A descent (a larger digit followed by a smaller one) is a place where removing the peak shrinks the number the most at that significance.""",
        "brute": """Try every subset of k deletions, compare the remaining strings. C(n, k) candidates.""",
        "brute_complexity": ("O(C(n, k) * n)", "O(n)"),
        "optimal": """Scan left to right, building an increasing digit stack. While we still have deletions and the top digit is greater than the current digit, pop the top (remove that peak) and spend one deletion. Then push the current digit. If deletions remain after the scan, the digits are non-decreasing, so the largest values sit at the end: drop the last k digits. Strip leading zeros; if nothing remains, return '0'.""",
        "why": """The leftmost position where a digit is greater than a later digit is the highest-place-value improvement you can make with one deletion. The stack invariant 'digits never decrease' means every remaining inversion has been removed as far as k allows. Pops discover a previous digit that is a local left peak relative to the new smaller digit.""",
        "walkthrough": """num = '4312', k = 2

- '4': stack=['4']
- '3': 4 > 3, pop 4, k=1. push 3. stack=['3']
- '1': 3 > 1, pop 3, k=0. push 1. stack=['1']
- '2': k=0, just push. stack=['1','2']

'12'. The two pops removed the high place-value peaks 4 and 3. If the input were already increasing, say '1234' k=2, the loop never pops and we slice off '3' and '4' -> '12'.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "k equals the length: answer is '0'.",
            "Leading zeros after deletion: '10200' k=1 -> '200'.",
            "Already the smallest increasing number: delete from the tail.",
            "All zeros.",
        ],
        "mistakes": [
            "Returning an empty string instead of '0'.",
            "Not stripping leading zeros.",
            "Forgetting to spend leftover k on the suffix.",
            "Using >= and removing a needed equal digit that does not improve the number (usually you only pop on strict '>').",
        ],
        "takeaway": """Delete left peaks to keep digits increasing; leftover deletions eat the suffix; then strip zeros.""",
    },
    74: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        stack: List[int] = []
        third = float("-inf")
        for value in reversed(nums):
            if value < third:
                return True
            while stack and stack[-1] < value:
                third = stack.pop()
            stack.append(value)
        return False
""",
        "plain": """Decide whether the array contains three indices i < j < k with nums[i] < nums[k] < nums[j] — a small value, then a later larger peak, then a middle value in between. Equality does not count.""",
        "pattern": """Scan right to left with a monotonic decreasing stack of candidates for the peak ak's neighbor. A pop promotes a value into `third`, the best (largest) candidate for nums[k] (the '2' in 132). The current value is a candidate for nums[j] (the '3'). A later (leftward) value smaller than `third` is nums[i] (the '1').""",
        "brute": """Triple loop over i < j < k. O(n^3). Slightly better: for each j, track the minimum to the left and scan the right for a value in (left_min, nums[j]). O(n^2).""",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": """Initialize third = -inf and an empty stack. Walk from the right end:

Invariant: the stack is strictly decreasing from bottom to top and holds values to the right of the current index that are still candidates for a '3' (nums[j]). `third` is the largest value we have popped, hence a '2' (nums[k]) that sits to the right of some larger '3'.

- If the current value is < third, it can be the '1' for that already-chosen '2' and '3'. Return True.
- While the stack top is smaller than the current value, pop it into third. Those pops are exactly 'current is a '3' and the popped value is a '2' to its right'. Keep the last pop; it is the largest such '2', which is the most permissive target for a future '1'.
- Push the current value as a new '3' candidate.

Never pop on equals, and compare strictly, matching the strict 132 inequalities.""",
        "why": """Fix the pair (j, k) greedily from the right. Among all k to the right of a candidate j, the useful nums[k] are those less than nums[j]; the largest of those is the easiest for some i < j to undercut. The decreasing stack maintains possible nums[j] from the right. When a new larger value appears, everything smaller on the stack is a legal nums[k] for that new peak; popping them updates `third`. Scanning leftward then searches for nums[i] < third, which automatically satisfies i < j because j was to the right when third was set.

Pop discovers: a value smaller than the current peak and to its right — a candidate ak. We keep the maximum such ak in `third`.""",
        "walkthrough": """nums = [6, 3, 5, 4]  (pattern 3,5,4)

Start at the right, third=-inf, stack=[]

value=4: 4 < -inf? no. stack empty, push. stack=[4], third=-inf
value=5: 5 < -inf? no. stack top 4 < 5, pop, third=4. push 5. stack=[5]
value=3: 3 < 4? yes. Return True.

The pop of 4 is the discovery: 5 is aj, 4 is ak. Then 3 is ai.

Counterexample [6, 5, 4]: each push finds a smaller top, so the while never pops, third stays -inf, no 132.

Equals: [1, 2, 1] pops 1 into third when seeing 2, then the left 1 is not < 1, correctly False.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Fewer than 3 elements: False.",
            "Strictly increasing or strictly decreasing: False.",
            "Duplicates: all equal is False; need strict inequalities.",
            "Negative numbers; third must start at -inf, not 0.",
            "The '1' can be far left; we only compare against the best '2', not every k.",
        ],
        "mistakes": [
            "Scanning left to right with the same logic; the '2' must come from the right of the '3'.",
            "Starting third at 0, which breaks arrays of negatives.",
            "Using <= in the while, which can treat equals as a 132.",
            "Keeping the smallest popped value instead of the last/largest, which makes the '1' harder to find and can miss a pattern.",
            "Looking for i < j < k with nums[i] < nums[j] < nums[k] (a 123), which is a different pattern.",
        ],
        "takeaway": """Right-to-left: pop smaller right-hand values into the best '2'; the current value is a '3'; a later smaller value is the '1'.""",
        "alternatives": """For each j, maintain prefix minima on the left and a tree/set of values on the right to query whether any k sits in (prefix_min, nums[j]). O(n log n). The monotonic stack is O(n) and the expected interview solution.""",
    },
    75: {
        "imports": "from typing import List, Dict",
        "helpers": "",
        "code": """class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        next_greater: Dict[int, int] = {}
        stack: List[int] = []
        for value in nums2:
            while stack and stack[-1] < value:
                next_greater[stack.pop()] = value
            stack.append(value)
        return [next_greater.get(value, -1) for value in nums1]
""",
        "plain": """nums1 is a subset of nums2, and nums2 has distinct values. For each value in nums1, find the first strictly larger value that appears to its right in nums2. If none, use -1.""",
        "pattern": """Next greater element on nums2, stored in a map. Monotonic decreasing stack of values still waiting for a greater neighbor. A pop discovers that the current value is the next greater of the popped value.""",
        "brute": """For each nums1 value, locate it in nums2, then scan right. O(n * m).""",
        "brute_complexity": ("O(n * m)", "O(1)"),
        "optimal": """Scan nums2 once. Keep a decreasing stack. When the current value is greater than the top, pop and record current as that top's next greater. After the scan, leftover stack values have none. Then map each nums1 value through the dictionary, defaulting to -1.""",
        "why": """Because values are unique, a map from value to next greater is enough; we never need indices. The decreasing invariant means we only pop when we have found the nearest greater to the right: anything between was smaller and would have been a closer candidate if it were greater.""",
        "walkthrough": """nums2 = [2, 5, 3, 6], nums1 = [3, 2]

- 2: push. stack=[2]
- 5: 2 < 5, pop 2, next[2]=5. push 5. stack=[5]
- 3: 5 < 3? no. push 3. stack=[5, 3]
- 6: 3 < 6, next[3]=6; 5 < 6, next[5]=6. stack=[6]

Lookup: 3 -> 6, 2 -> 5. Answer [6, 5]. 6 never popped, would be -1 if queried.""",
        "complexity": ("O(n + m)", "O(n)"),
        "edges": [
            "nums1 equal to nums2.",
            "The last of nums2 is always -1.",
            "Strictly decreasing nums2: all -1.",
            "Single-element arrays.",
        ],
        "mistakes": [
            "Building next greater on nums1 instead of nums2.",
            "Returning the index instead of the value.",
            "Popping on <= when the problem asks for strictly greater.",
        ],
        "takeaway": """Compute next greater on the long array with a decreasing stack, then answer queries from a map.""",
    },
    76: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [-1] * n
        stack: List[int] = []
        for i in range(2 * n):
            idx = i % n
            while stack and nums[stack[-1]] < nums[idx]:
                answer[stack.pop()] = nums[idx]
            if i < n:
                stack.append(idx)
        return answer
""",
        "plain": """For each index, find the next strictly greater value walking to the right, wrapping around the array as a circle. If the whole circle has nothing greater, that index is -1.""",
        "pattern": """Same decreasing index stack as linear next-greater, but the scan is length 2n so each element can see the prefix to its left as if it sat on the right. Push only on the first pass to avoid duplicate indices.""",
        "brute": """From each i, walk up to n-1 steps around the circle. O(n^2).""",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": """Initialize answer to -1. Iterate i from 0 to 2n-1 with idx = i % n. Pop while nums[idx] is strictly greater than nums[stack top]; the current value is that index's next greater, wrapping if i >= n. Push idx only when i < n. The second lap only fills answers; it does not enqueue indices again.""",
        "why": """A circular next-greater of i is the next greater in nums[i+1:] + nums[:i]. Doubling the scan concatenates those two pieces. After one full pass every index is on the stack or already answered; the second pass supplies wrap-around greater values. Pops still discover the nearest greater because the stack remains decreasing in value.""",
        "walkthrough": """nums = [2, 1, 3], n=3, scan 6 steps.

i=0 idx=0 val=2: push 0. stack=[0]
i=1 idx=1 val=1: 2<1? no. push 1. stack=[0,1]
i=2 idx=2 val=3: 1<3, answer[1]=3; 2<3, answer[0]=3. push 2. stack=[2]
i=3 idx=0 val=2: 3<2? no. no push
i=4 idx=1 val=1: no
i=5 idx=2 val=3: no (we do not push 2 again)

answer = [3, 3, -1]. 3 is the maximum so it stays -1 even after wrapping.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Single element: [-1].",
            "All equal: all -1.",
            "The unique maximum is -1.",
            "Strictly increasing: last element wraps to nums[0] if nums[0] is greater, else -1; here last wraps only if some left value is greater.",
        ],
        "mistakes": [
            "Pushing on the second lap, which can overwrite answers or cycle.",
            "Looping only n times, which misses wrap-around.",
            "Using <= and treating equals as greater.",
        ],
        "takeaway": """Circular next greater is a 2n decreasing-stack scan; push indices only once.""",
    },
    77: {
        "imports": "from typing import List, Tuple",
        "helpers": "",
        "code": """class StockSpanner:
    def __init__(self):
        self.stack: List[Tuple[int, int]] = []

    def next(self, price: int) -> int:
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span
""",
        "plain": """A stream of daily prices arrives one at a time. The span of today is how many consecutive days ending today all have price <= today's price. Return that span for each new price, including today.""",
        "pattern": """Online next-greater to the left, implemented as a monotonic decreasing stack of (price, span). Popping a cheaper-or-equal day absorbs its already-computed span so we do not walk those days again.""",
        "brute": """Store every price and, on each next, walk backward until a higher price. Amortized still bad if prices climb.""",
        "brute_complexity": ("O(n) per query worst", "O(n)"),
        "optimal": """Stack holds strictly decreasing prices (bottom is the most recent previous price that is still above later ones). On a new price, pop every top with price <= today, adding those tops' spans into today's span (start from 1 for today). Then push (today_price, today_span). The new top below, if any, is the first previous day that is strictly more expensive, which is where the consecutive run must stop.""",
        "why": """If a previous day is <= today, it belongs in today's span, and so does everything that day already spanned, because those days were <= that day hence <= today. A pop discovers a consecutive block of days that can be folded into the new span in O(1). Each day is pushed once and popped once across the whole stream.""",
        "walkthrough": """prices: 40, then 30, then 35, then 50

40: stack empty, span=1. stack=[(40,1)]
30: 40 <= 30? no. span=1. stack=[(40,1),(30,1)]
35: 30 <= 35, pop, span=1+1=2. 40 <= 35? no. push (35,2).
    35's span covers itself and the 30 day.
50: 35 <= 50, pop, span=1+2=3; 40 <= 50, pop, span=3+1=4.
    span=4, the whole history.

Without stored spans we would rescan 30 and 40 separately; the pop adds them in chunks.""",
        "complexity": ("O(1) amortized per next", "O(n)"),
        "edges": [
            "First price always spans 1.",
            "Strictly decreasing stream: every span is 1.",
            "Equal prices: span includes the ties because of <=.",
            "A new record high spans the entire history.",
        ],
        "mistakes": [
            "Using < instead of <=, which excludes equal-price days from the span.",
            "Storing only prices and not spans, then still needing to count popped days one by one (works but slower to write and easy to off-by-one).",
            "Resetting the stack instead of keeping previous higher prices.",
        ],
        "takeaway": """A decreasing stack of (price, span) lets today's span swallow every consecutive cheaper-or-equal block in amortized O(1).""",
    },
    78: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        mod = 10**9 + 7
        n = len(arr)
        previous = [-1] * n
        stack: List[int] = []
        for i, value in enumerate(arr):
            while stack and arr[stack[-1]] >= value:
                stack.pop()
            previous[i] = stack[-1] if stack else -1
            stack.append(i)

        next_smaller = [n] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and arr[stack[-1]] > arr[i]:
                stack.pop()
            next_smaller[i] = stack[-1] if stack else n
            stack.append(i)

        total = 0
        for i, value in enumerate(arr):
            left = i - previous[i]
            right = next_smaller[i] - i
            total = (total + value * left * right) % mod
        return total
""",
        "plain": """Sum the minimum of every contiguous subarray, modulo 10^9+7. Overlapping subarrays all count, so a small value in the middle contributes to many subarrays.""",
        "pattern": """Contribution counting with previous/next smaller. For each index i, if you know how far you can stretch left and right while arr[i] remains the chosen minimum, you can add arr[i] * left_count * right_count. A monotonic increasing stack finds those bounds. Equals must be assigned to exactly one side so a duplicate minimum is not counted twice.""",
        "brute": """For every L, R compute the min of arr[L..R] and add it. O(n^2) with a running min.""",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": """Two monotonic-stack passes.

Previous strictly smaller: scan left to right, pop while top >= arr[i]. The remaining top is the nearest index to the left with a strictly smaller value, or -1. Distance left = i - previous[i] is the number of starting positions where arr[i] is still the min, treating equals on the left as belonging to i.

Next smaller-or-equal: scan right to left, pop while top > arr[i] (strict). The remaining top is the nearest index to the right with value <= arr[i], or n. Distance right = next[i] - i. Equals on the right belong to that later index, not to i.

Contribution of i is arr[i] * left * right. Sum mod 10^9+7.

The split is the equals rule: strict on the left, non-strict on the right (the sides can be swapped, but not both strict and not both non-strict).""",
        "why": """Every subarray has a leftmost minimum (when ties exist). Giving i all equal values on its left and stopping before an equal on its right makes i the unique owner of subarrays whose minimum is that tied value and whose chosen representative is i. Then the cartesian product of valid left starts and valid right ends is exactly the subarrays where arr[i] is that owner.

Pop in the first pass discovers that the current value is a new stricter minimum, so previous candidates cannot bound it. Pop in the second pass discovers the nearest smaller-or-equal to the right.""",
        "walkthrough": """arr = [2, 4, 2]. Subarray mins: [2], [2,4]=2, [2,4,2]=2, [4], [4,2]=2, [2]. Sum=14.

Previous strictly smaller:
i=0: prev=-1
i=1: 2 < 4, prev=0
i=2: pop 1 (4>=2), pop 0 (2>=2), prev=-1

Next smaller-or-equal:
i=2: next=3
i=1: 2 <= 4, next=2
i=0: skip 4, stop at equal 2 at index 2, next=2

contrib[0] = 2 * (0-(-1)) * (2-0) = 2*1*2 = 4
contrib[1] = 4 * (1-0) * (2-1) = 4
contrib[2] = 2 * (2-(-1)) * (3-2) = 6
total 14.

If both sides were strict, index 0 and index 2 would both claim [2,4,2] and the sum would be 16.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "All equal: each value owns a triangular number of subarrays on one side; the formula must still hit n(n+1)/2 * value.",
            "Strictly increasing: each element's left is 1 (only itself) except as previous smaller allows longer left... actually previous is always i-1, left=1; right extends to n.",
            "Single element.",
            "Large products: take modulo after each contribution; Python ints are unbounded but the spec requires mod 10^9+7.",
        ],
        "mistakes": [
            "Using strict smaller on both sides, double-counting or dropping tied subarrays.",
            "Using non-strict on both sides, double-counting ties.",
            "Off-by-one on distances: left is i - prev, not i - prev - 1 (prev is exclusive).",
            "Forgetting the modulo.",
            "Sentinels stored as 0 in the array rather than -1 / n, colliding with a real 0 value if you stored values instead of indices.",
        ],
        "takeaway": """arr[i] contributes to left*right subarrays; find previous strictly smaller and next smaller-or-equal so ties have one owner.""",
        "alternatives": """One increasing stack with sentinels, adding a bar's contribution when it is popped (the current index is then its next smaller). Same equals convention applies. DP with a stack of (value, count) also works.""",
    },
    79: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for char in s:
            if stack and stack[-1] == char:
                stack.pop()
            else:
                stack.append(char)
        return "".join(stack)
""",
        "plain": """Repeatedly delete any two adjacent equal letters until none remain. Deletions can cascade: after a pair vanishes, the new neighbors might also match.""",
        "pattern": """The remaining prefix is a stack with no two consecutive equals at the top. A new letter either cancels the top or becomes the new top.""",
        "brute": """Scan with a string builder, and whenever you delete, restart from the beginning. Quadratic copying.""",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": """For each character, if it equals the stack top, pop (the pair is gone). Otherwise push. Cascades are automatic: after a pop, the next character compares against the new top.""",
        "why": """Any two adjacent equals should disappear, and only the most recently unmatched letter can participate in the next pair. That is LIFO. Each character is pushed and popped at most once.""",
        "walkthrough": """s = 'abbaca'

- a: push. ['a']
- b: push. ['a','b']
- b: equals top, pop. ['a']
- a: equals top, pop. []
- c: push. ['c']
- a: push. ['c','a']

'ca'. The inner 'bb' vanished, then the two 'a's became adjacent and vanished too.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "No duplicates: the string is unchanged.",
            "Entire string cancels to empty.",
            "Odd-length run of the same letter leaves one copy.",
            "Single character.",
        ],
        "mistakes": [
            "Removing a whole run at once when the problem only removes pairs (three 'a's should become one 'a').",
            "Using two pointers on a string you are shrinking without care, missing a cascade.",
            "Comparing to stack[-1] without checking the stack is non-empty.",
        ],
        "takeaway": """Adjacent pair deletion is a stack: equal to the top means pop, else push.""",
    },
    80: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def exclusiveTime(self, n: int, logs: List[str]) -> List[int]:
        exclusive = [0] * n
        stack: List[int] = []
        prev_time = 0
        for log in logs:
            raw_id, kind, raw_time = log.split(":")
            func_id = int(raw_id)
            timestamp = int(raw_time)
            if kind == "start":
                if stack:
                    exclusive[stack[-1]] += timestamp - prev_time
                stack.append(func_id)
                prev_time = timestamp
            else:
                exclusive[stack.pop()] += timestamp - prev_time + 1
                prev_time = timestamp + 1
        return exclusive
""",
        "plain": """n functions run on a single-threaded CPU. Logs are chronological start/end events of the form 'id:start:t' or 'id:end:t' with integer timestamps. Exclusive time of a function is the number of time units it actually runs, not counting time spent in callees it invoked. Nested and even recursive calls of the same id are allowed. Return exclusive time for ids 0..n-1.""",
        "pattern": """The call stack of function ids. Only the top of the stack owns the CPU. A start pauses the parent; an end finishes the top and resumes the parent. The trick is that timestamps are inclusive integer instants, so start and end credit different half-open ranges.""",
        "brute": """Expand each log into a timeline array of length last_timestamp+1 and mark which function owns each unit. Fine for tiny times, wasteful and awkward when timestamps are large.""",
        "brute_complexity": ("O(T + L)", "O(T)"),
        "optimal": """Parse logs in order. `stack` holds the active call chain (function ids). `prev_time` is the first timestamp not yet credited.

On start at t:
- The current top (if any) ran through [prev_time, t): add t - prev_time to that id. It does not run at t; the child starts at t.
- Push the new id.
- Set prev_time = t.

On end at t:
- The current top ran through [prev_time, t], inclusive: add t - prev_time + 1 to that id, then pop.
- The next unit after t is free for the parent, so prev_time = t + 1.

Because the job is single-threaded, there is always at most one running function, and ends match starts in LIFO order.""",
        "why": """Exclusive time is wall-clock while a function is the stack top. Switching on start gives the parent the half-open interval before t. Ending is inclusive because the end event occupies timestamp t. Moving prev_time to t+1 after an end prevents double-counting that instant when the parent resumes. Recursion is just the same id appearing twice on the stack; pops still charge the correct frame.

A pop (end) discovers how long the finishing frame ran since it last gained the CPU. A start does not pop; it only charges the paused parent.""",
        "walkthrough": """n = 3, logs =
  0:start:0
  1:start:2
  2:start:3
  2:end:4
  1:end:6
  0:end:7

Timeline units 0..7: 0,0,1,2,2,1,1,0

start 0 @0: stack=[0], prev=0
start 1 @2: exclusive[0] += 2-0=2. stack=[0,1], prev=2
start 2 @3: exclusive[1] += 3-2=1. stack=[0,1,2], prev=3
end   2 @4: exclusive[2] += 4-3+1=2. stack=[0,1], prev=5
end   1 @6: exclusive[1] += 6-5+1=2. stack=[0], prev=7   (f1 total 1+2=3)
end   0 @7: exclusive[0] += 7-7+1=1. stack=[], prev=8   (f0 total 2+1=3)

Answer [3, 3, 2]. Note prev_time jumped to 5 after f2 ended, so f1 did not receive timestamp 4 (that belonged to f2) and did receive 5 and 6.""",
        "complexity": ("O(L)", "O(n + depth)"),
        "edges": [
            "A function that starts and ends with no children: duration is end-start+1.",
            "Sequential functions (one fully ends before the next starts): prev_time after end is t+1, which equals the next start, so the parent (none) is not credited a gap.",
            "Recursive calls with the same id on the stack twice.",
            "A child that occupies the entire remaining window of its parent.",
            "n functions where some ids never appear: those stay 0.",
        ],
        "mistakes": [
            "Using t - prev_time for both start and end, dropping the inclusive end unit.",
            "Setting prev_time = t after an end, which double-counts timestamp t for the parent.",
            "Storing timestamps on the stack instead of ids, then losing which function to charge.",
            "Assuming ids on the stack are unique and using a set.",
            "Parsing 'id:start:t' by splitting on ':' and forgetting that kind is the middle token.",
            "Adding n as the length of logs instead of the number of function ids.",
        ],
        "takeaway": """Charge the stack top on every event: start credits [prev, t) to the parent; end credits [prev, t] to the child and resumes at t+1.""",
    },
}
