def solve_maze(maze):
    start, end = find_points(maze)
    all_paths = []
    visited = set()

    def backtrack(x, y, path):
        if not (0 <= x < len(maze) and 0 <= y < len(maze[0])): 
            return
        if maze[x][y] == '1' or (x, y) in visited:
            return

        path.append((x, y))
        visited.add((x, y))

        if (x, y) == end:
            all_paths.append(path.copy())
        else:
            backtrack(x + 1, y, path)
            backtrack(x - 1, y, path)
            backtrack(x, y + 1, path)
            backtrack(x, y - 1, path)

        path.pop()
        visited.remove((x, y))

    backtrack(*start, [])
    
    if not all_paths:
        return None
    shortest_path = min(all_paths, key=len)
    return shortest_path


def find_all_paths(maze):
    start, end = find_points(maze)
    all_paths = []
    visited = set()

    def backtrack(x, y, path):
        if not (0 <= x < len(maze) and 0 <= y < len(maze[0])):
            return
        if maze[x][y] == '1' or (x, y) in visited:
            return

        path.append((x, y))
        visited.add((x, y))

        if (x, y) == end:
            all_paths.append(path.copy())
        else:
            backtrack(x + 1, y, path)
            backtrack(x - 1, y, path)
            backtrack(x, y + 1, path)
            backtrack(x, y - 1, path)

        path.pop()
        visited.remove((x, y))

    backtrack(*start, [])
    return all_paths


def find_points(maze):
    start = end = None
    for i in range(len(maze)):
        for j in range(len(maze[0])):
            if maze[i][j] == 'S':
                start = (i, j)
            elif maze[i][j] == 'E':
                end = (i, j)
    return start, end


maze = [
    ['S', '0', '1', '0', '0'],
    ['0', '1', '0', '1', '0'],
    ['0', '0', '0', '1', '0'],
    ['1', '1', '0', '0', 'E']
]

shortest = solve_maze(maze)
print("Shortest Path:", shortest)
print("All Paths:", find_all_paths(maze))
