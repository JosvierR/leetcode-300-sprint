"""Content for sprints 171-187."""

GRAPH_NODE = """class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

PROBLEMS = {
    171: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        rows, cols = len(grid), len(grid[0])
        islands = 0

        def dfs(r: int, c: int) -> None:
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != "1":
                return
            grid[r][c] = "0"
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    islands += 1
                    dfs(r, c)
        return islands
""",
        "plain": "A grid of characters holds land ('1') and water ('0'). An island is a 4-connected blob of land (up/down/left/right, no diagonals). Count how many separate blobs there are.",
        "pattern": "Flood fill / connected components on a grid graph. Each land cell is a vertex; an edge exists between orthogonal land neighbors. The answer is the number of components. DFS or BFS both work: start a search from an unseen '1', paint the whole component so it cannot be counted again, then scan for the next seed.",
        "brute": "For every land cell, scan the entire remaining grid to see whether it already belongs to a counted island (for example by comparing against a list of previously saved coordinate sets). That is quadratic in the number of land cells and hides the graph structure. A Union-Find over all cells also works but is heavier than a single flood fill.",
        "brute_complexity": ("O((mn)^2)", "O(mn)"),
        "optimal": "Scan row-major. When you see a '1', increment the island count and DFS from that cell: mark it water (or otherwise visited) and recurse on its four neighbors. Marking is the visit flag; a later scan never restarts a search on that land. BFS with a queue is the same algorithm with an explicit frontier instead of the call stack. Implement DFS in interviews unless the grid is huge enough that recursion depth is a concern.",
        "why": "Each DFS (or BFS) from a seed visits exactly the cells reachable by land-to-land steps, so it corresponds 1-1 with a connected component. Destroying or marking those cells is an invariant: every remaining '1' is a cell that has not yet been assigned to any counted island. Orthogonal adjacency is the edge relation; skipping diagonals matches the problem's neighborhood.",
        "walkthrough": "Grid 3x4: row0 = 1 1 0 1, row1 = 1 0 0 1, row2 = 0 0 1 0. Scan (0,0)='1', count=1, DFS paints (0,0),(0,1),(1,0) to '0'. Next unseen '1' is (0,3); count=2, DFS paints (0,3),(1,3). Next unseen '1' is (2,2); count=3, paints itself. Scan finishes. Three islands. The DFS stack at the first seed went (0,0)->(0,1)->(1,0) and all neighbor checks then hit water or bounds.",
        "complexity": ("O(mn)", "O(mn)"),
        "edges": [
            "Empty grid or a single water cell: 0",
            "Entire grid land: 1 island",
            "Checkerboard of 1s with no orthogonal neighbors: each 1 is its own island",
            "A thin land snake that snakes through the whole grid: 1 island, deep recursion",
        ],
        "mistakes": [
            "Treating diagonal cells as connected",
            "Counting every '1' instead of every component (forgetting to flood-fill)",
            "Using a visited set but forgetting to mark before recursing, which can blow the stack on cycles in the grid graph",
            "Comparing to integer 1 instead of the character '1'",
        ],
        "takeaway": "Number of islands is component-count: one flood fill per unseen land cell, DFS or BFS, mark as you go.",
        "alternatives": "BFS: enqueue the seed, mark, and expand four ways. Same O(mn). Iterative DFS with an explicit stack avoids Python recursion limits on a 300x300 all-land grid.",
    },
    172: {
        "imports": "from typing import Optional",
        "helpers": GRAPH_NODE,
        "code": """class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        if node is None:
            return None
        clones = {}

        def dfs(curr: Node) -> Node:
            if curr in clones:
                return clones[curr]
            copy = Node(curr.val)
            clones[curr] = copy
            for neighbor in curr.neighbors:
                copy.neighbors.append(dfs(neighbor))
            return copy

        return dfs(node)
""",
        "plain": "You are given one node of an undirected connected graph. Each node has a value and a list of neighbor nodes. Build a deep copy: new Node objects, same values, same adjacency, no shared references with the original.",
        "pattern": "Graph clone with a hashmap original -> copy. DFS or BFS both work. The map is the visited set and the wiring table: the first time you see a node you allocate its clone and store it; every later edge to that node reuses the same clone, which is what keeps cycles from looping forever and what keeps the copy connected correctly.",
        "brute": "There is no honest brute that skips the map. Serializing to an adjacency list of values and rebuilding can work only when values are unique (they usually are 1..n). That still hides the real issue: identity, not values, is what you must copy. Without a map, a cycle or a diamond (two paths to the same node) produces duplicate clones or infinite recursion.",
        "brute_complexity": ("O(V + E)", "O(V)"),
        "optimal": "If the start is None, return None. Otherwise DFS: if curr is already in `clones`, return that clone. Else construct `Node(curr.val)` with an empty neighbor list, immediately put it in the map (before walking neighbors — that is the cycle break), then for each original neighbor append `dfs(neighbor)` onto the copy's list. Return the clone of the start node. BFS is the same map with a queue: create the clone when first discovered, enqueue the original, and wire neighbors as they are processed.",
        "why": "Registering the clone before traversing neighbors is the invariant that makes undirected cycles safe: a back-edge finds the in-progress clone instead of allocating a second one. The map guarantees a 1-1 correspondence of objects. Neighbor lists are rebuilt by following original edges once per directed appearance; because the input is undirected, both directions get copied.",
        "walkthrough": "Triangle: A(1) connected to B(2) and C(3); B-C also linked. DFS(A) makes A', map {A:A'}. First neighbor B: DFS(B) makes B', map {A:A', B:B'}. B's neighbors are A and C. DFS(A) hits the map, returns A' (no extra node). DFS(C) makes C', then C's neighbors A and B both resolve from the map. Unwinding, B'.neighbors = [A', C'], C'.neighbors = [A', B'], A'.neighbors = [B', C']. Three new objects, same triangle, no aliasing.",
        "complexity": ("O(V + E)", "O(V)"),
        "edges": [
            "None input: return None",
            "Single node with empty neighbors: clone with []",
            "Single node with a self-loop: clone.neighbors lists the clone itself",
            "Complete graph on a few nodes: every clone list has length V-1",
        ],
        "mistakes": [
            "Using `neighbors=[]` as a default argument, so every Node shares one list",
            "Walking neighbors before inserting into the map, which infinite-loops on a cycle",
            "Copying values but pointing the new node's neighbors at original nodes",
            "Keying the map on `val` instead of object identity if the prompt ever allowed duplicate values",
        ],
        "takeaway": "Clone a graph with original-to-copy hashmap; insert the new node before you recurse, or cycles never terminate.",
        "alternatives": "BFS: queue originals, create clones on discovery, append clone-neighbors while dequeuing. Same complexity. Either traversal is accepted.",
    },
    173: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        best = 0

        def dfs(r: int, c: int) -> int:
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != 1:
                return 0
            grid[r][c] = 0
            return (
                1
                + dfs(r + 1, c)
                + dfs(r - 1, c)
                + dfs(r, c + 1)
                + dfs(r, c - 1)
            )

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    best = max(best, dfs(r, c))
        return best
