"""Draws LED Pinball: the handheld of 1979, and tables with a rolling ball.
"""
import math

import pygame

from classic import (BALLS, BUMPERS, CAVE_GATE, FREE_GATE, KICKER, LEFT,
                     LIGHTS, READY, RIGHT, SHOOTING, TOP_GATE)
from device import AMBER, CYAN, Device
from game import FLIPPERS, FRAME, GATE, WALL
from handheld import LEFTS, RIGHTS
from panel import BLACK, RED, WHITE, YELLOW
from players import OVER

DARK = (60, 14, 18)


class Board(Device):
    CASE, TRIM = (92, 34, 18), (255, 160, 90)

    # ---- the original ----------------------------------------------------
    def wildfire(self, surface, game) -> None:
        scale, left, top = 3.0, 452, 142

        def at(place):
            return (round(left + place[0] * scale),
                    round(top + place[1] * scale))
        case = (232, 120, 52)
        self.body(surface, (430, 134, 340, 540), case, radius=22)
        pygame.draw.polygon(surface, BLACK if self.contrast else case, (
            (432, 330), (372, 370), (372, 500), (432, 540)))
        pygame.draw.polygon(surface, BLACK if self.contrast else case, (
            (768, 330), (828, 370), (828, 500), (768, 540)))
        pygame.draw.rect(surface, BLACK if self.contrast else (26, 6, 10),
                         (444, 142, 312, 522), border_radius=12)
        for x, key, label in ((354, LEFTS[0], "LEFT\nFLIPPER"),
                              (746, RIGHTS[0], "RIGHT\nFLIPPER")):
            self.key(surface, (x, 400, 100, 70), label, key,
                     (150, 60, 24), WHITE, 16)
        self.key(surface, (700, 600, 52, 52), "", pygame.K_SPACE,
                 (200, 60, 40), lit=game.state == SHOOTING)
        ink = WHITE if self.contrast else (190, 90, 40)
        self.outline(surface, at, ink)
        self.segments_at(surface, at((49, 7)), self.shown_text(game), 15,
                         RED)
        # what is lit
        me = game.me
        for i, one in enumerate(BUMPERS):
            x, y = at(LIGHTS[one])
            pygame.draw.circle(surface, ink, (x, y), 17, 3)
            if one in me.bumpers:
                pygame.draw.circle(surface, self.lit((170, 40, 40)), (x, y),
                                   11)
        ball = game.at if game.state != OVER else 0
        for number, place in LIGHTS.items():
            x, y = at(place)
            if number == ball:
                self.light(surface, (x, y), "dot", RED, 9)
            elif number not in BUMPERS and not self.contrast:
                pygame.draw.circle(surface, DARK, (x, y), 4)
        bars = {TOP_GATE: ((11, 74), (12, 67)),
                CAVE_GATE: ((29, 121), (35, 117)),
                FREE_GATE: ((80, 112), (82, 106))}
        for name, (a, b) in bars.items():
            self.bar(surface, at(a), at(b), name in game.lit)
        self.bar(surface, at((11, 156)), at((19, 156)),
                 KICKER not in game.lit)
        for side, lines in ((LEFT, (((35, 153), (41, 147)),
                                    ((15, 87), (22, 84)))),
                            (RIGHT, (((63, 153), (57, 147)),
                                     ((77, 85), (84, 87))))):
            for a, b in lines:
                self.bar(surface, at(a), at(b),
                         game.shown.get(side, 0) > game.ticks)
        self.lamp(surface, at((23, 43)), game.tilted, RED, 7)
        self.text(surface, "TILT", at((12, 43)), 13, ink)
        # the same in words beside it
        for i, (name, on) in enumerate((
                ("LEFT BUMPER", 18 in me.bumpers),
                ("LOWER BUMPER", 29 in me.bumpers),
                ("RIGHT BUMPER", 25 in me.bumpers),
                ("TOP ARCH GATE", TOP_GATE in game.lit),
                ("CAVE GATE", CAVE_GATE in game.lit),
                ("FREE BALL GATE", FREE_GATE in game.lit),
                ("KICKER ON", KICKER not in game.lit),
                ("CAVE LIT", game.cave_lit))):
            y = 180 + i * 44 if i < 4 else 180 + (i - 4) * 44
            x = 100 if i < 4 else 880
            self.lamp(surface, (x, y), on, RED, 9)
            image = self.font(20).render(name, True, WHITE)
            surface.blit(image, (x + 22, y - 12))
        for i, player in enumerate(game.players):
            mark = ">" if i == game.who and len(game.players) > 1 else ""
            self.text(surface, f"{mark} {player.score * 1000:,}",
                      (190, 540 + i * 36), 28, YELLOW if mark else WHITE)

    def shown_text(self, game) -> str:
        """Player and ball before a shot, and the score after it."""
        if game.state == READY:
            return f"{game.who + 1}-{game.me.ball}"
        if game.state == OVER and game.me.ball == BALLS:
            who = game.ticks // 200 % len(game.players)
            return f"{game.players[who].score % 1000:>3}"
        return f"{game.me.score % 1000:>3}"

    def outline(self, surface, at, ink) -> None:
        """The walls of the table."""
        arch = [at((49 + 47 * math.cos(math.radians(a)),
                    66 - 50 * math.sin(math.radians(a))))
                for a in range(0, 181, 10)]
        pygame.draw.lines(surface, ink, False, [
            at((96, 144)), *arch, at((2, 158))], 3)
        for line in (((87, 144), (87, 64), (80, 50)),        # the chute
                     ((29, 38), (29, 48)), ((42, 38), (42, 48)),
                     ((56, 38), (56, 48)), ((69, 38), (69, 48)),
                     ((12, 80), (14, 66), (14, 56)),
                     ((22, 126), (22, 150), (34, 160), (43, 167)),
                     ((87, 144), (76, 150), (64, 160), (55, 167)),
                     ((27, 118), (27, 104), (40, 104), (40, 114))):
            pygame.draw.lines(surface, ink, False, [at(p) for p in line], 3)
        pygame.draw.circle(surface, ink, at(LIGHTS[35]), 13, 2)

    def bar(self, surface, a, b, on) -> None:
        """A long light."""
        pygame.draw.line(surface, self.lit(RED) if on and not self.contrast
                         else WHITE if on else (70, 70, 70)
                         if self.contrast else DARK, a, b, 7 if on else 4)

    # ---- the other tables ------------------------------------------------
    def table(self, surface, game) -> None:
        scale, left, top = 35, 440, 138

        def at(x, y):
            return round(left + x * scale), round(top + y * scale)
        pygame.draw.rect(surface, BLACK if self.contrast else (12, 14, 26),
                         (left, top, 9 * scale, 15 * scale))
        ink = WHITE if self.contrast else (130, 140, 200)
        for x1, y1, x2, y2 in (*FRAME, GATE, *game.table.walls):
            pygame.draw.line(surface, ink, at(x1, y1), at(x2, y2), 5)
        for lane in game.table.lanes:
            self.lamp(surface, at(lane.x, lane.y), lane.name
                      in game.counted, AMBER, 8)
        for i, bumper in enumerate(game.table.bumpers):
            hit = bumper.name in game.counted
            color = self.lit((RED, CYAN, AMBER)[i])
            pygame.draw.circle(surface, WHITE if self.contrast else color,
                               at(bumper.x, bumper.y),
                               round(bumper.r * scale), 0 if hit else 6)
        for target in game.table.targets:
            x1, y1, x2, y2 = target.line
            self.bar(surface, at(x1, y1), at(x2, y2),
                     target.name not in game.dark)
        for side, (pivot, low, high) in FLIPPERS.items():
            tip = high if game.up[side] > 0 else low
            pygame.draw.line(surface, YELLOW, at(*pivot), at(*tip), 12)
            pygame.draw.circle(surface, YELLOW, at(*pivot), 8)
        if game.state != OVER:
            self.light(surface, at(game.x, game.y), "dot", RED, 11)
        self.text(surface, game.table.name.upper(), (230, 180), 40)
        for i, target in enumerate(game.table.targets):
            self.lamp(surface, (110, 250 + i * 44), target.name
                      not in game.dark, RED, 9)
            image = self.font(20).render(target.name.upper(), True, WHITE)
            surface.blit(image, (132, 238 + i * 44))
        self.key(surface, (120, 560, 130, 70), "LEFT\nFLIPPER", LEFTS[0],
                 size=18)
        self.key(surface, (950, 560, 130, 70), "RIGHT\nFLIPPER", RIGHTS[0],
                 size=18)
        self.key(surface, (800, 460, 130, 70), "SHOOTER", pygame.K_SPACE,
                 (200, 60, 40), WHITE, 18, game.state == SHOOTING)
        if game.state == SHOOTING:
            x, y = at(WALL + 0.35, 14.4)
            for i in range(game.power + 1):
                pygame.draw.rect(surface, YELLOW, (x - 8, y - 22 - i * 20,
                                                   16, 14))


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (150, 54, 26), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (90, 90, 844, 844), border_radius=80)
    pygame.draw.circle(big, RED, (512, 370), 120)
    pygame.draw.circle(big, AMBER, (512, 370), 190, 24)
    for way in (-1, 1):
        pygame.draw.line(big, YELLOW, (512 + way * 330, 640),
                         (512 + way * 90, 790), 70)
