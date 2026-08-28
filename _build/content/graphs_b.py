"""Content for sprints 188-205."""

PROBLEMS = {
    188: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        target = len(graph) - 1
        result: List[List[int]] = []
        path: List[int] = [0]

        def dfs(node: int) -> None:
            if node == target:
                result.append(path.copy())
                return
            for nxt in graph[node]:
                path.append(nxt)
                dfs(nxt)
                path.pop()

        dfs(0)
        return result
""",
        "plain": "A directed acyclic graph is given as an adjacency list: graph[i] lists the nodes you can step to from i. Nodes are 0 through n-1. Collect every directed path that starts at 0 and ends at n-1. Because the graph is a DAG, a path cannot loop, so you never need a global visited set; you only need the current path.",
        "pattern": "DAG DFS with backtracking. The live path list is the spine from the source. Hitting the sink copies that spine into the answer; popping restores the prefix for the next outgoing edge. Sharing nodes across different paths is allowed, so do not mark a node as globally spent.",
        "brute": "BFS of partial paths: enqueue every prefix starting from [0], and whenever the last node is the sink, record a copy. Same exponential output, but every prefix is a new list, so memory is worse than a single backtracking buffer.",
        "brute_complexity": ("O(2^n * n)", "O(2^n * n)"),
        "optimal": "Start path as [0] and DFS from 0. If the current node is n-1, append path.copy() to the result and return. Otherwise try each neighbor: push it, recurse, pop. The DAG guarantee means you cannot spin forever, and every source-to-sink walk is generated exactly once in the order of the adjacency lists.",
        "why": "Every source-to-sink route is a unique sequence of DAG edges. Extending the path by one neighbor enumerates those sequences without missing a branch. Copying at the sink freezes a complete route; popping is the invariant that the list always equals the nodes on the current recursion stack.",
        "walkthrough": "graph = [[1, 2], [3], [3], []] so n-1 is 3. Path starts [0]. From 0 take 1: [0,1], then 3: [0,1,3] is a sink, copy it, pop 3 then 1. From 0 take 2: [0,2], then 3: [0,2,3], copy. Result [[0,1,3],[0,2,3]]. If 1 also pointed at 2, a third path [0,1,2,3] would appear because 1 is not globally marked visited.",
        "complexity": ("O(2^n * n)", "O(n)"),
        "edges": [
            "n = 1: the only path is [0]",
            "A node with no outgoing edges that is not the sink simply dies; it contributes no path",
            "Many overlapping routes that share prefixes",
            "A complete DAG from 0 to n-1 produces exponentially many paths",
        ],
        "mistakes": [
            "Using a global visited set, which drops valid paths that reuse a node on a different route",
            "Appending the path object itself instead of path.copy(), so later pops corrupt stored answers",
            "Forgetting to pop after the recursive call",
        ],
        "takeaway": "On a DAG, path enumeration is backtracking: copy at the sink, pop on the way up, and never globally consume a node.",
        "alternatives": "Iterative BFS of path lists works and naturally produces paths in increasing length, but allocates a new list per prefix. Recursion with a shared buffer is the usual interview write-up.",
    },
    189: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findCheapestPrice(
        self,
        n: int,
        flights: List[List[int]],
        src: int,
        dst: int,
        k: int,
    ) -> int:
        inf = 10**18
        dist = [inf] * n
        dist[src] = 0
        for _ in range(k + 1):
            nxt = dist[:]
            for frm, to, price in flights:
                if dist[frm] + price < nxt[to]:
                    nxt[to] = dist[frm] + price
            dist = nxt
        return -1 if dist[dst] >= inf else dist[dst]
""",
        "plain": "n cities and directed flights [from, to, price]. Find the cheapest way from src to dst that uses at most k stops, meaning at most k+1 edges. If no such route exists, return -1. A cheaper route that takes more stops than allowed does not count.",
        "pattern": "Constrained shortest path. Bellman-Ford with exactly k+1 relaxation rounds is the clean fit: round i only considers paths with at most i edges. Dijkstra also works if the state is (cost, city, hops_used), but the extra hop dimension is easy to get wrong. Because k is small, layered Bellman-Ford is the interview default.",
        "brute": "DFS or Dijkstra without a hop cap, then reject paths that used too many stops, or DFS every walk with a remaining-stop counter. Both explode on dense graphs and need extra care not to loop.",
        "brute_complexity": ("O(n^k)", "O(n)"),
        "optimal": "Let dist[u] be the cheapest known cost to u using the edges allowed so far. dist[src] = 0, others infinite. Repeat k+1 times: snapshot nxt = dist[:], then for every flight frm->to, if dist[frm] + price improves nxt[to], write it into nxt, not into dist. After the round, dist = nxt. Using the snapshot is what limits each round to one extra edge. If dist[dst] is still infinite, return -1.",
        "why": "After r snapshot-rounds, dist[u] is the min cost of a walk from src to u with at most r edges. That is exactly Bellman-Ford's layer invariant, and k stops means at most k+1 flights. Relaxing against the previous array (not the array being written) prevents a single round from chaining two flights and secretly using extra hops. Prices are nonnegative, so there is no negative-cycle concern; we stop after k+1 rounds on purpose, not when the array stabilizes.",
        "walkthrough": "n=4, src=0, dst=2, k=1, flights 0->1 price 100, 1->2 price 100, 0->2 price 500, 0->3 price 50, 3->2 price 50. Start dist [0, inf, inf, inf]. Round 1 (one edge): 0->1 becomes 100, 0->2 becomes 500, 0->3 becomes 50. Round 2 (two edges, k=1 stop): 1->2 offers 200, 3->2 offers 100, so dst drops to 100. Direct 500 loses. A hypothetical 0->1->...->2 with three edges would need a third round and is illegal here. Answer 100.",
        "complexity": ("O(k * E)", "O(n)"),
        "edges": [
            "src == dst: cost 0 with zero flights, even if k is 0",
            "k = 0: only a direct flight src->dst can win",
            "Cheapest unbounded path uses more than k+1 edges and must be ignored",
            "Unreachable dst after k+1 rounds returns -1",
            "Multiple flights between the same pair; take whatever the relaxations keep",
        ],
        "mistakes": [
            "Relaxing in place on one array so one round chains several flights and exceeds k stops",
            "Looping k times instead of k+1 (k stops means k+1 edges)",
            "Running Dijkstra on city-only state, which can settle a cheap-but-hop-heavy path first and skip a legal cheaper-within-k route",
            "Returning inf instead of -1",
        ],
        "takeaway": "A hop limit is Bellman-Ford with k+1 snapshot rounds; copy the distance array each round so one pass equals one extra edge.",
        "alternatives": "Dijkstra on state (city, hops_used) with a min-heap of cost. Dist[city][hops] is the extra memory. Correct if you do not skip a city just because a cheaper cost arrived with more hops already used. Bellman-Ford is shorter to write when k is the constraint.",
    },
    190: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        blocked = set(deadends)
        start = "0000"
        if start in blocked:
            return -1
        queue: deque[tuple[str, int]] = deque([(start, 0)])
        seen = {start}
        while queue:
            combo, turns = queue.popleft()
            if combo == target:
                return turns
            for i in range(4):
                digit = int(combo[i])
                for delta in (1, -1):
                    nxt_digit = (digit + delta) % 10
                    nxt = combo[:i] + str(nxt_digit) + combo[i + 1 :]
                    if nxt not in seen and nxt not in blocked:
                        seen.add(nxt)
                        queue.append((nxt, turns + 1))
        return -1
