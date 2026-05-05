import random
import copy

rex = {
    "redface": [["#FF0000", "#FF0000", "#FF0000"], ["#FF0000", "#FF0000", "#FF0000"], ["#FF0000", "#FF0000", "#FF0000"]],
    "greenface": [["#00FF00", "#00FF00", "#00FF00"], ["#00FF00", "#00FF00", "#00FF00"], ["#00FF00", "#00FF00", "#00FF00"]],
    "blueface": [["#0000FF", "#0000FF", "#0000FF"], ["#0000FF", "#0000FF", "#0000FF"], ["#0000FF", "#0000FF", "#0000FF"]],
    "orangeface": [["#FFA500", "#FFA500", "#FFA500"], ["#FFA500", "#FFA500", "#FFA500"], ["#FFA500", "#FFA500", "#FFA500"]],
    "whiteface": [["#FFFFFF", "#FFFFFF", "#FFFFFF"], ["#FFFFFF", "#FFFFFF", "#FFFFFF"], ["#FFFFFF", "#FFFFFF", "#FFFFFF"]],
    "yellowface": [["#FFFF00", "#FFFF00", "#FFFF00"], ["#FFFF00", "#FFFF00", "#FFFF00"], ["#FFFF00", "#FFFF00", "#FFFF00"]]
}

def rotate_90(matrix):
    return [list(row) for row in zip(*matrix[::-1])]

def scramble_cube(cube):
    new_cube = copy.deepcopy(cube)
    faces = list(cube.keys())
    
    # Collect all stickers except centers ([1][1])
    all_stickers = []
    for f in faces:
        for r in range(3):
            for c in range(3):
                if r == 1 and c == 1:
                    continue
                all_stickers.append(new_cube[f][r][c])
    
    random.shuffle(all_stickers)
    
    # Redistribute stickers while preserving centers
    idx = 0
    for f in faces:
        for r in range(3):
            for c in range(3):
                if r == 1 and c == 1:
                    continue
                new_cube[f][r][c] = all_stickers[idx]
                idx += 1
                    
    return new_cube


def colorize(cube):
    def get_ansi(hex_code):
        hex_code = hex_code.lstrip('#')
        r, g, b = tuple(int(hex_code[i:i+2], 16) for i in (0, 2, 4))
        # Use two spaces for a "pixel" look
        return f"\033[48;2;{r};{g};{b}m  \033[0m"

    for face_name, grid in cube.items():
        print(f"\n{face_name.upper()}:")
        for row in grid:
            line = "".join(get_ansi(color) for color in row)
            print(line)

scrambled_rex = scramble_cube(rex)
colorize(scrambled_rex)

