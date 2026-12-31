"""The original table: its ways, buttons and points."""
import math
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from classic import (BALLS, BUMPERS, CAVE_GATE, FREE_GATE, KICKER, LANES,
                     LEFT, LIGHTS, MOVING, POINTS, READY, RIGHT, STEP,
                     TOP_GATE, WAYS, Wildfire)
from players import OVER

ALL_WAYS = [(at, way) for at, ways in WAYS.items() for way in ways] + [
    (at, way) for at, p in POINTS.items() for way in (*p.good, *p.miss)]


def on(at, route=(), **how):
    """A game where the ball is on its way."""
    game = Wildfire(**how)
    game.state, game.at = MOVING, at
    game.go(route, 1.0)
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.events]


def test_every_way_leads_to_a_feature_in_small_steps():
    ends = {*WAYS, *POINTS, 37, 48, *LANES}
    for at, way in ALL_WAYS:
        assert way[-1] in ends
        for one, two in zip((at, *way), way):
            assert math.dist(LIGHTS[one], LIGHTS[two]) < 47


def test_a_harder_shot_goes_farther():
    first = {}
    for hold in (0.05, 0.3, 0.6, 1.2):
        lanes = []
        for seed in range(12):
            game = Wildfire(seed=seed)
            game.shoot_down()
            game.update(hold)
            game.shoot_up()
            while "lane" not in kinds(game):
                game.update(0.01)
            lanes.append(next(e[1] for e in game.events if e[0] == "lane"))
        first[hold] = sum(lanes) / 12            # 12 is left, 14 right
    assert first[0.05] > first[0.3] > first[0.6]
    assert first[1.2] < 13                       # around the arch and back


@pytest.mark.parametrize("lane, bumper", LANES.items())
def test_a_lane_lights_its_bumper(lane, bumper):
    game = on(9, (lane,))
    game.update(0.3)
    assert game.me.score == 1 and game.me.bumpers == {bumper}
    assert abs(LIGHTS[lane][0] - LIGHTS[bumper][0]) < 7      # below it


def test_bumpers():
    for at in BUMPERS:
        game = on(23, (at,))
        game.update(0.25)
        assert game.me.score == 1
        game = on(23, (at,))
        game.me.bumpers.add(at)
        game.update(0.25)
        assert game.me.score == 3


def test_the_time_of_the_press_chooses_the_way():
    """Early is the first way of the flipper, and late the last one."""
    for at in (45, 47, 27, 31):
        side, good = POINTS[at].side, POINTS[at].good
        seen = []
        for part in range(5):
            game = on(43, (at,))
            game.update(game.window * (part * 0.2 + 0.08))
            game.flip(side)
            seen.append(tuple(game.route))
        assert seen == list(good)


def test_the_wrong_side_and_the_wrong_time():
    game = on(43, (45,))
    game.flip(RIGHT)
    assert game.route == [45]
    game = on(43, (46, 45))                      # too early
    game.flip(LEFT)
    assert game.route == [46, 45]
    game = on(43, (45,))                         # not at all
    game.update(1.2)
    assert game.me.ball == 2                     # out, between the two


def test_targets_count_once_in_a_turn():
    game = on(26, (15,))
    game.update(0.25)
    assert game.me.score == 5 and KICKER not in game.lit
    game.go((15,), 1.0)
    game.update(0.25)
    assert game.me.score == 5
    game.lost("out")
    assert KICKER in game.lit                    # lit again


def test_the_gates():
    game = on(22, (21,))
    game.lit.discard(TOP_GATE)
    game.update(0.25)
    assert game.route[-1] == 11 and game.arch    # back to the lanes
    game = on(39, (36,))
    game.lit.discard(FREE_GATE)
    game.update(2)
    assert game.state == READY and game.me.ball == 1
    assert "free ball" in kinds(game)


def test_the_cave():
    game = on(38, (34,))
    game.lit.discard(CAVE_GATE)
    game.update(0.25)
    assert game.me.score == 1
    game = on(38, (34,))
    game.lit.clear()
    game.me.bumpers = set(BUMPERS)
    game.update(0.25)
    assert game.me.score == 10
    game.lost("out")
    assert game.me.score == 10 + 15 + 20 + 40


def test_the_kicker_saves_the_ball():
    game = on(33, (37,))
    game.update(0.25)
    assert game.me.ball == 2 and game.me.score == 1
    game = on(33, (37,))
    game.lit.discard(KICKER)
    game.update(0.25)
    assert game.state == MOVING and "kicked" in kinds(game)