""",
        "plain": "Same 4-connected land/water grid as number-of-islands, but land is integer 1 and water is 0. Return the size of the largest island (cell count). If there is no land, return 0.",
        "pattern": "Flood fill that RETURNS a size instead of only painting. Each DFS/BFS from a seed computes the component's area; a global `best` keeps the max. Marking land as water (or visited) still prevents double-counting. This is number-of-islands with an extra accumulator per component.",
        "brute": "For every land cell, run a full flood fill to measure its island, without marking globally, so the same island is remeasured from every cell. That is O(mn) fills and quadratic time. Caching component ids first is just flood fill with extra bookkeeping.",
        "brute_complexity": ("O((mn)^2)", "O(mn)"),
        "optimal": "Scan for a 1. DFS: if out of bounds or not land, return 0. Otherwise sink the cell to 0 and return 1 plus the four recursive calls. The seed's return value is that island's area; update `best`. Islands never overlap after sinking, so each cell contributes to exactly one area. BFS counting dequeued land cells is equivalent.",
        "why": "Area is the count of vertices in a component. A post-order sum `1 + sum(neighbors)` is well-defined once the current cell is marked, so each vertex is added once even though the grid graph has cycles. The global max is independent of visit order.",
        "walkthrough": "Grid: row0 = 0 1 1 0, row1 = 1 1 0 0, row2 = 0 0 0 1. Seed (0,1): DFS sinks (0,1),(0,2),(1,1),(1,0) and returns 4; best=4. Seed (2,3): returns 1; best stays 4. Remaining cells are 0. Answer 4. Each recursive return was a subtree of the flood, not a second scan.",
        "complexity": ("O(mn)", "O(mn)"),
        "edges": [
            "All water: 0",
            "Single land cell: 1",
            "Two islands of equal size: either size",
            "One island filling the grid: mn",
        ],
        "mistakes": [
            "Returning the number of islands instead of the max area",
            "Forgetting to sink/mark, so overlapping DFS double-counts cells",
            "Using character '1' on an int grid",
            "Initializing best to 1, which fails the all-water case",
        ],
        "takeaway": "Max-area island is flood fill that returns component size; keep a global max.",
        "alternatives": "BFS: increment a counter for each dequeued land cell. Iterative DFS if recursion depth is a worry.",
    },
    174: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []
        rows, cols = len(heights), len(heights[0])
        pacific = [[False] * cols for _ in range(rows)]
        atlantic = [[False] * cols for _ in range(rows)]

        def dfs(r: int, c: int, ocean: List[List[bool]]) -> None:
            ocean[r][c] = True
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and not ocean[nr][nc]
                    and heights[nr][nc] >= heights[r][c]
                ):
                    dfs(nr, nc, ocean)

        for c in range(cols):
            dfs(0, c, pacific)
            dfs(rows - 1, c, atlantic)
        for r in range(rows):
            dfs(r, 0, pacific)
            dfs(r, cols - 1, atlantic)

        result = []
        for r in range(rows):
            for c in range(cols):
                if pacific[r][c] and atlantic[r][c]:
                    result.append([r, c])
        return result
""",
        "plain": "A height map sits between two oceans: Pacific touches the top and left borders, Atlantic the bottom and right. Rain at a cell can flow to a neighbor if that neighbor's height is less than or equal to the current cell. Return every cell from which water can reach both oceans.",
        "pattern": "Reverse the arrows. Flowing 'downhill to the ocean' from every cell is expensive. Instead DFS/BFS inland from each ocean, moving only to neighbors that are >= the current height (the reverse of downhill). A cell is a yes if both oceans' searches painted it.",
        "brute": "From every cell, DFS downhill (to <= height) and see whether you hit a Pacific border and an Atlantic border. With memoization of (cell, which-ocean-reached) this can be made correct but still starts mn searches and is easy to get exponential without a cache. Interviewers expect the inward search.",
        "brute_complexity": ("O((mn)^2)", "O(mn)"),
        "optimal": "Allocate two boolean grids. DFS from every Pacific-border cell into cells that are not yet marked and whose height is >= the cell you came from. Repeat from Atlantic borders into a second grid. Scan the map and emit [r,c] where both flags are true. Corners belong to both oceans and are seeded twice, which is fine.",
        "why": "If water can flow from A down to B, then a reverse walk from B can climb to A. Starting from every ocean-adjacent cell, the reverse walk's reachable set is exactly the cells that can drain into that ocean. Intersection is both. Climbing only onto >= heights is the reverse of the downhill rule, so you never mark a cell that could not actually drain.",
        "walkthrough": "Heights 3x3: row0 = 1 2 3, row1 = 8 9 4, row2 = 7 6 5. Pacific DFS from top/left paints the whole grid because each step inland is non-decreasing toward the interior peak 9, then still reachable along the spiral. Atlantic from bottom/right also paints everything. Intersection is all nine cells. A blocking wall: replace 9 with 0. Pacific still reaches (1,0)=8 and (2,0)=7 and the top row; Atlantic reaches the right column and bottom row. Cell (1,1)=0 is a pit: reverse walk cannot climb out of 0 onto 8/4/6/2 unless those were already marked from the other direction — here (1,1) is marked only if a border search steps onto it from a <= neighbor. Walk the flags: Pacific from (0,1)=2 cannot step to (1,1)=0 because 0 < 2. No Pacific seed reaches (1,1), so it drops out of the intersection even though Atlantic might.",
        "complexity": ("O(mn)", "O(mn)"),
        "edges": [
            "1x1: that cell touches both oceans, return [[0,0]]",
            "A strictly decreasing row from left to right: left cells may miss the Atlantic",
            "Plateau of equal heights: water can flow everywhere on the plateau",
            "Empty matrix: []",
        ],
        "mistakes": [
            "Searching downhill from every cell instead of inland from the oceans",
            "Using > instead of >=, which blocks plateaus",
            "Forgetting that top-right and bottom-left corners touch both oceans",
            "Mutating heights as a visit flag and mixing the two oceans' state",
        ],
        "takeaway": "Pacific/Atlantic: DFS inland from both oceans on >= heights, then take the intersection.",
        "alternatives": "Multi-source BFS from each ocean's border cells with the same >= rule. Same linear bound.",
    },
    175: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return
        rows, cols = len(board), len(board[0])

        def dfs(r: int, c: int) -> None:
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != "O":
                return
            board[r][c] = "S"
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(rows):
            dfs(r, 0)
            dfs(r, cols - 1)
        for c in range(cols):
            dfs(0, c)
            dfs(rows - 1, c)

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "S":
                    board[r][c] = "O"
