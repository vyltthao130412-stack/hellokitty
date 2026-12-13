import os
import random
import time
import shutil

# Mau sac
GREEN = "\033[92m"
DARK_GREEN = "\033[32m"
LIGHT_GREEN = "\033[38;5;46m"
GOLD = "\033[93m"
WHITE = "\033[97m"
BLUE = "\033[96m"
RESET = "\033[0m"

WIDTH = 65
HEIGHT = 27

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def color(text, c):
    return c + text + RESET

def draw_tree():
    clear()

    print("\n" + " " * 31 + color("✦", GOLD))
    print(" " * 30 + color("★", GOLD))
    print()

    # Nen tuyet
    snow = set()
    for _ in range(100):
        x = random.randint(0, WIDTH - 1)
        y = random.randint(0, HEIGHT - 1)
        snow.add((x, y))

    for y in range(HEIGHT):
        line = [" "] * WIDTH

        # Tuyet
        for x, sy in snow:
            if sy == y:
                line[x] = color(".", WHITE)

        # Than cay
        tree_width = int(2 + y * 1.12)
        start = WIDTH // 2 - tree_width // 2
        end = WIDTH // 2 + tree_width // 2

        for x in range(start, end + 1):
            if 0 <= x < WIDTH:
                char = random.choice(
                    ["%", "&", "X", "W", "V", "*", "#", "x"]
                )

                c = random.choice(
                    [GREEN, DARK_GREEN, LIGHT_GREEN]
                )

                line[x] = color(char, c)

        # Day den trang va vang
        if y in [15, 16, 17]:
            for x in range(start, end + 1):
                if random.random() > 0.25:
                    char = random.choice(["=", "-", "*", "~"])
                    c = random.choice([GOLD, WHITE])
                    line[x] = color(char, c)

        # Qua trang tri
        if y in [7, 12, 20]:
            for _ in range(3):
                x = random.randint(start, end)
                if 0 <= x < WIDTH:
                    line[x] = color("●", GOLD)

        print("".join(line))

    # Than cay
    print(" " * 30 + color("|||", GOLD))
    print(" " * 30 + color("|||", GOLD))
    print()

    print(" " * 19 + color("MERRY CHRISTMAS", GOLD))
    print(" " * 23 + color("❄  2026  ❄", BLUE))

while True:
    draw_tree()
    time.sleep(0.8)