""",
        "plain": "A four-wheel lock shows digits 0000 through 9999. From any display you may roll one wheel one step forward or back (9 wraps to 0). Some codes are dead ends and must never be landed on, including the start if it is listed. Return the fewest rolls to reach the target, or -1 if it is impossible.",
        "pattern": "Unweighted shortest path on an implicit graph: 10^4 nodes, each with 8 neighbors (four wheels times two directions). BFS from 0000, skipping dead ends and already-seen codes.",
        "brute": "DFS or recursive search of roll sequences. Without a distance map you do not know you have the shortest, and the 8-way branching is huge. You could Dijkstra with unit weights, which is BFS in disguise and slower.",
        "brute_complexity": ("O(8^d)", "O(10^4)"),
        "optimal": "Put dead ends in a set. If 0000 is dead, return -1. BFS triples (code, turns) from 0000, marking a code seen when you enqueue it. For each of the four positions, produce the wrap-around plus-one and minus-one neighbors. First time you dequeue the target, turns is the answer. Empty queue means impossible.",
        "why": "Every roll costs one, so the first time BFS reaches a code it has used the minimum rolls. Seen plus dead-end skips prevent revisiting a 4-digit string; with unit edges that is safe. Wrap-around is modular arithmetic on a single digit, not on the integer value of the code.",
        "walkthrough": "target '0002', deadends empty. Dequeue '0000' at 0 turns; not the target. Eight neighbors include '0001' (last wheel +1) and '0009' (last wheel -1), both enqueued at 1. Dequeue '0001'; last wheel +1 produces '0002' at 2 turns. Dequeue '0002' and return 2. If instead deadends contained '0001', that code would never enter the queue and the search would wrap the other way: 0000->0009->0008->...->0002 in 8 turns. If '0000' itself is dead, return -1 before searching.",
        "complexity": ("O(10^4)", "O(10^4)"),
        "edges": [
            "target is 0000 and not a dead end: answer 0",
            "0000 is in deadends: answer -1 even if target is 0000",
            "target itself is a dead end: unreachable, -1",
            "Wheel wrap 0<->9",
        ],
        "mistakes": [
            "Forgetting % 10 so 9+1 becomes 10 instead of 0",
            "Not treating 0000 as a dead end when it is listed",
            "Marking visited only on dequeue, which floods the queue with duplicate codes",
            "Mutating the string as a list of ints then joining wrong",
        ],
        "takeaway": "Lock wheels are an implicit 8-regular graph on 10000 nodes; BFS from 0000 with a dead-end set is the shortest sequence of rolls.",
        "alternatives": "Bidirectional BFS from 0000 and from target, meeting in the middle, same complexity, sometimes fewer expansions.",
    },
    191: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        n = len(rooms)
        seen = {0}
        stack = [0]
        while stack:
            room = stack.pop()
            for key in rooms[room]:
                if key not in seen:
                    seen.add(key)
                    stack.append(key)
        return len(seen) == n
""",
        "plain": "There are n rooms, 0 through n-1. Room i holds a list of keys to other rooms. You begin inside room 0 and may enter a room only if you have already picked up its key. Decide whether you can eventually stand in every room.",
        "pattern": "Reachability on a directed graph: rooms are nodes, keys are outgoing edges. Start at 0, DFS or BFS, succeed if the visited set has size n. You do not need the keys in a room you cannot enter.",
        "brute": "Try every permutation of rooms after 0 and check whether each next room's key appeared in an earlier room. Factorial and pointless once you see it is ordinary graph search.",
        "brute_complexity": ("O(n!)", "O(n)"),
        "optimal": "Seen starts with 0, stack with 0. While the stack is nonempty, pop a room and for each key it holds, if that room is new, mark it seen and push. At the end, compare len(seen) with n. BFS with a queue is identical; order does not matter because the question is only reachability.",
        "why": "A room is enterable iff some already-entered room contained its key, which is exactly following a directed edge from the reachable set. The visited set is the closure of 0 under 'has a key to'. All rooms reachable iff that closure is the full vertex set.",
        "walkthrough": "rooms = [[1, 3], [2], [1], []]. Start 0, keys 1 and 3. Enter 1, pick up 2. Enter 3, pick up nothing. Enter 2, pick up 1 (already seen). seen = {0,1,3,2}, size 4, true. If rooms = [[1], [2], [], [0]], you reach 0,1,2 and never collect a key to 3, false.",
        "complexity": ("O(n + E)", "O(n)"),
        "edges": [
            "n = 1: already in the only room, true even if it holds leftover keys",
            "Room 0 holds no keys and n > 1: false",
            "Keys that point at already-open rooms",
            "A later room holds the only key to an earlier-looking index you skipped; search still finds it if some path reaches that later room",
        ],
        "mistakes": [
            "Assuming rooms are visited in index order 0,1,2,... instead of following keys",
            "Forgetting to start with room 0 already visited, then 'finding' a key to 0 and double-counting",
            "Treating the graph as undirected",
        ],
        "takeaway": "Keys-and-rooms is directed reachability from 0; visit every node you can unlock and check the count.",
    },
    192: {
        "imports": "from collections import defaultdict\nfrom typing import Dict, List, Set",
        "helpers": "",
        "code": """class Solution:
    def calcEquation(
        self,
        equations: List[List[str]],
        values: List[float],
        queries: List[List[str]],
    ) -> List[float]:
        graph: Dict[str, List[tuple[str, float]]] = defaultdict(list)
        for (a, b), value in zip(equations, values):
            graph[a].append((b, value))
            graph[b].append((a, 1.0 / value))

        def dfs(src: str, dst: str, seen: Set[str]) -> float:
            if src == dst:
                return 1.0
            seen.add(src)
            for nei, weight in graph[src]:
                if nei in seen:
                    continue
                sub = dfs(nei, dst, seen)
                if sub != -1.0:
                    return weight * sub
            return -1.0

        answers: List[float] = []
        for a, b in queries:
            if a not in graph or b not in graph:
                answers.append(-1.0)
            else:
                answers.append(dfs(a, b, set()))
        return answers
""",
        "plain": "You are told a list of division identities a/b = value, and then asked queries c/d. If the query variables appear in the identities, return the only consistent value of that quotient; if a variable is unknown or the two are in different connected pieces, return -1.0. Equations are consistent, so any path between two variables yields the same product of edge weights.",
        "pattern": "Weighted graph: each equation a/b = v is a directed edge a->b with weight v and the reverse b->a with 1/v. A query is a path product. DFS, BFS, or Union-Find with a running ratio to the parent all work. DFS per query is the usual board solution.",
        "brute": "For each query, enumerate every simple path between the two variables and multiply weights. Correct under consistency, but you only need one path.",
        "brute_complexity": ("O(Q * V!)", "O(V + E)"),
        "optimal": "Build the bidirectional weighted adjacency list. For query [a,b], if either variable never appeared, answer -1.0. Otherwise DFS from a looking for b, multiplying the edge weight on the way back. A seen set per query avoids cycles. If a == b and a is in the graph, DFS returns 1.0 immediately.",
        "why": "If a/b = 2 and b/c = 3 then a/c = 6 because the products telescope: (a/b)*(b/c)=a/c. Walking the reverse edges inverts the ratio. Variables in different components have no chain of identities, so the product is undefined and the problem asks for -1.0. Consistency means you may stop at the first path.",
        "walkthrough": "equations a/b=2, b/c=3. Graph: a-2->b-3->c and the inverses. Query a/c: DFS a to b (weight 2) then b to c (weight 3), product 6. Query c/a: c-1/3->b-1/2->a, product 1/6. Query a/e: e is missing, -1.0. Query x/x with x unknown: -1.0, not 1.0, because x never appeared.",
        "complexity": ("O(Q * (V + E))", "O(V + E)"),
        "edges": [
            "Query of a variable by itself: 1.0 only if that variable appeared in some equation",
            "Unknown variable in a query: -1.0",
            "Two known variables in different components: -1.0",
            "A chain of many variables; product can be a small float",
        ],
        "mistakes": [
            "Returning 1.0 for a/a when a was never in the equations",
            "Forgetting reverse edges, so b/a cannot be answered from a/b",
            "Reusing a global seen set across queries",
            "Dividing the wrong way on the reverse edge (weight should be 1/v, not -v)",
        ],
        "takeaway": "Division identities are a weighted graph; a query is a path product, and missing nodes are -1, including a/a for an unknown a.",
        "alternatives": "Union-Find: parent[x] and ratio[x] meaning x = ratio[x] * parent[x]. On find, path-compress and multiply ratios. On union, connect roots with the scale implied by the new equation. Queries become one find each. Floyd-Warshall on the variable set also works for small V.",
    },
    193: {
        "imports": "from collections import defaultdict\nfrom typing import Dict, List",
        "helpers": "",
        "code": """class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        parent: Dict[str, str] = {}
        email_to_name: Dict[str, str] = {}

        def find(email: str) -> str:
            while parent[email] != email:
                parent[email] = parent[parent[email]]
                email = parent[email]
            return email

        def union(a: str, b: str) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for account in accounts:
            name = account[0]
            emails = account[1:]
            for email in emails:
                if email not in parent:
                    parent[email] = email
                email_to_name[email] = name
                union(emails[0], email)

        groups: Dict[str, List[str]] = defaultdict(list)
        for email in parent:
            groups[find(email)].append(email)

        merged: List[List[str]] = []
        for root, emails in groups.items():
            merged.append([email_to_name[root]] + sorted(emails))
        return merged
""",
        "plain": "Each account is a name followed by one or more emails. Two accounts belong to the same person if they share at least one email (transitivity applies). Merge those accounts: one name, then every distinct email sorted lexicographically. Different people may share a name, so the name is a label, not an identity key. Identity is the email graph.",
        "pattern": "Union-Find on emails, not on account indices. Union every email in an account with the account's first email. After processing, group emails by find(root), sort each group, and prefix the stored name.",
        "brute": "Treat accounts as nodes; if two accounts share an email, merge their email sets. Repeated pairwise scans are O(A^2 * emails) and messy to keep transitive. Building an email-to-accounts map plus DFS on accounts is the graph equivalent of Union-Find.",
        "brute_complexity": ("O(A^2 * M)", "O(N)"),
        "optimal": "For each account, map every email to the person's name and union all of that account's emails together. Path-compressed find. Then bucket emails by their root. Each bucket becomes [name] + sorted(emails). Order of buckets does not matter.",
        "why": "Sharing an email is an equivalence relation on emails once you close under accounts: if account X has {a,b} and Y has {b,c}, then a,b,c are one person. Union-Find maintains that closure. Names ride along because every email in a component came from accounts of the same person; the problem guarantees no two people share an email.",
        "walkthrough": "Accounts: [Ann, ann@x.com, a@x.com], [Ann, a@x.com, ann2@x.com], [Bob, bob@x.com]. First account unions ann@x.com with a@x.com. Second unions a@x.com with ann2@x.com, so all three Ann emails share a root. Bob stays separate. Sorted Ann group: a@x.com, ann2@x.com, ann@x.com. Output two lists. A fourth account [Ann, other@x.com] with no shared email stays a second Ann person.",
        "complexity": ("O(N log N)", "O(N)"),
        "edges": [
            "One account with a single email",
            "Same name on two accounts that do not share emails: two output rows",
            "A chain of accounts that only meet pairwise, still one merged person",
            "Duplicate email listed twice inside one account",
        ],
        "mistakes": [
            "Unioning by name, which wrongly merges two people named John",
            "Forgetting to sort emails in each group",
            "Leaving the name out or putting it after the emails",
            "Not unioning every email in an account to a common representative",
        ],
        "takeaway": "Merge accounts on the email graph with Union-Find; the name is only a label on the component.",
        "alternatives": "Build email -> list of account ids, then DFS/BFS on accounts that share an email. Collect emails in a set per component and sort. Same complexity, more adjacency bookkeeping.",
    },
    194: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        n = len(graph)
        color = [0] * n
        for start in range(n):
            if color[start] != 0:
                continue
            color[start] = 1
            queue: deque[int] = deque([start])
            while queue:
                node = queue.popleft()
                for nei in graph[node]:
                    if color[nei] == 0:
                        color[nei] = -color[node]
                        queue.append(nei)
                    elif color[nei] == color[node]:
                        return False
        return True
