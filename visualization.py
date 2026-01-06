# ================================
# visualization.py
# REALISTIC ROAD + COST LEGEND HUD
# ================================

import pygame
import sys

CELL_SIZE = 70
HUD_HEIGHT = 80   # ⬅ increased for legend

# -------- COLORS --------
WHITE = (240, 240, 240)
BLACK = (0, 0, 0)
ASPHALT = (45, 45, 45)
BLOCK = (110, 110, 110)
GREEN = (0, 180, 0)
BLUE = (40, 120, 255)
RED = (220, 0, 0)
YELLOW = (255, 220, 0)
WATER = (0, 120, 200)


# ==================================================
# USER SELECT START & PARKING
# ==================================================
def select_start_and_parking(grid):
    pygame.init()

    ROWS, COLS = len(grid), len(grid[0])
    screen = pygame.display.set_mode(
        (COLS * CELL_SIZE, ROWS * CELL_SIZE + HUD_HEIGHT)
    )
    pygame.display.set_caption("Select Start & Parking")

    font = pygame.font.SysFont(None, 22)
    big_font = pygame.font.SysFont(None, 32)

    start = None
    goal = None

    while True:
        screen.fill(BLACK)

        # HUD text
        screen.blit(font.render("Click START on road", True, WHITE), (10, 10))
        screen.blit(font.render("Click GREEN P for PARKING", True, GREEN), (10, 35))

        # -------- DRAW GRID --------
        for i in range(ROWS):
            for j in range(COLS):
                rect = pygame.Rect(
                    j * CELL_SIZE,
                    i * CELL_SIZE + HUD_HEIGHT,
                    CELL_SIZE,
                    CELL_SIZE
                )
                cell = grid[i][j]

                pygame.draw.rect(screen, ASPHALT, rect)

                if cell == 'X':
                    pygame.draw.rect(screen, BLOCK, rect)
                    pygame.draw.line(screen, RED, rect.topleft, rect.bottomright, 3)
                    pygame.draw.line(screen, RED, rect.topright, rect.bottomleft, 3)

                elif cell == 'H':
                    pygame.draw.line(screen, WHITE,
                        (rect.centerx - 5, rect.top),
                        (rect.centerx - 5, rect.bottom), 2)
                    pygame.draw.line(screen, WHITE,
                        (rect.centerx + 5, rect.top),
                        (rect.centerx + 5, rect.bottom), 2)

                elif cell == 'T':
                    pygame.draw.circle(screen, RED, rect.center, 8)

                elif cell == 'W':
                    pygame.draw.rect(screen, WATER, rect)
                    pygame.draw.circle(screen, WHITE, rect.center, 4)

                elif cell == 'P':
                    pygame.draw.rect(screen, GREEN, rect, border_radius=8)
                    p = big_font.render("P", True, WHITE)
                    screen.blit(p, p.get_rect(center=rect.center))

                pygame.draw.rect(screen, BLACK, rect, 1)

        # -------- START ICON (CAR) --------
        if start:
            sx, sy = start
            cx = sy * CELL_SIZE + 15
            cy = sx * CELL_SIZE + HUD_HEIGHT + 20
            pygame.draw.rect(
                screen, BLUE,
                (cx, cy, CELL_SIZE - 30, CELL_SIZE - 40),
                border_radius=6
            )
            pygame.draw.rect(
                screen, WHITE,
                (cx + 6, cy + 6, CELL_SIZE - 42, 10),
                border_radius=3
            )

        # -------- SELECTED PARKING --------
        if goal:
            gx, gy = goal
            pygame.draw.rect(
                screen, (0, 255, 0),
                (gy * CELL_SIZE, gx * CELL_SIZE + HUD_HEIGHT,
                 CELL_SIZE, CELL_SIZE),
                4
            )

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if my < HUD_HEIGHT:
                    continue

                r = (my - HUD_HEIGHT) // CELL_SIZE
                c = mx // CELL_SIZE

                if grid[r][c] == 'X':
                    continue

                if not start:
                    start = (r, c)
                elif not goal and grid[r][c] == 'P':
                    goal = (r, c)
                    return start, goal

        pygame.display.update()