def test_the_hole_gives_points_for_each_second():
    game = on(42, (35,))
    game.update(0.22)
    held = game.me.score
    for _ in range(600):
        game.update(0.01)
        if "thrown out" in kinds(game):
            break
        held = game.me.score
    assert 1 <= held <= 5 and "thrown out" in kinds(game)


def test_tilt():
    game = on(23, (22, 21))
    game.me.bumpers = set(BUMPERS)
    game.flip(LEFT)
    game.flip(RIGHT)
    game.flip(LEFT)
    assert not game.tilted                       # two of each side
    game.update(0.2)
    game.flip(LEFT)
    assert game.tilted
    game.update(1)
    assert game.me.ball == 2 and game.me.score == 0      # and no bonus
    game = on(23, (22, 21))
    for _ in range(4):                           # slower presses
        game.flip(LEFT)
        game.go((22, 21), 1.0)
        game.update(0.55)
        game.go((22, 21), 1.0)
    assert not game.tilted


def test_players_take_turns_and_keep_their_bumpers():
    game = Wildfire(2)
    game.me.bumpers.add(18)
    for ball in range(BALLS):
        for who in (0, 1):
            assert (game.who, game.me.ball) == (who, ball + 1)
            game.lost("out")
    assert game.state == OVER and game.players[0].bumpers == {18}


@pytest.mark.parametrize("speed", STEP)
def test_whole_games_are_the_same_in_any_steps(speed):
    def play(seed, step):
        game, dice = Wildfire(1, speed, seed), random.Random(seed)
        while not (game.state == OVER and game.me.ball == BALLS):
            if game.state == READY:
                game.shoot_down()
                game.update(0.5)
                game.shoot_up()
            game.update(step)
            if round(game.ticks) % 40 == 0 and dice.random() < 0.7:
                game.flip(dice.choice((LEFT, RIGHT)))
            assert game.ticks < 400000
        return game.me.score, game.ticks
    for seed in range(4):
        assert play(seed, 0.01) == play(seed, 0.01)
        game = Wildfire(1, speed, seed)
        other = Wildfire(1, speed, seed)
        for one, step, count in ((game, 0.01, 600), (other, 0.06, 100)):
            one.shoot_down()
            one.update(0.3)
            one.shoot_up()
            for _ in range(count):
                one.update(step)
        assert (game.at, game.me.score) == (other.at, other.me.score)


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "original")
    return app


def shoot(app, seconds=0.3):
    app.key(pygame.K_SPACE)
    run_for(app, seconds)
    app.key_up(pygame.K_SPACE)


def test_a_player_who_only_listens(app):
    """Press when the signal sounds, and the ball stays much longer."""
    scores = []
    for listens in (False, True):
        total = 0
        for seed in range(6):
            app.start_play("The original game", seed)
            g = app.game
            while app.game.state != OVER and app.now:
                if g.state == READY:
                    shoot(app)
                before = len(app.played)
                app.update(0.02)
                for sound in app.played[before:]:
                    if listens and sound[1] == "ready":
                        app.key(pygame.K_LEFT if sound[2] == "left"
                                else pygame.K_RIGHT)
            total += g.me.score
        scores.append(total)
    assert scores[1] > scores[0] * 1.5
    run_for(app, 2)
    assert "game is over" in app.spoken[-1]


def test_the_shooter_can_be_pressed_twice(app):
    app.set_option("Shooter", "press twice")
    app.start_play("The original game", 2)
    app.key(pygame.K_SPACE)
    app.key_up(pygame.K_SPACE)
    run_for(app, 0.5)
    assert app.game.state == "shooting" and app.game.power == 2
    app.key(pygame.K_SPACE)
    assert app.game.state == MOVING


def test_speeds_players_and_words(app):
    app.set_option("Players", "2")
    app.start_play("The original game", 2)
    run_for(app, 1)
    assert "Player 1, ball 1" in app.spoken[-1]
    app.key(pygame.K_3)
    assert app.game.speed == 3
    shoot(app)
    app.key(pygame.K_1)
    assert app.game.speed == 3                   # only before a shot
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 10
    app.draw()


@pytest.mark.parametrize("stop", [pygame.K_f, pygame.K_p])
def test_stop_tells_the_table_and_counts_in(app, stop):
    app.start_play("The original game", 2)
    shoot(app)
    run_for(app, 0.5)
    app.key(stop)
    ticks = app.game.ticks
    run_for(app, 1)
    assert app.game.ticks == ticks and "Targets to hit" in app.spoken[-1]
    app.key(stop)
    run_for(app, 1.1)
    assert app.game.ticks == ticks and heard(app, "count_in")
    run_for(app, 0.5)
    assert app.game.ticks > ticks