""",
        "plain": "An undirected graph is given as an adjacency list. Decide whether its vertices can be split into two groups so that every edge runs between groups, never inside one. Isolated vertices and disconnected pieces are allowed; each piece is colored on its own.",
        "pattern": "2-coloring / bipartite check. BFS or DFS from every uncolored node, painting neighbors the opposite color. A neighbor already painted the same color as the current node is an odd cycle.",
        "brute": "Assign each vertex to group A or B (2^n) and verify every edge crosses. Fine for n <= 20, not for interview n.",
        "brute_complexity": ("O(2^n * E)", "O(n)"),
        "optimal": "color[i] is 0 (unseen), 1, or -1. For each start still 0, set it to 1 and BFS. When you see a neighbor with color 0, paint the opposite and enqueue. When you see a neighbor with the same color as node, return false. After all components, return true. DFS with the same paint rule is equivalent.",
        "why": "A graph is bipartite iff it has no odd cycle. Attempting a 2-coloring fails exactly when a vertex would need both colors, which happens when an odd cycle closes. Disconnected graphs are bipartite iff every component is, so you restart at every uncolored vertex.",
        "walkthrough": "Square: graph = [[1,3],[0,2],[1,3],[0,2]]. Color 0 as 1, paint 1 and 3 as -1, then 2 as 1 from either. No clash, true. Add edge 0-2: from 0 (color 1) you see 2 already 1, false. A single odd triangle 0-1-2-0 fails on the closing edge.",
        "complexity": ("O(n + E)", "O(n)"),
        "edges": [
            "Empty graph or all isolated nodes: bipartite",
            "A single edge: bipartite",
            "Disconnected mix of even and odd cycles: false as soon as one odd cycle is found",
            "Self-loop would not be bipartite; typical inputs have none",
        ],
        "mistakes": [
            "Coloring only component 0 and ignoring the rest",
            "Using a boolean visited flag without storing which color was assigned",
            "Treating the graph as directed and only walking one direction of an undirected edge",
        ],
        "takeaway": "Bipartite means 2-colorable: paint neighbors opposite, fail on a same-color edge, restart on every component.",
        "alternatives": "Recursive DFS coloring is a few lines shorter. Union-Find variant: for each edge, union node with a 'mirror' of its neighbor; a clash if node and neighbor already share a parent.",
    },
    195: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def possibleBipartition(self, n: int, dislikes: List[List[int]]) -> bool:
        graph: List[List[int]] = [[] for _ in range(n + 1)]
        for a, b in dislikes:
            graph[a].append(b)
            graph[b].append(a)
        color = [0] * (n + 1)
        for start in range(1, n + 1):
            if color[start] != 0:
                continue
            color[start] = 1
            queue: deque[int] = deque([start])
            while queue:
                node = queue.popleft()
                for nei in graph[node]:
                    if color[nei] == 0:
                        color[nei] = -color[node]
                        queue.append(nei)
                    elif color[nei] == color[node]:
                        return False
        return True
""",
        "plain": "n people, labeled 1 through n, and a list of dislike pairs. Split everyone into two groups so that nobody sits with someone they dislike. People with no dislikes can go in either group. This is bipartite coloring on the dislike graph, not on a friendship graph.",
        "pattern": "Same 2-coloring as isBipartite. Build an undirected graph of dislikes, then BFS-color each component. An odd cycle of dislikes means three (or more) people who cannot be split into two mutual-dislike-free groups.",
        "brute": "Assign each person to group 1 or 2 and check every dislike pair crosses groups. 2^n.",
        "brute_complexity": ("O(2^n * D)", "O(n)"),
        "optimal": "Adjacency lists of size n+1 because labels are 1-based. color[0] unused. For each uncolored person 1..n, paint 1 and BFS, painting disliked neighbors the opposite color. Same-color dislike edge -> false. People never mentioned in dislikes stay color 0 until their trivial component starts, then they paint with no neighbors and succeed.",
        "why": "A dislike is an edge that must cross the cut. Two groups exist iff the dislike graph is bipartite. Friendship is irrelevant; only the forbidden pairs constrain the coloring. Odd cycles of mutual dislike are the obstruction (a,b), (b,c), (c,a) cannot sit in two groups without one pair together.",
        "walkthrough": "n=4, dislikes [1,2],[1,3],[2,4]. Color 1 as +1, so 2 and 3 as -1, then 4 opposite 2 so +1. 3 and 4 never dislike each other. True: groups {1,4} and {2,3}. Add [3,4]: 3 is -1 and 4 is +1, still ok. Add [2,3]: both -1, false (triangle 1-2-3).",
        "complexity": ("O(n + D)", "O(n + D)"),
        "edges": [
            "No dislikes: always true",
            "n people, one dislike pair: true",
            "Self-dislikes do not appear; people are 1-indexed",
            "Several disjoint dislike components",
        ],
        "mistakes": [
            "Allocating color of length n and then indexing person n (off-by-one)",
            "Building a directed dislike graph so a-b is walked only one way",
            "Confusing this with grouping friends; the edges are conflicts",
        ],
        "takeaway": "Possible bipartition is isBipartite on the dislike graph with 1-based people.",
    },
    196: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] != 0 or grid[n - 1][n - 1] != 0:
            return -1
        if n == 1:
            return 1
        dirs = (
            (-1, -1),
            (-1, 0),
            (-1, 1),
            (0, -1),
            (0, 1),
            (1, -1),
            (1, 0),
            (1, 1),
        )
        queue: deque[tuple[int, int, int]] = deque([(0, 0, 1)])
        grid[0][0] = 1
        while queue:
            row, col, dist = queue.popleft()
            for dr, dc in dirs:
                nr, nc = row + dr, col + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                    if nr == n - 1 and nc == n - 1:
                        return dist + 1
                    grid[nr][nc] = 1
                    queue.append((nr, nc, dist + 1))
        return -1
