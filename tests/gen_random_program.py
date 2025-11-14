from string import * # pyright: ignore[reportWildcardImportFromLibrary]
from random import randint, random, choice

SIZE = 10000
var = -1
lines = 0

vals = {str(x): x for x in range(-10, 11)}

while lines < SIZE:
    right_left = str(randint(-10, 10)) if var == -1 or random() < 0.4 else ascii_letters[randint(0, var)]
    op = choice(["+"] * 4 + ["-"] * 3 + ["*"] * 2)
    right_right = str(randint(-10, 10)) if var == -1 or random() < 0.4 else ascii_letters[randint(0, var)]

    # if op == "//" and (vals[right_right] == 0):
    #     continue

    if right_left == "0": right_left = "1"
    if right_right == "0": right_right = "1"

    left_id = randint(0, min(var + 1, len(ascii_letters) - 1))
    var = max(var, left_id)
    left = ascii_letters[left_id]

    # match op:
    #     case "+": vals[left] = vals[right_left] + vals[right_right]
    #     case "-": vals[left] = vals[right_left] - vals[right_right]
    #     case "*": vals[left] = vals[right_left] * vals[right_right]
    #     case "//": vals[left] = vals[right_left] // vals[right_right]
    #     case _: pass

    print(ascii_letters[left_id], "=", right_left, op, right_right)
    lines += 1