""",
        "plain": "A board of 'X' and 'O'. Capture every 'O' region that is fully surrounded by 'X' by flipping those O's to X. Any 'O' that touches the border (or is connected to one that does) is unsurrounded and must stay 'O'. Mutate the board in place.",
        "pattern": "Invert the question. Surrounded regions are hard to identify from the inside. Unsurrounded O's are easy: they are the component of O's that touch a border. Flood fill from every border 'O', mark those cells as safe, then flip every remaining 'O' to 'X' and restore the safe marks.",
        "brute": "For each interior 'O', DFS and see whether the component ever hits a border. If not, flip the whole component. You need a visited set per attempt or you re-explore. Correct but starts many searches and is easy to flip too early while the scan is still walking the region.",
        "brute_complexity": ("O(mn)", "O(mn)"),
        "optimal": "DFS/BFS from each border cell that is 'O', painting those cells with a sentinel (here 'S'). After the border floods, a full scan: leftover 'O' cannot reach a border, so write 'X'; 'S' is unsurrounded, write 'O' back. Border cells themselves are never captured.",
        "why": "A region is unsurrounded iff it has a path of O's to the border. That is exactly the set reachable by flood fill from border O's. Complement = surrounded. The sentinel keeps the two kinds of O distinct during the final rewrite. Connectivity is 4-directional, same as islands.",
        "walkthrough": "Board 4x4: row0 XXXX, row1 XOOX, row2 XXOX, row3 XOXX. Border O at (3,1): DFS marks (3,1) as S; its neighbors are X or out of bounds, so the interior blob at (1,1),(1,2),(2,2) is untouched. Flip pass: those three O's become X, S at (3,1) returns to O. Interior region was closed off by X's; the bottom O survived because it sat on the border.",
        "complexity": ("O(mn)", "O(mn)"),
        "edges": [
            "No O's: board unchanged",
            "All O's: entire board is unsurrounded (every cell reaches a border)",
            "1xn or nx1: every O is on the border, nothing flips",
            "A doughnut of X with O in the very center: center flips",
        ],
        "mistakes": [
            "Flipping border-connected O's",
            "Using 8-direction connectivity",
            "Marking visited but still flipping those cells because the final pass does not distinguish safe vs captured",
            "Returning a new board instead of mutating in place",
        ],
        "takeaway": "Surrounded regions: mark unsurrounded O's from the borders, then flip whatever O remains.",
        "alternatives": "BFS from border O's. Union-Find: union all border O's to a dummy 'safe' node, union adjacent O's, then flip any O not in the safe component.",
    },
    176: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c, 0))
                elif grid[r][c] == 1:
                    fresh += 1

        minutes = 0
        while queue:
            r, c, t = queue.popleft()
            minutes = t
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc, t + 1))

        return -1 if fresh else minutes
""",
        "plain": "Grid cells are empty (0), a fresh orange (1), or a rotten orange (2). Every minute, every rotten orange simultaneously rots adjacent fresh ones (4-dir). Return the minutes until no fresh orange remains, or -1 if some fresh orange is unreachable.",
        "pattern": "Multi-source BFS. All initially rotten oranges are sources at time 0. Distance from the nearest source is the minute that cell rots. A queue seeded with every 2, plus a remaining-fresh counter, is the whole algorithm. Level-order or (cell, time) tuples both encode minutes.",
        "brute": "Repeatedly scan the whole grid, rot any fresh neighbor of a rotten cell, and count rounds until a scan changes nothing. Each round is O(mn) and you may need O(mn) rounds, so quadratic. It also mishandles simultaneity if you rot in-place in the same scan (a newly rotten orange might spread in the same minute).",
        "brute_complexity": ("O((mn)^2)", "O(1)"),
        "optimal": "Enqueue every rotten cell with time 0 and count fresh. BFS: pop (r,c,t), set minutes=t, and for each fresh neighbor mark it rotten immediately (so it is not enqueued twice), decrement fresh, enqueue with t+1. When the queue is empty, if fresh is still positive return -1, else minutes. No fresh and no rotten yields 0 because the loop never runs and fresh is 0.",
        "why": "Rot spreads one step per minute from every current rotten cell at once, which is exactly BFS layers from multiple sources. Marking on enqueue is the visit rule: the first time a fresh cell is reached is by a closest rotten source, so that time is minimal and final. Unreachable fresh cells never enter the queue, leaving a positive leftover count.",
        "walkthrough": "Grid: row0 = 2 1 1, row1 = 1 0 1, row2 = 0 1 1. Queue starts at (0,0,t=0), fresh=6. Pop t=0, rot (0,1) and (1,0) at t=1, fresh=4. Pop those: (0,1) rots (0,2) at t=2; (1,0) has no fresh neighbor (bottom is 0). (0,2) rots (1,2) at t=3. (1,2) rots (2,2) at t=4. (2,2) rots (2,1) at t=5. Queue drains, fresh=0, minutes=5. The hole at (1,1) forced the long path around the right side.",
        "complexity": ("O(mn)", "O(mn)"),
        "edges": [
            "No fresh oranges: 0 even if the grid has rotten or is empty of fruit",
            "Fresh orange walled off by empties: -1",
            "Already all rotten: 0",
            "Single fresh orange and no rotten: -1",
        ],
        "mistakes": [
            "Seeding the queue with only one rotten orange when several should tick in parallel",
            "Returning the number of BFS pops instead of the last timestamp",
            "Forgetting to return -1 when leftover fresh > 0",
            "Rotting empty cells (0) or re-processing already rotten cells and inflating time",
        ],
        "takeaway": "Rotting oranges is multi-source BFS: all 2's start at minute 0; leftover fresh means -1.",
        "alternatives": "Level-size BFS: for _ in range(len(queue)) per minute, increment a counter once per level. Same idea, no time field on the tuple.",
    },
    177: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxDistance(self, grid: List[List[int]]) -> int:
        n = len(grid)
        queue = deque()
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    queue.append((r, c))

        if not queue or len(queue) == n * n:
            return -1

        dist = -1
        while queue:
            dist += 1
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                        grid[nr][nc] = 1
                        queue.append((nr, nc))
        return dist