""",
        "plain": "An n by n grid of 0 (open) and 1 (blocked). Move to any of the eight adjacent cells, including diagonals, staying in bounds and on 0s. Return the length of the shortest path from (0,0) to (n-1,n-1), counting cells, not edges. If the start or end is blocked, or no path exists, return -1.",
        "pattern": "Grid BFS with 8-direction neighbors. Length is the number of cells, so the start already has length 1. Mark visited when enqueueing; you may overwrite 0 with 1 in the grid to save a separate seen matrix.",
        "brute": "DFS all open paths and keep the shortest. Exponential, and you must still track visited on the current path so you do not loop.",
        "brute_complexity": ("O(8^(n^2))", "O(n^2)"),
        "optimal": "If either corner is 1, return -1. If n is 1 and the only cell is 0, return 1. BFS from (0,0) with distance 1, marking the cell blocked. For each of 8 neighbors that are in bounds and still 0, if it is the finish return dist+1, else mark and enqueue with dist+1. Exhausting the queue is -1.",
        "why": "Unit-cost steps on an unweighted grid: first time you reach the finish is the fewest cells. Eight directions include diagonals, so a straight diagonal on an all-zero grid has length n, not 2n-1. Marking on enqueue prevents the same cell from sitting in the queue many times with worse distances.",
        "walkthrough": "3x3 all zeros. Start (0,0) dist 1. Diagonal neighbor (1,1) enqueued at 2, then (2,2) returns 3. If (1,1) is 1, you go around: (0,0)->(0,1)->(1,2)->(2,2) length 4, or (0,0)->(1,0)->(2,1)->(2,2) length 4. If (0,0) is 1, return -1 immediately without searching.",
        "complexity": ("O(n^2)", "O(n^2)"),
        "edges": [
            "n = 1, grid [[0]] -> 1; grid [[1]] -> -1",
            "Start or end blocked",
            "A wall that forces a long detour vs a diagonal shortcut",
            "Entire grid open: answer n via the main diagonal",
        ],
        "mistakes": [
            "Using only 4 directions",
            "Returning the number of steps (n-1) instead of the number of cells (n) on the diagonal",
            "Forgetting to reject a blocked start",
            "Not marking visited and blowing the queue",
        ],
        "takeaway": "Eight-direction grid shortest path is BFS; count cells, and treat 1 as already visited.",
    },
    197: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        rows, cols = len(mat), len(mat[0])
        dist = [[0] * cols for _ in range(rows)]
        queue: deque[tuple[int, int]] = deque()
        seen = [[False] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                if mat[r][c] == 0:
                    queue.append((r, c))
                    seen[r][c] = True
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while queue:
            r, c = queue.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and not seen[nr][nc]:
                    seen[nr][nc] = True
                    dist[nr][nc] = dist[r][c] + 1
                    queue.append((nr, nc))
        return dist
""",
        "plain": "A matrix of 0s and 1s. For every cell, write the Manhattan distance to the nearest 0. Zeros stay 0. You need a distance for every 1, not a path between two particular cells.",
        "pattern": "Multi-source BFS. All zeros are sources at distance 0. Expanding a 4-direction ring from every zero at once assigns each one the distance to the closest zero, because the first time BFS touches that one it came from the nearest source.",
        "brute": "For each 1, BFS until you hit a 0. Correct, O((mn)^2) on a sea of ones with few zeros.",
        "brute_complexity": ("O((mn)^2)", "O(mn)"),
        "optimal": "Enqueue every 0, mark them seen, dist 0. BFS: each unseen neighbor gets dist = parent+1 and is marked seen. Ones never start in the queue, so they receive a positive distance. You can also reuse mat in place if the interviewer allows mutating the input; a separate dist array is clearer.",
        "why": "The nearest-zero problem is shortest path on a grid with every zero as a simultaneous source. Super-source thinking: imagine a fictional node linked to all zeros with edge 0; BFS from that super-source is exactly 'queue all zeros first'. First visit is optimal for unit edges, so you never need a second pass or a min() against another zero.",
        "walkthrough": "mat = [[0,1,1],[1,1,1],[1,1,1]]. Queue starts with (0,0). First ring: (0,1) and (1,0) get 1. Second ring: (0,2), (1,1), (2,0) get 2. Third: (1,2), (2,1) get 3. Last (2,2) gets 4. If there were a zero at (2,2) as well, (2,2) would start at 0 and the far ones would take min from both corners automatically by whichever source reached them first.",
        "complexity": ("O(mn)", "O(mn)"),
        "edges": [
            "All zeros: answer is the same matrix of zeros",
            "A single 0 in a corner and the rest 1s: distances are r+c from that corner",
            "1x1 matrix [[0]] or [[1]] (the latter still has a 0 somewhere per constraints usually; if a 1 had no zero the problem guarantees at least one 0)",
            "Long thin corridor of ones",
        ],
        "mistakes": [
            "BFS from each 1 separately and TLE",
            "Using 8 directions; distance is 4-neighbor Manhattan",
            "Starting the queue from ones instead of zeros",
            "Forgetting to mark seen and revisiting cells with larger distances",
        ],
        "takeaway": "Distance to the nearest 0 is one multi-source BFS started from every zero.",
        "alternatives": "Two-pass DP: sweep top-left to bottom-right offering top/left neighbors, then bottom-right to top-left offering bottom/right. O(mn) time, O(1) extra if you overwrite mat. Worth mentioning; BFS is easier to get right under pressure.",
    },
    198: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        provinces = n
        for i in range(n):
            for j in range(i + 1, n):
                if isConnected[i][j]:
                    ri, rj = find(i), find(j)
                    if ri != rj:
                        parent[rj] = ri
                        provinces -= 1
        return provinces
