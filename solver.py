from collections import deque
from heapq import heappush, heappop
from itertools import count
from time import perf_counter

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def validate(state):
    if len(state) != 9 or set(state) != set(range(9)):
        raise ValueError("A puzzle must contain each number 0–8 exactly once.")
    return tuple(state)

def solvable(state):
    values = [n for n in state if n != 0]
    inversions = sum(values[i] > values[j]
                     for i in range(len(values))
                     for j in range(i + 1, len(values)))
    return inversions % 2 == 0

def neighbours(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    moves = []
    for dr, dc, label in [(-1, 0, "Up"), (1, 0, "Down"),
                          (0, -1, "Left"), (0, 1, "Right")]:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            target = nr * 3 + nc
            child = list(state)
            child[zero], child[target] = child[target], child[zero]
            moves.append((tuple(child), label))
    return moves

def manhattan(state):
    total = 0
    for index, value in enumerate(state):
        if value == 0:
            continue
        goal_index = value - 1
        r1, c1 = divmod(index, 3)
        r2, c2 = divmod(goal_index, 3)
        total += abs(r1 - r2) + abs(c1 - c2)
    return total

def reconstruct(parent, end):
    path = []
    current = end
    while parent[current] is not None:
        previous, move = parent[current]
        path.append((move, current))
        current = previous
    path.reverse()
    return path

def bfs(start):
    start_time = perf_counter()
    queue = deque([start])
    parent = {start: None}
    explored = 0
    while queue:
        state = queue.popleft()
        explored += 1
        if state == GOAL:
            return reconstruct(parent, state), explored, perf_counter() - start_time
        for child, move in neighbours(state):
            if child not in parent:
                parent[child] = (state, move)
                queue.append(child)
    return None, explored, perf_counter() - start_time

def dfs(start, depth_limit=30):
    start_time = perf_counter()
    stack = [(start, 0)]
    parent = {start: None}
    best_depth = {start: 0}
    explored = 0
    while stack:
        state, depth = stack.pop()
        explored += 1
        if state == GOAL:
            return reconstruct(parent, state), explored, perf_counter() - start_time
        if depth >= depth_limit:
            continue
        for child, move in reversed(neighbours(state)):
            new_depth = depth + 1
            if new_depth < best_depth.get(child, float("inf")):
                best_depth[child] = new_depth
                parent[child] = (state, move)
                stack.append((child, new_depth))
    return None, explored, perf_counter() - start_time

def astar(start):
    start_time = perf_counter()
    serial = count()
    frontier = [(manhattan(start), 0, next(serial), start)]
    parent = {start: None}
    cost = {start: 0}
    explored = 0
    while frontier:
        _, current_cost, _, state = heappop(frontier)
        if current_cost != cost.get(state):
            continue
        explored += 1
        if state == GOAL:
            return reconstruct(parent, state), explored, perf_counter() - start_time
        for child, move in neighbours(state):
            new_cost = current_cost + 1
            if new_cost < cost.get(child, float("inf")):
                cost[child] = new_cost
                parent[child] = (state, move)
                heappush(frontier, (new_cost + manhattan(child), new_cost,
                                    next(serial), child))
    return None, explored, perf_counter() - start_time

def print_board(state):
    for row in range(0, 9, 3):
        print(" ".join("_" if n == 0 else str(n) for n in state[row:row + 3]))
    print()

def main():
    print("AI 8-Puzzle Solver")
    raw = input("Enter 9 numbers separated by spaces (use 0 for blank): ").strip()
    try:
        start = validate([int(x) for x in raw.split()])
    except (ValueError, TypeError):
        print("Invalid input. Example: 1 2 3 4 0 6 7 5 8")
        return
    if not solvable(start):
        print("This puzzle configuration cannot reach the goal state.")
        return
    print("\nChoose algorithm: 1) BFS  2) DFS  3) A*")
    choice = input("> ").strip()
    algorithms = {"1": ("BFS", bfs), "2": ("DFS", dfs), "3": ("A*", astar)}
    if choice not in algorithms:
        print("Choose 1, 2 or 3.")
        return
    name, algorithm = algorithms[choice]
    result, explored, elapsed = algorithm(start)
    print(f"\n{name} results")
    print(f"Nodes explored: {explored}")
    print(f"Time: {elapsed:.6f} seconds")
    if result is None:
        print("No solution found within the search limit.")
        return
    print(f"Solution depth: {len(result)} moves")
    print("Start:")
    print_board(start)
    for move, state in result:
        print(move + ":")
        print_board(state)

if __name__ == "__main__":
    main()