""",
        "plain": "An n x n grid of land (1) and water (0). For each water cell, the distance to land is the Manhattan steps to the nearest 1. Return the maximum of those distances. If the map is all land or all water, return -1.",
        "pattern": "Multi-source BFS from every land cell at once. The BFS layer index is the distance to the closest land. The last layer that paints a water cell is the answer. Same shape as rotting oranges; land plays the role of initially rotten fruit.",
        "brute": "For every water cell, BFS until you hit land. That is one search per water cell, O(n^2) searches of size O(n^2). You can also compute min Manhattan against every land cell explicitly, O(n^4) if you are careless.",
        "brute_complexity": ("O(n^4)", "O(n^2)"),
        "optimal": "Enqueue all land. If the queue is empty or already holds every cell, return -1. Then standard level BFS: each round increments `dist` and paints neighboring water as land (visited) while enqueueing it. When the queue finally dries up, `dist` is the last water layer's distance — the farthest water from any land.",
        "why": "Starting from all land simultaneously makes the first visit to a water cell happen along a shortest path to some land. Layers are equidistant fronts, so the maximum layer index among water cells is max-over-water of min-distance-to-land. All-land has no water to score; all-water has no source, so both are defined as -1.",
        "walkthrough": "Grid: row0 = 1 0 0, row1 = 0 0 0, row2 = 0 0 0. Queue = [(0,0)]. Level loop: dist becomes 0 while processing the land and painting (0,1) and (1,0). dist=1 paints (0,2),(1,1),(2,0). dist=2 paints (1,2) and (2,1). dist=3 paints (2,2). dist=4 processes (2,2) with nothing left to paint; the queue empties and we return 4 — Manhattan from the corner land to the opposite-corner water.",
        "complexity": ("O(n^2)", "O(n^2)"),
        "edges": [
            "Single land in a corner: answer is 2*(n-1) to the opposite corner",
            "All 1s or all 0s: -1",
            "Land on every border, water in the middle: answer is the radius to the center hole",
            "n = 1: either [0] or [1], both -1",
        ],
        "mistakes": [
            "Returning 0 for all-land instead of -1",
            "Single-source BFS from one land cell, which measures distance to that land, not the nearest",
            "Off-by-one on the level counter (counting land as distance 1)",
            "Using Euclidean distance; the grid metric is 4-directional Manhattan",
        ],
        "takeaway": "Farthest water from land is multi-source BFS from every 1; the last layer is the answer.",
        "alternatives": "Store (r,c,d) on the queue instead of level-size loops. Same bound. DP in four sweeps can also compute nearest-land distances without an explicit queue.",
    },
    178: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        for course, pre in prerequisites:
            graph[pre].append(course)

        WHITE, GRAY, BLACK = 0, 1, 2
        color = [WHITE] * numCourses

        def has_cycle(node: int) -> bool:
            if color[node] == GRAY:
                return True
            if color[node] == BLACK:
                return False
            color[node] = GRAY
            for nxt in graph[node]:
                if has_cycle(nxt):
                    return True
            color[node] = BLACK
            return False

        for course in range(numCourses):
            if color[course] == WHITE and has_cycle(course):
                return False
        return True
""",
        "plain": "There are `numCourses` labeled 0..n-1. Each prerequisite pair [a, b] means you must take b before a (directed edge b -> a). Return whether you can finish every course, i.e. whether this directed graph is acyclic.",
        "pattern": "Directed cycle detection. Three-color DFS: WHITE = unvisited, GRAY = on the current path (back-edge into GRAY is a cycle), BLACK = finished. Alternatively Kahn's algorithm: repeatedly take indegree-0 nodes; leftover nodes with indegree > 0 sit on a cycle.",
        "brute": "Enumerate every permutation of courses and test whether it respects all edges. n! and useless. You could also DFS without colors and use a recursion-stack set rebuilt from scratch; that is the same algorithm with a worse explanation.",
        "brute_complexity": ("O(n!)", "O(n)"),
        "optimal": "Build adjacency lists: for [course, pre] append course onto pre's list. Color every node WHITE. For each WHITE node, DFS: paint GRAY, recurse on neighbors, then paint BLACK. If you ever recurse onto GRAY, return False. If every node goes BLACK, return True. Isolated nodes are acyclic by themselves.",
        "why": "In a directed graph a back-edge to an ancestor on the DFS stack is necessary and sufficient for a cycle. GRAY means 'ancestor on this walk'. BLACK means 'this subgraph is already known acyclic', so a forward/cross edge into BLACK is safe. Kahn's leftover set is the same cycle: a node never reaches indegree 0 iff something in a strongly cyclic bunch always points at it.",
        "walkthrough": "n=4, prereqs [1,0],[2,1],[3,1],[1,3] so edges 0->1, 1->2, 1->3, 3->1. DFS(0): GRAY, go to 1, GRAY, go to 2, GRAY then BLACK. From 1 go to 3, GRAY, 3's neighbor is 1 which is GRAY -> cycle, False. Drop [1,3]: 3 goes BLACK, 1 BLACK, 0 BLACK, 2 already BLACK, True. Order of starting points does not matter because a cycle is reachable from some WHITE node in its component.",
        "complexity": ("O(n + e)", "O(n + e)"),
        "edges": [
            "No prerequisites: True",
            "Self-loop [0,0]: False",
            "Two nodes pointing at each other: False",
            "A long chain 0->1->...->n-1: True, recursion depth n",
        ],
        "mistakes": [
            "Reversing the edge (treating [a,b] as a -> b)",
            "Using an undirected visited set that treats cross-edges as cycles",
            "Painting BLACK too early, before children are finished, which misses back-edges",
            "Stopping after one component and ignoring a cycle elsewhere",
        ],
        "takeaway": "Course Schedule is 'is this directed graph a DAG?': 3-color DFS or Kahn both answer it.",
        "alternatives": "Kahn: queue all indegree-0 courses, peel edges, succeed iff you popped n nodes. Same complexity; the follow-up (Course Schedule II) wants the pop order.",
    },
    179: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for course, pre in prerequisites:
            graph[pre].append(course)
            indegree[course] += 1

        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        order = []
        while queue:
            node = queue.popleft()
            order.append(node)
            for nxt in graph[node]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)
        return order if len(order) == numCourses else []