""",
        "plain": "n cities with an n by n adjacency matrix: isConnected[i][j] == 1 means a direct link (symmetric, 1s on the diagonal). A province is a connected component. Count how many provinces there are.",
        "pattern": "Connected components on an undirected graph given as a matrix. Union-Find while scanning the upper triangle, or DFS/BFS from each unvisited city. Union-Find counts by starting at n and decrementing on each successful union.",
        "brute": "Same as optimal DFS: for each unvisited city, flood its component. The 'brute' of rescanning the whole matrix from every city without a visited array repeats work but still finds the right count if you are careful.",
        "brute_complexity": ("O(n^3)", "O(n)"),
        "optimal": "parent[i] = i, provinces = n. For 0 <= i < j < n, if isConnected[i][j] and find(i) != find(j), link the roots and decrement provinces. Diagonal and the lower triangle are redundant because the matrix is symmetric. DFS alternative: visited array, increment a counter each time you start a new flood, and from city i walk every j with isConnected[i][j].",
        "why": "A province is the transitive closure of 'directly connected'. Union-Find merges those closures; the number of remaining roots is the number of components. Starting at n and subtracting one per merge avoids a final pass over parent.",
        "walkthrough": "isConnected = [[1,1,0],[1,1,0],[0,0,1]]. Union 0-1: provinces 3->2. 0-2 and 1-2 are 0, skip. Answer 2. Three isolated cities (identity matrix) never union, answer 3. A full ones matrix unions down to 1.",
        "complexity": ("O(n^2)", "O(n)"),
        "edges": [
            "n = 1: one province",
            "Identity matrix: n provinces",
            "All ones: one province",
            "Two blocks on the diagonal, zeros elsewhere: two provinces",
        ],
        "mistakes": [
            "Counting isConnected[i][i] as extra components",
            "Unioning i with j whenever i != j without checking the matrix",
            "DFS that forgets the matrix is 0/1 and treats missing lists as adjacency lists",
            "Returning n minus the number of edges instead of minus the number of unions",
        ],
        "takeaway": "Provinces are connected components in an adjacency matrix; Union-Find or DFS both scan O(n^2) entries.",
        "alternatives": "DFS/BFS from each unvisited index. Slightly more natural if you already wrote number-of-islands; Union-Find shines when you already have the matrix and want an integer count with no recursion.",
    },
    199: {
        "imports": "from typing import List, Set",
        "helpers": "",
        "code": """class Solution:
    def maximumDetonation(self, bombs: List[List[int]]) -> int:
        n = len(bombs)
        graph: List[List[int]] = [[] for _ in range(n)]
        for i in range(n):
            x1, y1, r1 = bombs[i]
            reach = r1 * r1
            for j in range(n):
                if i == j:
                    continue
                x2, y2, _ = bombs[j]
                dx = x1 - x2
                dy = y1 - y2
                if dx * dx + dy * dy <= reach:
                    graph[i].append(j)

        def flood(start: int) -> int:
            seen: Set[int] = {start}
            stack = [start]
            while stack:
                node = stack.pop()
                for nei in graph[node]:
                    if nei not in seen:
                        seen.add(nei)
                        stack.append(nei)
            return len(seen)

        return max(flood(i) for i in range(n))
