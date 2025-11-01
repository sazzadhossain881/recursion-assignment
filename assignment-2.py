def draw_sierpinski_triangle(depth):
    size = 2 ** depth
    width = 2 * size
    canvas = [[' ' for _ in range(width)] for _ in range(size)]

    def fill(x, y, size):
        if size == 1:
            canvas[y][x] = '*'
        else:
            half = size // 2
            fill(x, y, half)
            fill(x - half, y + half, half)
            fill(x + half, y + half, half)

    fill(size - 1, 0, size)
    for row in canvas:
        print("".join(row))



if __name__ == "__main__":
    draw_sierpinski_triangle(depth=3)

