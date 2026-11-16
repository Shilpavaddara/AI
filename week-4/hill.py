from itertools import combinations

N = 4

def calculate_cost(state):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def display_board(state):
    for row in range(N):
        for col in range(N):
            if state[col] == row:
                print(" Q ", end="")
            else:
                print(" . ", end="")
        print()


def get_neighbors(state):
    neighbors = []

    for i, j in combinations(range(N), 2):
        new_state = state.copy()
        new_state[i], new_state[j] = new_state[j], new_state[i]

        neighbors.append((new_state, calculate_cost(new_state), i, j))

    return neighbors


def hill_climbing():
    current = [3, 1, 2, 0]
    step = 1

    print("HILL CLIMBING ALGORITHM - 4 QUEENS")
    print("-----------------------------------")

    while True:
        current_cost = calculate_cost(current)

        print("\nStep", step)
        print("Current State:", current)
        print("Current Cost:", current_cost)

        print("\nNeighbor States and Costs:")

        neighbors = get_neighbors(current)

        for state, cost, i, j in neighbors:
            print(f"Swap (x{i}, x{j}) -> {state} | Cost = {cost}")

        best = min(neighbors, key=lambda x: (x[1], x[2], x[3]))

        best_state, best_cost, i, j = best

        print("\nBest Neighbor:", best_state)
        print("Best Cost:", best_cost)

        if best_cost >= current_cost:
            print("\nNo better neighbor found.")
            print("Hill Climbing Terminated.")
            break

        print(f"Selected Swap: (x{i}, x{j})")
        current = best_state
        step += 1

        if best_cost == 0:
            break

    print("\nFINAL SOLUTION")
    print("--------------")
    print("State:", current)
    print("Cost:", calculate_cost(current))

    print("\nChessboard:")
    display_board(current)

    if calculate_cost(current) == 0:
        print("\nGoal State Reached Successfully!")


hill_climbing()  