""",
        "plain": "Each bomb is [x, y, radius]. Detonating bomb i also detonates every bomb whose center lies inside or on i's circle. Those explosions chain. You may choose only one initial bomb. Return the size of the largest chain you can start. The relation is directed: i may reach j while j's smaller radius misses i.",
        "pattern": "Build a directed graph with an edge i->j when distance(i,j) <= radius_i, using squared integers so you never take a sqrt. Then from each start, DFS/BFS the reachable set and keep the max size. n is small enough for n starts times n nodes.",
        "brute": "For each start, repeatedly scan all bombs and detonate any newly covered one until a round adds nothing. O(n^3) and easy to miss a chain that needs several waves. The graph plus DFS is the same idea, precomputed.",
        "brute_complexity": ("O(n^3)", "O(n)"),
        "optimal": "O(n^2) edge construction: for every ordered pair (i,j), edge if (xi-xj)^2 + (yi-yj)^2 <= ri^2. Then n DFS/BFS floods; answer is the largest visited count. Do not undirect the edges. Equal centers: distance 0, so any positive radius reaches the other.",
        "why": "One initial detonation is a single source in a directed graph; the chain is its reachable set. Because 'i covers j' is not symmetric, treating the graph as undirected overcounts (a large bomb fires a small one that cannot fire back, and you would still walk the reverse). Squared comparison keeps the test exact for integer coordinates.",
        "walkthrough": "bombs A=(0,0,r=2), B=(3,0,r=1), C=(5,0,r=1). A reaches B (dist 3 > 2? 9 <= 4? no). A misses B and C. B reaches nothing else (dist B to A is 3 > 1, B to C is 2 > 1). C misses B. Every flood has size 1, answer 1. If A's radius is 4, A->B (9<=16) and A->C (25<=16? no), B still misses C. Flood(A)=2, others 1, answer 2. If B's radius is 3, B->A and B->C, flood(B)=3.",
        "complexity": ("O(n^2)", "O(n^2)"),
        "edges": [
            "n = 1: answer 1",
            "Identical positions: each reaches the other if radius >= 0",
            "One huge bomb covering everyone, others tiny: answer n from the huge one",
            "A chain A->B->C with no reverse edges: start at A to get 3",
        ],
        "mistakes": [
            "Building an undirected graph because 'they explode together'",
            "Comparing distance to radius with floats and failing equality on the boundary",
            "Detonating all bombs that overlap in one undirected component instead of choosing a start",
            "Using < instead of <= so a bomb sitting exactly on the circle does not chain",
        ],
        "takeaway": "Bomb chains are directed reachability: edge i->j when j sits in i's radius, then DFS from every start.",
    },
    200: {
        "imports": "import heapq\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        rows, cols = len(heights), len(heights[0])
        effort = [[10**18] * cols for _ in range(rows)]
        effort[0][0] = 0
        heap = [(0, 0, 0)]
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while heap:
            cur, r, c = heapq.heappop(heap)
            if r == rows - 1 and c == cols - 1:
                return cur
            if cur > effort[r][c]:
                continue
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    nxt = max(cur, abs(heights[nr][nc] - heights[r][c]))
                    if nxt < effort[nr][nc]:
                        effort[nr][nc] = nxt
                        heapq.heappush(heap, (nxt, nr, nc))
        return 0
""",
        "plain": "A height map. You walk 4-directionally from the top-left cell to the bottom-right. The effort of a path is the largest absolute height gap between two consecutive cells on that path. Choose the path whose effort is as small as possible. A flat path has effort 0.",
        "pattern": "Minimax path: minimize the maximum edge cost. Dijkstra with cost(neighbor) = max(effort_so_far, abs(height difference)), or binary search on the effort threshold plus a BFS/DFS that only uses edges whose gap is <= mid.",
        "brute": "DFS every path, track the max gap along it, take the min over paths. Exponential.",
        "brute_complexity": ("O(4^(mn))", "O(mn)"),
        "optimal": "Dijkstra: effort[r][c] is the best (smallest) max-gap found to that cell. Heap of (effort, r, c), start 0 at (0,0). Pop the smallest effort; first time you pop the destination that effort is optimal. For each 4-neighbor, candidate = max(current effort, abs height diff); if it improves effort[nr][nc], push. Skip stale heap entries whose effort is worse than the recorded best.",
        "why": "The 'length' of a path is not a sum, it is a running max, but the same greedy argument as Dijkstra holds because max(a, x) is monotone: extending a path never decreases effort, so the first time you pop a cell you have already found its globally best effort. Binary search works because 'there exists a path with max gap <= X' is monotonic in X.",
        "walkthrough": "heights = [[1,8],[2,3]]. Two routes. Right then down: gaps |8-1|=7 and |3-8|=5, effort 7. Down then right: |2-1|=1 and |3-2|=1, effort 1. Dijkstra: (0,0,0) pops, neighbor (0,1) with 7 and (1,0) with 1. Pop (1,0) effort 1, push (1,1) with max(1,1)=1. Pop (1,1) with 1, return 1. The stale 7-path never beats it.",
        "complexity": ("O(mn log(mn))", "O(mn)"),
        "edges": [
            "1x1 grid: effort 0, you do not move",
            "Strictly increasing staircase: effort is the max consecutive step",
            "A huge wall with a long flat detour: Dijkstra takes the detour's small max gap",
            "All heights equal: 0",
        ],
        "mistakes": [
            "Using the sum of gaps (ordinary shortest path) instead of the max",
            "BFS without a threshold, which minimizes steps not effort",
            "Binary search off-by-one on the high bound (use max(height)-min(height))",
            "4 vs 8 directions; this problem is 4-neighbor",
        ],
        "takeaway": "Minimum effort is minimax shortest path: Dijkstra where the new cost is max(old, abs height diff), or binary search plus a connectivity check.",
        "alternatives": "Binary search X in [0, max-min]. For a fixed X, BFS/DFS from (0,0) using only edges with abs diff <= X. If the finish is reachable, try a smaller X. O(mn log H) with H the height range. Same idea, no heap.",
    },
    201: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def validPath(
        self,
        n: int,
        edges: List[List[int]],
        source: int,
        destination: int,
    ) -> bool:
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in edges:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
        return find(source) == find(destination)
