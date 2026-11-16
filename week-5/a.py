import heapq

goal = (1, 2, 3, 8, 0, 4, 7, 6, 5)

tests = [
    (1, 2, 3, 8, 4, 0, 7, 6, 5),
    (2, 8, 3, 1, 6, 4, 7, 0, 5)
]

def misplaced(s):
    return sum(1 for i in range(9)
               if s[i] != 0 and s[i] != goal[i])

def manhattan(s):
    d = 0
    for i in range(9):
        if s[i] != 0:
            j = goal.index(s[i])
            r1, c1 = divmod(i, 3)
            r2, c2 = divmod(j, 3)
            d += abs(r1-r2) + abs(c1-c2)
    return d

def display(s):
    for i in range(0, 9, 3):
        print(*s[i:i+3])

def astar(start, heuristic):
    pq = [(heuristic(start), 0, start)]
    visited = {start: 0}
    parent = {}

    while pq:
        f, g, state = heapq.heappop(pq)

        if g != visited[state]:
            continue

        if state == goal:
            path = []
            while state in parent:
                path.append(state)
                state = parent[state]
            path.append(start)
            path.reverse()
            return path

        z = state.index(0)
        r, c = divmod(z, 3)

        for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
            nr, nc = r+dr, c+dc

            if 0 <= nr < 3 and 0 <= nc < 3:
                nz = nr*3 + nc
                new = list(state)
                new[z], new[nz] = new[nz], new[z]
                new = tuple(new)

                ng = g + 1

                if ng < visited.get(new, float('inf')):
                    visited[new] = ng
                    parent[new] = state
                    heapq.heappush(
                        pq, (ng + heuristic(new), ng, new)
                    )

    return None

def run_tests(name, heuristic):
    print("\n", name)
    print("=" * 35)

    for i, start in enumerate(tests, 1):
        print("\nTEST CASE", i)
        print("Initial State:")
        display(start)

        print("Goal State:")
        display(goal)

        print("Initial Heuristic:", heuristic(start))

        path = astar(start, heuristic)

        if path:
            print("\nSolution Steps:")
            for step, state in enumerate(path):
                print("\nStep", step)
                display(state)

            print("\nGoal State Reached!")
            print("Number of Moves:", len(path)-1)
        else:
            print("No solution exists!")

run_tests("HEURISTIC 1: TILES OUT OF PLACE", misplaced)
run_tests("HEURISTIC 2: MANHATTAN DISTANCE", manhattan)