""",
        "plain": "Same courses and [a,b] => take b before a as Course Schedule, but now return one valid ordering of all n courses. If a cycle makes that impossible, return an empty list.",
        "pattern": "Topological sort via Kahn's algorithm. Nodes with indegree 0 are courses with no unmet prerequisites; they are safe to take next. Repeatedly take one, decrement successors, and enqueue any successor that just hit indegree 0. The dequeue sequence is a topo order. If you cannot dequeue n nodes, a cycle remains.",
        "brute": "DFS 3-color to detect a cycle, and if none, DFS postorder then reverse (the classic DFS topo sort). That is a valid alternative, not really a brute. Generating permutations and checking edges is the actual brute.",
        "brute_complexity": ("O(n!)", "O(n)"),
        "optimal": "Build graph[pre] -> course and indegree[course]. Seed a queue with every indegree-0 index (including isolated courses). While the queue is live: pop, append to `order`, decrement neighbors, enqueue those that reach 0. At the end, return `order` if its length is n, else []. Any indegree-0 dequeue order is accepted; you do not need the lexicographically smallest unless asked.",
        "why": "In a DAG, at least one indegree-0 node exists until everything is taken; peeling it cannot violate a constraint because nothing that still needs it has been emitted yet. If a cycle exists, every node on it keeps a leftover indegree and never enters the queue, so the length check fails. The emitted prefix is always a valid start of some linear extension.",
        "walkthrough": "n=4, edges from prereqs [1,0],[2,0],[3,1],[3,2]: 0->1, 0->2, 1->3, 2->3. Indegrees [0,1,1,2]. Queue starts [0]. Pop 0, order=[0], indegree 1 and 2 become 0, enqueue 1 then 2. Pop 1, order=[0,1], indegree[3]=1. Pop 2, order=[0,1,2], indegree[3]=0, enqueue 3. Pop 3, order=[0,1,2,3]. Length 4, done. If we also had [1,3], indegree[3] would never hit 0 and we would return [].",
        "complexity": ("O(n + e)", "O(n + e)"),
        "edges": [
            "No prereqs: any permutation, commonly 0..n-1",
            "Single edge [1,0]: [0,1] not [1,0]",
            "Cycle of two: []",
            "Disconnected DAGs: concatenate their topo orders in queue-dependent sequence",
        ],
        "mistakes": [
            "Returning a partial order when a cycle exists instead of []",
            "Forgetting isolated courses in the initial queue",
            "Decrementing indegree but enqueueing before it hits 0, which duplicates nodes",
            "Using a stack vs queue is fine for correctness, but mixing it with DFS postorder logic doubles algorithms",
        ],
        "takeaway": "Course Schedule II is Kahn: peel indegree 0, and fail if you cannot peel n nodes.",
        "alternatives": "DFS: on BLACK-paint, push the node; reverse the push list for a topo order. Abort on GRAY. Same O(n+e).",
    },
    180: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        a, b = edges[0]
        c, d = edges[1]
        if a == c or a == d:
            return a
        return b
""",
        "plain": "You get the edge list of a star: n nodes, n-1 edges, every edge incident to one common center. Return that center. The list is unlabeled besides node ids; you do not need n explicitly.",
        "pattern": "A star's center is the unique node of degree n-1; every other node has degree 1. You do not need to count degrees. In a star, the two endpoints of the first edge are {center, leaf}. Exactly one of those two also appears in the second edge. That node is the center.",
        "brute": "Build a degree map over all edges and return the node whose degree is n-1 (or simply the max degree). Correct, O(n) time and space, but it reads the whole input when two edges already decide the answer.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Look at edges[0] = [a,b] and edges[1] = [c,d]. If a equals c or d, a is the center; otherwise b is (it must equal c or d). Constant time, no graph built.",
        "why": "Every edge shares the center. Two distinct edges therefore share exactly one vertex, the center. The other two vertices are distinct leaves. Comparing the first edge's two candidates against the second edge's two endpoints identifies that unique intersection.",
        "walkthrough": "Edges [2,4], [1,2], [2,3]. First edge {2,4}, second {1,2}. 2 appears in the second edge, 4 does not. Return 2. If the list had started [4,2] then [3,2], a=4 is not in {3,2}, so we return b=2. Same center.",
        "complexity": ("O(1)", "O(1)"),
        "edges": [
            "n=3, two edges: still decided by those two",
            "Center labeled 1 vs labeled n: labels do not matter, only overlap",
            "First edge written leaf-first: the `return b` branch",
        ],
        "mistakes": [
            "Building the full adjacency list in an interview when the star property makes two edges enough",
            "Assuming the center is always edges[0][0]",
            "Confusing this with a path (a path of length n-1 is not a star for n>3)",
        ],
        "takeaway": "Star center is the node that shows up in both of the first two edges.",
        "alternatives": "Count degrees in a dict and pick the max. Use if the interviewer withholds the star guarantee.",
    },
    181: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        n = len(graph)
        reverse = [[] for _ in range(n)]
        outdegree = [0] * n
        for u, neighbors in enumerate(graph):
            outdegree[u] = len(neighbors)
            for v in neighbors:
                reverse[v].append(u)

        queue = deque(i for i in range(n) if outdegree[i] == 0)
        safe = [False] * n
        while queue:
            node = queue.popleft()
            safe[node] = True
            for prev in reverse[node]:
                outdegree[prev] -= 1
                if outdegree[prev] == 0:
                    queue.append(prev)

        return [i for i in range(n) if safe[i]]