""",
        "plain": "An undirected graph with n nodes labeled 0..n-1 and a list of edges. Return whether a path exists from source to destination. The graph may be disconnected and may have extra unused components.",
        "pattern": "Connectivity query. Union-Find all edges, then compare find(source) and find(destination). BFS or DFS from source with a seen set is equally fine and easier if you already have adjacency lists in mind.",
        "brute": "DFS/BFS from source; that is already linear and optimal. A truly worse brute is enumerating all simple paths.",
        "brute_complexity": ("O(n!)", "O(n)"),
        "optimal": "parent[i] = i. Union both ends of every edge. Path exists iff the two endpoints share a root. If source == destination, find returns the same node even with no edges. Building adjacency lists and BFS from source until you hit destination (or empty the queue) is the same O(n+E) story.",
        "why": "Undirected edges generate an equivalence relation 'in the same connected component'. Union-Find is that relation. A path exists exactly when the two nodes were merged, possibly through a chain of other vertices.",
        "walkthrough": "n=6, edges 0-1, 0-2, 3-5, source 0 destination 2. Unions put 0,1,2 together and 3,5 together; 4 is alone. find(0)==find(2), true. Same graph, destination 5: different roots, false. source=4 destination=4: true with no edges touching 4.",
        "complexity": ("O(n + E)", "O(n)"),
        "edges": [
            "source == destination: true even if n=1 and edges is empty",
            "No edges and source != destination: false",
            "A path that weaves through many intermediate nodes",
            "Multiple edges and unused nodes",
        ],
        "mistakes": [
            "Building directed adjacency (only a->b) on an undirected input",
            "Forgetting source == destination",
            "BFS without a seen set on a graph with cycles",
        ],
        "takeaway": "Path existence in an undirected graph is a component check: Union-Find the edges or BFS from the source.",
        "alternatives": "BFS/DFS from source. Prefer this if you only have one query; Union-Find is nicer if you imagine many queries after the graph is built.",
    },
    202: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]
        graph: List[List[int]] = [[] for _ in range(n)]
        degree = [0] * n
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
            degree[a] += 1
            degree[b] += 1
        leaves: deque[int] = deque(i for i in range(n) if degree[i] == 1)
        remaining = n
        while remaining > 2:
            leaf_count = len(leaves)
            remaining -= leaf_count
            for _ in range(leaf_count):
                leaf = leaves.popleft()
                for nei in graph[leaf]:
                    degree[nei] -= 1
                    if degree[nei] == 1:
                        leaves.append(nei)
        return list(leaves)
""",
        "plain": "A tree on n nodes (connected, n-1 undirected edges). Root it at some node; the height is the longest downward distance to a leaf. Find every root that produces the smallest possible height. There are one or two such roots; they sit in the 'middle' of the tree.",
        "pattern": "Layer-peel / topological trim. Repeatedly delete current leaves (degree 1). The last one or two nodes left are the centroids: the only places a minimum-height root can be. Equivalent to finding the middle of a longest path, but peeling all leaves in parallel is simpler than computing diameters.",
        "brute": "For each of n possible roots, BFS to compute height, track the minimum and the roots that achieve it. O(n^2).",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": "If n==1 return [0]. Build adjacency and degree. Queue every degree-1 node. While more than two nodes remain, pop the current leaf layer, decrement neighbors' degrees, and enqueue neighbors that just became degree 1. When one or two nodes remain, those are the answer. A tree always ends with 1 node (odd-length 'spine') or 2 nodes (the central edge).",
        "why": "Height as a root is the distance to the farthest leaf. The best roots are the center(s) of the tree: peel the unique farthest leaves in waves, like burning the tree from the outside, and the fire meets at the center. You cannot have three centers; a tree's centroid set has size 1 or 2. Stopping at remaining <= 2 is that fact as a loop condition.",
        "walkthrough": "Line 0-1-2-3-4-5. Leaves {0,5}, remaining 6. Peel to remaining 4, new leaves {1,4}. Peel to remaining 2, leaves {2,3}. Stop, answer [2,3]. Star with center 1 and leaves 0,2,3: remaining 4, one peel removes three leaves, remaining 1, queue holds [1]. n=2, remaining is already 2, return both nodes without peeling.",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "n = 1: [0]",
            "n = 2: both nodes",
            "A star: only the hub",
            "A long even path: two central nodes; odd path: one",
        ],
        "mistakes": [
            "Returning all original leaves instead of the final remaining nodes",
            "Stopping when the queue is empty rather than when two nodes remain, which peels the centers too",
            "Treating the input as a general graph; the algorithm assumes a tree",
            "Forgetting the n==1 special case (no degree-1 node)",
        ],
        "takeaway": "Minimum-height roots are the tree centroids: peel leaves in layers until one or two nodes remain.",
    },
    203: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def criticalConnections(
        self, n: int, connections: List[List[int]]
    ) -> List[List[int]]:
        graph: List[List[int]] = [[] for _ in range(n)]
        for a, b in connections:
            graph[a].append(b)
            graph[b].append(a)
        disc = [-1] * n
        low = [-1] * n
        time = 0
        bridges: List[List[int]] = []

        def dfs(node: int, parent: int) -> None:
            nonlocal time
            disc[node] = low[node] = time
            time += 1
            for nei in graph[node]:
                if nei == parent:
                    continue
                if disc[nei] == -1:
                    dfs(nei, node)
                    low[node] = min(low[node], low[nei])
                    if low[nei] > disc[node]:
                        bridges.append([node, nei])
                else:
                    low[node] = min(low[node], disc[nei])

        dfs(0, -1)
        return bridges
""",
        "plain": "An undirected connected graph of n servers and a list of links. A critical connection is a link whose removal splits the network into two components (a bridge). Return every such link. Links that sit on a cycle are not critical because an alternate path remains.",
        "pattern": "Tarjan bridges. DFS timestamps: disc[u] is the discovery time of u, low[u] is the earliest disc time reachable from u's subtree including one back edge. Tree edge u-v is a bridge iff low[v] > disc[u], meaning v's subtree cannot climb to u or above without that edge. Skip the parent so the undirected tree edge is not mistaken for a back edge.",
        "brute": "For each edge, temporarily drop it and BFS/DFS to see if the graph is still connected. O(E*(V+E)), too slow for n and E in the 10^5 range this problem uses.",
        "brute_complexity": ("O(E (V + E))", "O(V + E)"),
        "optimal": "Build undirected adjacency. disc and low start at -1. DFS from 0 (the graph is connected). On entry, set disc = low = time, increment time. For each neighbor: ignore parent; if unvisited, recurse, then low[node] = min(low[node], low[nei]), and if low[nei] > disc[node] record [node, nei] as a bridge; if already visited, it is a back edge, low[node] = min(low[node], disc[nei]). Using disc[nei] not low[nei] on back edges is the standard bridge formulation (avoids walking through another subtree's low).",
        "why": "After exploring v's subtree, low[v] is the smallest discovery time v can reach without using the parent edge u-v. If that value is still strictly larger than disc[u], nothing in v's subtree has a back edge to u or an ancestor of u, so u-v is the only connection between that subtree and the rest of the graph. Equality low[v] == disc[u] means a back edge landed on u, so u-v sits on a cycle and is not a bridge. The parent skip is mandatory in an undirected graph or every tree edge looks like a back edge to the parent.",
        "walkthrough": "n=4, edges 0-1, 1-2, 2-0, 1-3. DFS 0 (disc/low 0) -> 1 (1) -> 2 (2). From 2, neighbor 0 is visited and not parent: back edge, low[2]=min(2, disc[0]=0)=0. Return to 1: low[1]=min(1,0)=0; low[2]=0 is not > disc[1]=1, so 1-2 is not a bridge. From 1 visit 3 (disc 3). 3 has no other edges; low[3]=3 > disc[1]=1, so 1-3 is a bridge. Return to 0: low[0]=min(0,0)=0; 0-1 is not a bridge because low[1]=0 is not > 0. Answer [[1,3]]. The triangle edges stay.",
        "complexity": ("O(n + E)", "O(n + E)"),
        "edges": [
            "A single edge n=2: that edge is a bridge",
            "A pure cycle: no bridges",
            "A chain: every edge is a bridge",
            "A cycle with a dangling path: every dangling edge is a bridge",
            "Output order of pairs and endpoints is unrestricted",
        ],
        "mistakes": [
            "Updating low with low[nei] on a back edge instead of disc[nei]",
            "Using >= instead of > and marking cycle edges as bridges (or the opposite)",
            "Not skipping the parent, so every edge looks like a cycle",
            "Running the O(E^2) remove-and-check connectivity method",
            "Treating the graph as directed",
        ],
        "takeaway": "Bridges are Tarjan: tree edge u-v is critical iff low[v] > disc[u]; never treat the parent as a back edge.",
        "alternatives": "Naive 'delete each edge and test connectivity' is the brute you mention first, then replace with one DFS. There is no simpler linear algorithm; if you cannot recall Tarjan, say so and write the brute, then try timestamps.",
    },
    204: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def shortestPathLength(self, graph: List[List[int]]) -> int:
        n = len(graph)
        full = (1 << n) - 1
        queue: deque[tuple[int, int, int]] = deque()
        seen = [[False] * (1 << n) for _ in range(n)]
        for i in range(n):
            mask = 1 << i
            queue.append((i, mask, 0))
            seen[i][mask] = True
        while queue:
            node, mask, dist = queue.popleft()
            if mask == full:
                return dist
            for nei in graph[node]:
                nxt_mask = mask | (1 << nei)
                if not seen[nei][nxt_mask]:
                    seen[nei][nxt_mask] = True
                    queue.append((nei, nxt_mask, dist + 1))
        return 0
""",
        "plain": "An undirected connected graph with n nodes, n at most 12. You may start anywhere and you may visit nodes and edges more than once. Return the fewest edges in a walk that has touched every node at least once (a shortest covering walk, not a simple Hamiltonian path).",
        "pattern": "BFS on the state (current node, bit mask of visited nodes). n <= 12 so there are n * 2^n states. Repeating a node is allowed whenever it helps reach leftover bits; the mask only grows, so you still terminate. Start a super-source by enqueueing every node with its singleton mask and distance 0.",
        "brute": "Try every Hamiltonian path (permutations) and also every walk with repeats. n! is already 479M at n=12 if you ignore repeats, and you need repeats on some graphs, so brute is not viable. Held-Karp DP is the same state as this BFS, just filled in a different order.",
        "brute_complexity": ("O(n!)", "O(n)"),
        "optimal": "full = (1<<n)-1. For each i, enqueue (i, 1<<i, 0) and mark seen[i][1<<i]. BFS: if mask == full, return dist (first time, so shortest). Otherwise walk graph[node]; new mask is mask | (1<<nei). If that (nei, new_mask) is unseen, mark and enqueue with dist+1. You must key seen on both node and mask: being at node 2 with {0,2} is not the same as being at node 2 with {0,1,2}.",
        "why": "The remaining work depends only on where you stand and which nodes are still missing. That pair is a state in an unweighted graph of size n*2^n, so BFS finds the shortest walk. Revisits are encoded naturally: you may return to a node with a larger mask. Starting from every node in parallel is equivalent to a dummy super-source with zero-cost edges into each singleton, so you do not have to guess the best start.",
        "walkthrough": "Line of three: graph = [[1],[0,2],[1]]. full=111b. Seeds: (0,001,0), (1,010,0), (2,100,0). From (1,010) go to 0 -> (0,011,1), then to 2 -> (2,111,2) and return 2. From an end, 0->1->2 is also length 2. A star [[1,2,3],[0],[0],[0]] cannot be covered without repeating 0: start at 0 (mask 0001), visit a leaf, return to 0, visit the next, and so on; BFS still finds that length-6 walk (or a length-4 walk starting at a leaf: leaf->0->leaf->0->leaf) because those states appear with growing masks.",
        "complexity": ("O(n^2 * 2^n)", "O(n * 2^n)"),
        "edges": [
            "n = 1: mask is already full at dist 0, answer 0",
            "A complete graph: answer n-1, a Hamiltonian path",
            "A star: you must bounce through the hub, answer 2*(n-1) - something depending on start; BFS handles it",
            "Nodes with no extra edges still get their bit from the start seed",
        ],
        "mistakes": [
            "Visited as a node-only set, which forbids the necessary revisits",
            "Starting from node 0 only; a different start may be shorter",
            "Returning when a neighbor's mask becomes full without adding 1 for that last edge (if you check on enqueue, use dist+1; checking on dequeue with mask==full is cleaner)",
            "n=1 falling out of the loop and returning a wrong 0 from the bottom instead of from the seed",
        ],
        "takeaway": "Shortest covering walk is BFS on (node, visited-mask); n<=12 makes n*2^n legal, and you must allow revisits.",
        "alternatives": "DP: dp[mask][i] = min length to stand at i having visited mask. Transition dp[mask|(1<<j)][j] = dp[mask][i]+1 for edges i-j. Same complexity, more setup. BFS is the natural shortest-path write-up.",
    },
    205: {
        "imports": "import heapq\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxProbability(
        self,
        n: int,
        edges: List[List[int]],
        succProb: List[float],
        start_node: int,
        end_node: int,
    ) -> float:
        graph: List[List[tuple[int, float]]] = [[] for _ in range(n)]
        for (a, b), prob in zip(edges, succProb):
            graph[a].append((b, prob))
            graph[b].append((a, prob))
        best = [0.0] * n
        best[start_node] = 1.0
        heap = [(-1.0, start_node)]
        while heap:
            neg, node = heapq.heappop(heap)
            prob = -neg
            if node == end_node:
                return prob
            if prob < best[node]:
                continue
            for nei, edge_p in graph[node]:
                nxt = prob * edge_p
                if nxt > best[nei]:
                    best[nei] = nxt
                    heapq.heappush(heap, (-nxt, nei))
        return 0.0