# ==================================================
# MAIN GAME VISUALIZATION
# ==================================================
def visualize(grid, path, goal, algo="UCS", cost=0):
    pygame.init()

    ROWS, COLS = len(grid), len(grid[0])
    screen = pygame.display.set_mode(
        (COLS * CELL_SIZE, ROWS * CELL_SIZE + HUD_HEIGHT)
    )
    pygame.display.set_caption("Smart Parking Finder")

    font = pygame.font.SysFont(None, 24)
    big_font = pygame.font.SysFont(None, 36)

    visited = set()
    index = 0
    parked = False
    clock = pygame.time.Clock()

    while True:
        screen.fill(BLACK)

        # -------- HUD --------
        screen.blit(
            font.render(f"Algorithm: {algo} | Total Cost: {cost}", True, WHITE),
            (10, 10)
        )

        legend = (
            "Normal(.)=2 | Highway(H)=1 | Traffic(T)=6 | "
            "Water(W)=4 | Parking(P)=3 | Block(X)"
        )
        screen.blit(
            font.render(legend, True, (200, 200, 200)),
            (10, 40)
        )

        # -------- DRAW GRID --------
        for i in range(ROWS):
            for j in range(COLS):
                rect = pygame.Rect(
                    j * CELL_SIZE,
                    i * CELL_SIZE + HUD_HEIGHT,
                    CELL_SIZE,
                    CELL_SIZE
                )
                cell = grid[i][j]

                pygame.draw.rect(screen, ASPHALT, rect)

                if cell == 'X':
                    pygame.draw.rect(screen, BLOCK, rect)
                    pygame.draw.line(screen, RED, rect.topleft, rect.bottomright, 3)
                    pygame.draw.line(screen, RED, rect.topright, rect.bottomleft, 3)

                elif cell == 'H':
                    pygame.draw.line(screen, WHITE,
                        (rect.centerx - 5, rect.top),
                        (rect.centerx - 5, rect.bottom), 2)
                    pygame.draw.line(screen, WHITE,
                        (rect.centerx + 5, rect.top),
                        (rect.centerx + 5, rect.bottom), 2)

                elif cell == 'T':
                    pygame.draw.circle(screen, RED, rect.center, 8)

                elif cell == 'W':
                    pygame.draw.rect(screen, WATER, rect)
                    pygame.draw.circle(screen, WHITE, rect.center, 4)

                elif cell == 'P':
                    pygame.draw.rect(screen, GREEN, rect, border_radius=8)
                    p = big_font.render("P", True, WHITE)
                    screen.blit(p, p.get_rect(center=rect.center))

                pygame.draw.rect(screen, BLACK, rect, 1)

        # -------- PATH TRAIL --------
        for x, y in visited:
            pygame.draw.rect(
                screen, (200, 200, 0),
                (y * CELL_SIZE, x * CELL_SIZE + HUD_HEIGHT,
                 CELL_SIZE, CELL_SIZE),
                3
            )

        # -------- CAR ANIMATION --------
        if index < len(path) and not parked:
            x, y = path[index]
            visited.add((x, y))

            cx = y * CELL_SIZE + 10
            cy = x * CELL_SIZE + HUD_HEIGHT + 20

            body = pygame.Rect(cx, cy, CELL_SIZE - 20, CELL_SIZE - 35)
            pygame.draw.rect(screen, YELLOW, body, border_radius=6)

            pygame.draw.rect(
                screen, WHITE,
                (cx + 8, cy + 6, CELL_SIZE - 36, 12),
                border_radius=4
            )

            pygame.draw.circle(screen, BLACK, (cx + 12, cy + body.height - 2), 5)
            pygame.draw.circle(screen, BLACK, (cx + body.width - 12, cy + body.height - 2), 5)

            pygame.time.delay(250)

            if (x, y) == goal:
                parked = True
            else:
                index += 1

        # -------- SUCCESS OVERLAY --------
        if parked:
            overlay = pygame.Surface(
                (COLS * CELL_SIZE, ROWS * CELL_SIZE),
                pygame.SRCALPHA
            )
            overlay.fill((0, 0, 0, 150))
            screen.blit(overlay, (0, HUD_HEIGHT))

            msg = big_font.render("Parked Successfully!", True, GREEN)
            screen.blit(
                msg,
                msg.get_rect(
                    center=(COLS * CELL_SIZE // 2,
                            HUD_HEIGHT + ROWS * CELL_SIZE // 2)
                )
            )

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        pygame.display.update()
        clock.tick(60)