""",
        "plain": "Directed graph as an adjacency list. A node is eventually safe if every path starting there ends at a terminal (a node with no outgoing edges) — equivalently, it cannot reach a cycle. Return all safe node indices in increasing order.",
        "pattern": "Safe nodes are the complement of 'nodes that can reach a cycle'. Reverse the edges and run Kahn from terminals: a node becomes safe once every original successor is already known safe (its remaining outdegree hits 0). DFS with colors also works: a node is unsafe if a GRAY back-edge is seen from it; memoize the safe/unsafe outcome.",
        "brute": "From every node, DFS and ask whether any path loops. Without memoization this is exponential. Even with a per-source visited set you re-explore overlapping DAG regions.",
        "brute_complexity": ("O(n(n + e))", "O(n)"),
        "optimal": "Build the reverse graph and copy outdegrees. Queue every outdegree-0 node (terminals). While popping: mark safe, and for each predecessor in the reverse graph decrement that predecessor's remaining outdegree; when it hits 0, every original outgoing edge went to a safe node, so enqueue it. Finally list indices where safe is True — already sorted if you scan 0..n-1.",
        "why": "Terminals are safe by definition. If all edges out of u go to safe nodes, every path from u hits a terminal after a finite walk, so u is safe. Anything on a cycle keeps a positive leftover outdegree forever, and anything that can walk to a cycle has a successor that never becomes safe, so it never peels. Kahn on the reverse graph is this inductive peel.",
        "walkthrough": "graph = [[1,2],[2,3],[5],[0],[5],[],[]]. Terminals 5 and 6, outdegree 0. Reverse edges include 2->5 so 2 is a pred of 5, 4->5, 0->1, 0->2, 1->2, 1->3, 3->0. Peel 5: outdegree[2] 1->0, outdegree[4] 1->0; enqueue 2 and 4. Peel 6: nothing. Peel 2: outdegree[0] 2->1, outdegree[1] 2->1. Peel 4: marked safe, no further. Nodes 0,1,3 still have leftover because of the cycle 0-1-3-0. Safe list [2,4,5,6].",
        "complexity": ("O(n + e)", "O(n + e)"),
        "edges": [
            "All terminals (empty neighbor lists): every node is safe",
            "A single cycle covering all nodes: []",
            "Self-loop: that node is unsafe",
            "Node pointing only at a cycle: unsafe even if it is not on the cycle",
        ],
        "mistakes": [
            "Returning nodes that are not on a cycle but can still reach one",
            "Forgetting to sort (Kahn pop order is not sorted); scanning indices avoids an extra sort",
            "Running Kahn on the original graph from indegree 0, which is a different question (sources, not sinks)",
            "Mutating the input adjacency lists while iterating them",
        ],
        "takeaway": "Eventual safe nodes peel from sinks: reverse the graph and Kahn, or DFS-memoize 'this subtree never hits a cycle'.",
        "alternatives": "DFS colors with a `is_safe[node]` cache: GRAY means unsafe (cycle), BLACK after all children safe means safe. Return the True indices.",
    },
    182: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = list(range(n + 1))
        rank = [0] * (n + 1)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> bool:
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            if rank[ra] < rank[rb]:
                parent[ra] = rb
            elif rank[ra] > rank[rb]:
                parent[rb] = ra
            else:
                parent[rb] = ra
                rank[ra] += 1
            return True

        for a, b in edges:
            if not union(a, b):
                return [a, b]
        return []
""",
        "plain": "An undirected graph on n nodes (1..n) is built by adding n edges one at a time. After all edges it is a tree plus one extra edge, so it contains a single cycle. Return the extra edge that should be removed to restore a tree, specifically the last edge in the input that closes a cycle.",
        "pattern": "Union-Find (DSU) with path compression and union by rank. Process edges in order. If the two endpoints are already in the same component, this edge is redundant. Otherwise union them. The first (and only) failed union is the answer because earlier edges formed a forest and this one created the unique cycle.",
        "brute": "After each added edge, DFS/BFS from one end and see if the other is already reachable. That is O(n) per edge, O(n^2) total. You could also build the whole graph and find any cycle, then pick the latest edge on that cycle; more code for the same answer.",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": "parent[i]=i, rank 0. find walks to the root while flattening one hop (path compression). union links the lower-rank root under the higher; on a tie, bump rank. Iterate edges; if find(a)==find(b), return [a,b]; else union. Nodes are 1-indexed, so allocate n+1 slots and ignore index 0.",
        "why": "A tree on k nodes has k-1 edges and one component. Adding an edge inside a component creates a cycle; adding an edge between components does not. DSU's same-root test is exactly 'already connected'. Because we scan in input order, the first same-root edge is the latest edge in the prefix that is cyclic — the one the problem wants when several edges sit on the cycle.",
        "walkthrough": "edges [1,2],[1,3],[2,3]. Union 1-2: roots 1 and 2, link 2 under 1. Union 1-3: 3 under 1. Edge [2,3]: find(2)=1, find(3)=1, same component, return [2,3]. The triangle's last listed edge is the redundant one even though any of the three would leave a tree.",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Triangle of three nodes: last edge of the triangle",
            "A long path plus a closing chord listed last",
            "Redundant edge is the last of n edges, connecting two leaves of an almost-tree",
            "n=3 minimum star vs triangle",
        ],
        "mistakes": [
            "1-index vs 0-index off-by-one in parent size",
            "Returning the first edge of the graph instead of the cycle-closing one",
            "Union without find, which links the wrong nodes once ranks grow",
            "Treating the graph as directed",
        ],
        "takeaway": "Redundant connection: Union-Find in edge order; the first union that fails is the extra edge.",
        "alternatives": "Build adjacency, DFS to recover the cycle, then pick the rightmost input edge whose both ends lie on that cycle. Same answer, more code.",
    },
    183: {
        "imports": "from collections import defaultdict, deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList)
        if endWord not in words:
            return 0

        word_len = len(beginWord)
        patterns = defaultdict(list)
        for word in words:
            for i in range(word_len):
                pattern = word[:i] + "*" + word[i + 1 :]
                patterns[pattern].append(word)

        queue = deque([(beginWord, 1)])
        seen = {beginWord}

        while queue:
            word, length = queue.popleft()
            if word == endWord:
                return length
            for i in range(word_len):
                pattern = word[:i] + "*" + word[i + 1 :]
                for neighbor in patterns[pattern]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        queue.append((neighbor, length + 1))
        return 0
""",
        "plain": "beginWord, endWord, and a dictionary of same-length words. A step changes exactly one letter to another letter, and the result must be in the dictionary (endWord must be in it to be reachable). Return the number of words in the shortest transformation sequence including beginWord, or 0 if endWord is unreachable. beginWord itself may or may not be listed in the dictionary.",
        "pattern": "Unweighted shortest path in an implicit graph: words are vertices; an edge exists when Hamming distance is 1. BFS from beginWord. Building a wildcard map (each word contributes L patterns with one '*' hole) lets you list neighbors in O(L) pattern lookups instead of scanning the whole dictionary or trying 26 letters blindly at every index.",
        "brute": "From the current word, generate every 26*L possible one-letter edit and test set membership. Correct BFS, but the constant is larger and you still need a word set. Comparing the current word to every unused dictionary word for Hamming distance 1 is O(N L) per node and dies on large N.",
        "brute_complexity": ("O(N^2 L)", "O(N L)"),
        "optimal": "If endWord is not in the dictionary, return 0 immediately. Bucket every dictionary word under its L wildcard patterns. BFS a queue of (word, length) starting at (beginWord, 1) — length is words-in-sequence, not edge count, so beginWord is 1, not 0. Mark seen on enqueue. For each dequeued word, look up its L patterns and try each listed neighbor. First time you dequeue (or enqueue) endWord, return that length. If the queue dries, return 0.",
        "why": "Each edge has weight 1, so BFS first-reaching endWord is a shortest word sequence. The wildcard bucket is an adjacency-list construction: two words share a pattern iff they differ only at that hole (or are equal; seen[] blocks self-loops). Starting length at 1 matches 'sequence length = edges + 1'. Impossible paths never enqueue endWord.",
        "walkthrough": "begin=dot, end=log, words={dot,lot,log,dog,cog} wait — use an original set: begin=cat, end=dog, words={cot,cog,dot,dog,lot}. Patterns: cot contributes *ot, c*t, co*; dot contributes *ot, d*t, do*; ... BFS: (cat,1). cat's patterns *at, c*t, ca*. c*t hits cot. Enqueue (cot,2). cot's *ot hits dot and lot; c*t already seen; co* hits cog. Enqueue (dot,3),(lot,3),(cog,3). dot's do* hits dog. Enqueue (dog,4). Dequeue dog, word==end, return 4. Sequence cat-cot-dot-dog. beginWord counted as 1, three edges, length 4. If dog were missing from words, early return 0.",
        "complexity": ("O(N L^2)", "O(N L)"),
        "edges": [
            "endWord not in wordList: 0",
            "beginWord already equal to endWord: constraints usually forbid it; if it happened and end is in the list, BFS returns 1",
            "beginWord not in wordList: still legal, it is only the source",
            "No one-letter path: 0, do not return a partial length",
            "Dictionary with a single word equal to endWord and Hamming 1 from begin: 2",
        ],
        "mistakes": [
            "Starting BFS at length 0, which reports edges instead of words (off by one)",
            "Forgetting the 0-if-impossible return",
            "Requiring beginWord to appear in wordList",
            "Generating neighbors by mutating a list of characters in place and accidentally poisoning the queue's stored word",
            "Using DFS; the first path found is not necessarily shortest",
        ],
        "takeaway": "Word Ladder is BFS on words; wildcard buckets are the adjacency list; answer is steps+1, or 0.",
        "alternatives": "Bidirectional BFS from begin and end until the fronts meet, then sum depths + 1. Same worst case, often faster. 26-letter generation per index is acceptable for L small.",
    },
    184: {
        "imports": "import heapq\nfrom collections import defaultdict\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(list)
        for src, dst in tickets:
            heapq.heappush(graph[src], dst)

        route = []

        def dfs(airport: str) -> None:
            heap = graph[airport]
            while heap:
                nxt = heapq.heappop(heap)
                dfs(nxt)
            route.append(airport)

        dfs("JFK")
        route.reverse()
        return route
""",
        "plain": "A list of airline tickets [from, to], possibly with duplicate routes. You must use every ticket exactly once, start at JFK, and among all Eulerian paths that do that, return the lexicographically smallest airport sequence.",
        "pattern": "Hierholzer's algorithm for an Eulerian path in a directed multigraph. At each airport, always leave via the currently smallest unused destination (min-heap). Recurse first, append the airport after all unused tickets from here are spent (postorder). Reverse the append list at the end. Greedy 'always take the smallest next airport' without the postorder stall-and-rewind gets stuck in a dead-end too early.",
        "brute": "Backtracking: from the current city, try unused tickets in sorted order, mark used, recurse, undo. First complete path in that order is the lexical answer. Correct but factorial in the worst multigraph. Sorting tickets globally and then searching is still exponential.",
        "brute_complexity": ("O(E!)", "O(E)"),
        "optimal": "Push every destination onto a min-heap keyed by airport (defaultdict of heaps). DFS from JFK: while this airport still has a heap entry, pop the smallest destination and recurse. Only when the heap is empty, append the airport to `route`. After the walk, reverse `route`. Each ticket is popped once, so it is used exactly once. Duplicate tickets are separate heap entries, which is what you want.",
        "why": "Hierholzer walks unused edges until it stalls (no unused outgoing edge). The stall point is the current end of the path; you then unwind and splice remaining unused tours from earlier vertices. Appending on exit records that stall order; reversing yields the forward itinerary. Taking the smallest unused edge at each pop enforces lexical order among Eulerian paths because any leftover larger edge is explored only after smaller ones are exhausted from that vertex — and the postorder placement puts dead-end spurs in the right slot instead of prefixing them.",
        "walkthrough": "Tickets JFK->AAA, JFK->BBB, BBB->JFK. Heaps: JFK=[AAA,BBB], BBB=[JFK], AAA=[]. DFS(JFK) pops AAA first (smaller). DFS(AAA) has no edges, appends AAA. Then JFK pops BBB. DFS(BBB) pops JFK. DFS(JFK) now has an empty heap, appends JFK. BBB appends BBB. Original JFK appends JFK. route=[AAA, JFK, BBB, JFK]; reverse = [JFK, BBB, JFK, AAA]. That uses all three tickets. Naive greedy JFK->AAA would die at AAA with unused BBB tickets; Hierholzer's postorder is what delayed AAA until the BBB loop was recorded.",
        "complexity": ("O(E log E)", "O(E)"),
        "edges": [
            "Single ticket JFK->SFO: [JFK, SFO]",
            "Duplicate tickets JFK->JFK twice: both loops must appear",
            "A dead-end airport that is lex-smaller than a necessary cycle: Hierholzer still finishes the cycle first in the reversed sense",
            "Airports that are never a source: they only appear as destinations",
        ],
        "mistakes": [
            "Sorting neighbor lists once and iterating without removing used edges, which reuses tickets",
            "Greedy DFS that appends the airport on entry (preorder) instead of on exit",
            "Using a set of destinations and dropping duplicates, which deletes parallel tickets",
            "Forgetting to reverse the postorder list",
            "Starting at the lex-smallest airport instead of JFK",
        ],
        "takeaway": "Reconstruct itinerary: Hierholzer with min-heaps, postorder append, reverse; each ticket pops once.",
        "alternatives": "Keep a sorted list (or deque after sorting) per airport and pop from the left. Same algorithm, O(E log E) only in the initial sorts. Backtracking is a fallback if Hierholzer is unfamiliar, not the intended solution.",
    },
    185: {
        "imports": "import heapq\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visited = [False] * n
        heap = [(0, 0)]
        total = 0
        connected = 0

        while connected < n:
            cost, i = heapq.heappop(heap)
            if visited[i]:
                continue
            visited[i] = True
            total += cost
            connected += 1
            xi, yi = points[i]
            for j in range(n):
                if not visited[j]:
                    dist = abs(xi - points[j][0]) + abs(yi - points[j][1])
                    heapq.heappush(heap, (dist, j))
        return total
""",
        "plain": "n points on the plane. Cost to connect i and j is Manhattan |xi-xj|+|yi-yj|. Build a spanning tree of the complete graph and return its minimum total cost (connect all points, no cycles, cheapest).",
        "pattern": "Minimum spanning tree on a dense graph. Prim with a binary heap: grow a tree from an arbitrary point, always add the cheapest edge that touches a new vertex. Kruskal with Union-Find on all n^2 edges is the other MST. Implement Prim here because the heap version is natural when you generate Manhattan weights on the fly.",
        "brute": "Enumerate spanning trees or run Prim without a heap (repeatedly scan all unvisited points for the min edge). The scan version is O(n^2) time, which is fine and sometimes faster; the naive 'all subsets of edges' is exponential.",
        "brute_complexity": ("O(n^2 2^n)", "O(n)"),
        "optimal": "visited array, heap of (cost, index) seeded with (0, 0) — zero-cost start at point 0. Repeat: pop the cheapest candidate; skip if that index is already in the tree (stale heap entry). Otherwise add it, pay `cost`, and push Manhattan distances from here to every unvisited point. Stop after n successful adds. The sum of paid costs is the MST weight.",
        "why": "Prim's cut property: the cheapest edge leaving the current tree is in some MST. Stale heap entries appear because we push a new distance every time we add a vertex, without decrease-key; skipping visited pops restores the invariant. Manhattan is just the edge-weight oracle; the MST algorithm does not care that the points are geometric beyond that formula. Starting cost 0 does not add a fake edge.",
        "walkthrough": "Points (0,0), (2,0), (0,2). Heap (0,0). Pop cost 0, add point 0, push (2,1) and (2,2). Pop (2,1), add point 1, pay 2, push (4,2) for (2,0) to (0,2). Pop (2,2) — leftover from point 0 — add point 2, pay 2. connected=3, total=4. The stale (4,2) is never needed. MST is the two axis edges, not the diagonal of length 4.",
        "complexity": ("O(n^2 log n)", "O(n^2)"),
        "edges": [
            "One point: 0",
            "Two points: their Manhattan distance",
            "Colinear points: MST is the adjacent-segment path, not long jumps",
            "Duplicate coordinates: 0-cost edges, still skip visited",
        ],
        "mistakes": [
            "Using Euclidean distance",
            "Paying the heap's stale larger entries instead of skipping visited",
            "Stopping at n-1 pops instead of n successful adds (the first add has cost 0)",
            "Kruskal without sorting edges, or forgetting Union-Find cycle checks",
        ],
        "takeaway": "Connect points with Prim: heap of Manhattan edges, skip visited, sum the n accepted costs.",
        "alternatives": "Kruskal: generate all pairs, sort by Manhattan, union until n-1 edges. O(n^2 log n) as well. Dense Prim with an O(n) min-scan and no heap is O(n^2) time, O(n) space, and is often the fastest in practice.",
    },
    186: {
        "imports": "import heapq\nfrom collections import defaultdict\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        dist = {k: 0}
        heap = [(0, k)]

        while heap:
            d, node = heapq.heappop(heap)
            if d > dist.get(node, float("inf")):
                continue
            for nei, w in graph[node]:
                nd = d + w
                if nd < dist.get(nei, float("inf")):
                    dist[nei] = nd
                    heapq.heappush(heap, (nd, nei))

        if len(dist) < n:
            return -1
        return max(dist.values())
""",
        "plain": "A directed weighted graph on nodes 1..n given as times[i] = [u, v, w] meaning a signal takes w to go u -> v (no reverse unless listed). Inject a signal at node k. Return how long until every node has received it (the maximum shortest-path distance from k). If some node is unreachable, return -1.",
        "pattern": "Single-source shortest paths with non-negative weights: Dijkstra. Binary heap of (distance, node). Because Python's heapq has no decrease-key, you push duplicate entries and skip stale pops: if the popped distance is worse than the best already recorded for that node, continue. The answer is the max recorded distance, or -1 if fewer than n nodes were reached.",
        "brute": "Bellman-Ford |V|-1 relaxation passes over all edges. O(n E), handles negative weights you do not have here. BFS ignoring weights is wrong. DFS cannot find shortest weighted paths.",
        "brute_complexity": ("O(n E)", "O(n)"),
        "optimal": "Adjacency list of directed edges only. dist map starts {k: 0}, heap [(0, k)]. Pop (d, node); if d > dist[node], skip (stale). Otherwise relax each outgoing (nei, w): nd = d + w; if nd improves dist[nei], write it and push (nd, nei). After the heap is empty, if len(dist) < n return -1 else max(dist.values()). Unvisited nodes never enter dist.",
        "why": "With non-negative weights, the first time Dijkstra would pop a node with its final distance is when d equals the true shortest path; later larger heap entries for that node are obsolete and must be ignored. The signal reaches everyone at the time of the slowest shortest path, hence the max. Directed edges mean an undirected mental picture will invent reverse links that are not there.",
        "walkthrough": "n=4, k=2, times [2,1,1],[2,3,1],[3,4,1] — no edge to nowhere else. Heap pops (0,2), relaxes 1 and 3 to dist 1. Pop (1,1) no outgoing. Pop (1,3) relaxes 4 to dist 2. Pop (2,4). dist has 2,1,3,4 all four, max=2. Add nothing for a fifth node: len(dist)<n, -1. A stale example: extra edge 2->4 weight 10 pushed early, then 3->4 weight 1 updates dist[4]=2; when (10,4) pops, 10 > 2, skip.",
        "complexity": ("O(E log E)", "O(n + E)"),
        "edges": [
            "n=1, no edges: 0",
            "k isolated but n>1: -1",
            "Multiple directed edges u->v: Dijkstra naturally keeps the lighter one via relaxation",
            "Graph that is weakly connected undirected but not reachable directed from k: -1",
        ],
        "mistakes": [
            "Building undirected adjacency (the input is directed)",
            "Not skipping stale heap pops and using an outdated d to 'relax' neighbors worse",
            "Returning dist[k] or the sum of distances instead of the max",
            "Treating missing nodes as delay 0 instead of unreachable",
            "0-indexing nodes when they are labeled 1..n",
        ],
        "takeaway": "Network delay is Dijkstra from k on a directed graph; skip stale heap entries; -1 if anyone is missing.",
        "alternatives": "Array-based Dijkstra (scan for the unvisited min) is O(n^2) and good for dense graphs. Bellman-Ford is the negative-weight fallback.",
    },
    187: {
        "imports": "import heapq\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        visited = [[False] * n for _ in range(n)]
        heap = [(grid[0][0], 0, 0)]
        visited[0][0] = True

        while heap:
            t, r, c = heapq.heappop(heap)
            if r == n - 1 and c == n - 1:
                return t
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    heapq.heappush(heap, (max(t, grid[nr][nc]), nr, nc))
        return -1
""",
        "plain": "An n x n grid of distinct heights. You start at (0,0) and may step 4-directionally. You cannot enter a cell until time t is at least that cell's height; you wait as needed. t also has to cover every cell you already stepped on. Return the least t at which you can stand on the bottom-right cell. Equivalently: minimize the maximum height along a path from start to finish.",
        "pattern": "Shortest path where the path cost is the MAX edge/vertex height, not the sum. Dijkstra on that cost: popping a cell with t means t = max height seen on the best path so far; a neighbor is offered t' = max(t, grid[nr][nc]). Binary search on t plus BFS 'can I walk only on cells <= mid?' is the other standard solution.",
        "brute": "DFS/BFS every simple path, track the running max, keep the min over paths. Exponential. Binary search without a connectivity check is meaningless; you must still flood cells <= mid.",
        "brute_complexity": ("O(4^{n^2})", "O(n^2)"),
        "optimal": "Min-heap of (t, r, c), seed (grid[0][0], 0, 0), mark visited on push. Pop the smallest t; if you are at the sink, that t is the answer. For each unseen neighbor, push max(current t, neighbor height). Visited-on-push is valid because the first time a cell is pushed it is via the globally smallest t that could reach any frontier cell, and the cost only stays the same or rises.",
        "why": "The bottleneck of a path is its max vertex. Dijkstra with relaxation nd = max(d, height[nei]) computes the minimum bottleneck from the source (modified Dijkstra / prim-like on a grid). Non-decreasing costs along a path mean the first pop of the sink is optimal. Binary-search+BFS works because reachability on the subgraph {cells <= T} is monotonic in T; the smallest feasible T equals that min-bottleneck.",
        "walkthrough": "Grid [[1,3,2],[4,0,5],[7,6,8]] — original numbers, n=3. Heap starts (1,0,0). Pop t=1, push neighbors: max(1,3)=3 at (0,1), max(1,4)=4 at (1,0). Pop (3,0,1), push max(3,2)=3 at (0,2) and max(3,0)=3 at (1,1). Pop (3,0,2), push max(3,5)=5 at (1,2). Pop (3,1,1), push max(3,6)=6 at (2,1) (4 already visited). Eventually pop (5,1,2) and push max(5,8)=8 at (2,2). A later pop (6,2,1) would push 8 again but visited already. First time we pop (8,2,2) we return 8. A path that waited on 0 in the middle still has to cover 8 at the sink; the bottleneck is 8. On a grid where the sink is small, Dijkstra may finish with t equal to some interior peak you were forced to climb.",
        "complexity": ("O(n^2 log n)", "O(n^2)"),
        "edges": [
            "n=1: return grid[0][0]",
            "Increasing along the top row then down the right column vs a high wall: Dijkstra picks the better bottleneck",
            "The highest cell in the grid is on every path (the sink or source): answer is at least that height",
            "Source taller than everything else: answer is grid[0][0]",
        ],
        "mistakes": [
            "Using ordinary summed Dijkstra, which optimizes travel distance not wait time",
            "Forgetting max(t, grid[nr][nc]) and adding heights instead",
            "Binary search with an exclusive bound that skips the exact height of a required cell",
            "Not counting the start cell's height in the initial t",
        ],
        "takeaway": "Swim in rising water is min-bottleneck path: Dijkstra with t = max(current, next height), or binary search plus flood fill.",
        "alternatives": "Binary search t in [max(start,end), n*n-1] (or [0, max height]) and BFS/DFS on cells with height <= mid. O(n^2 log H). Union-Find: sort cells by height and union neighbors until start and end connect; that height is the answer.",
    },
}