""",
        "plain": "n nodes, undirected edges each with a success probability in (0, 1]. Walking a path multiplies the edge probabilities. Return the maximum success probability of any path from start_node to end_node, or 0 if nothing connects them. You want the safest path, not the shortest hop count.",
        "pattern": "Dijkstra, but maximize a product instead of minimizing a sum. Python's min-heap stores negative probabilities so the largest probability pops first. Relaxation is nxt = prob * edge_p and you keep it when nxt > best[nei]. Never add probabilities; never take a min-heap of the raw (positive) values or you expand the worst paths first.",
        "brute": "DFS every simple path, multiply, keep the max. Exponential, and you must still avoid cycles because a cycle with p<1 only hurts the product.",
        "brute_complexity": ("O(n!)", "O(n)"),
        "optimal": "Adjacency with undirected pairs. best[start]=1, elsewhere 0. Heap of (-prob, node). Pop the current best unused probability; if it is the end, return it (first pop of the end is optimal). For each neighbor, product = prob * edge; if that beats best[nei], update and push -product. If the heap empties, return 0.0. Stale heap entries with prob < best[node] are skipped.",
        "why": "Multiplying by a number in (0,1] is monotone: extending a path cannot increase its probability, so the same Dijkstra greedy choice works with 'larger is better'. The first time you pop the destination you have already processed every strictly more probable partial path. Using negatives is only a heap trick; equivalently you can Dijkstra on -log(p) as ordinary min-cost, which turns products into sums. The negative-prob heap stays closer to the problem statement.",
        "walkthrough": "n=3, edges 0-1 p=0.5, 1-2 p=0.5, 0-2 p=0.2, start 0, end 2. Seed (p=1 at 0). Relax 1 to 0.5 and 2 to 0.2. Pop 1 (0.5 beats 0.2), relax 2 to 0.5*0.5=0.25, which replaces 0.2. Pop 2 with 0.25, return 0.25. Direct 0.2 is a worse path. If the 0-2 edge is missing and 1 does not connect to 2, the heap never pops the end and you return 0.0.",
        "complexity": ("O((n + E) log n)", "O(n + E)"),
        "edges": [
            "start_node == end_node: probability 1.0 without taking an edge",
            "No path: 0.0, not -1",
            "A long product of high probabilities beating a short low-probability edge",
            "Undirected: you must add both a->b and b->a with the same p",
        ],
        "mistakes": [
            "Minimizing hop count or summing probabilities",
            "Min-heap of positive probabilities, which pops the smallest (worst) path first",
            "Treating edges as directed",
            "Using best[nei] >= nxt and skipping a strictly better product because of float noise; compare with > and trust the input",
            "Returning 0 when start equals end",
        ],
        "takeaway": "Maximum-probability path is Dijkstra on products: heap of negative probabilities, relax with multiplication, stop when the end pops.",
        "alternatives": "Dijkstra on cost = -log(prob) with a ordinary min-heap of sums, then convert back with exp. Same idea, extra floating-point caution. Bellman-Ford maximizing products also works but is O(nE) and rarely preferred.",
    },
}
