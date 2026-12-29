"""The tables with a rolling ball."""
import math
import random

import pygame
import pytest
from helpers import make_app, run_for

from game import (AGAIN, FASTEST, LEFT, MOVING, READY, RIGHT, SHOTS, SIZE,
                  TABLES, WALL, Pinball)
from main import App
from players import OVER


def rolling(x, y, vx=0.0, vy=0.0, table="Comet", **how):
    game = Pinball(TABLES[table], 1, **how)
    game.x, game.y, game.vx, game.vy = x, y, vx, vy
    game.state, game.inside = MOVING, True
    game.take_events()
    return game


def shoot(game, power=2):
    game.shoot_down()
    game.power = power
    game.shoot_up()


def test_walls_turn_the_ball_around():
    game = rolling(0.5, 10, -6)
    game.update(0.1)
    assert game.vx > 0 and game.x >= SIZE - 1e-9
    game = rolling(WALL - 0.5, 10, 6)
    game.update(0.1)
    assert game.vx < 0 and game.x < WALL


def test_a_bumper_throws_the_ball_away():
    game = rolling(4.15, 5.7, 0, 1)
    game.update(0.15)
    assert game.vy < -5 and game.score == 200


def test_one_touch_counts_once():
    game = rolling(4.15, 5.7, 0, 1)
    assert game.counts("x") and not game.counts("x")
    game.update(AGAIN + 0.02)
    assert game.counts("x")


def test_targets_and_their_bonus():
    game = rolling(0.6, 5.6, -5)
    game.update(0.1)
    assert game.dark == {"upper left star"} and game.score == 250
    game.dark = {t.name for t in game.table.targets} - {"upper left star"}
    game.counted.clear()
    game.x, game.vx = 0.6, -5
    game.update(0.1)
    assert game.score == 500 + 2000 and not game.dark


@pytest.mark.parametrize("table", TABLES)
@pytest.mark.parametrize("power", range(len(SHOTS)))
def test_every_shot_comes_onto_the_table(table, power):
    for seed in range(5):
        game = Pinball(TABLES[table], seed)
        shoot(game, power)
        game.update(2)
        assert game.inside


def test_the_flippers():
    """Near the outer end the ball goes up on its side, and near the tip
    across the table."""
    ways = []
    for x, y in ((2.2, 12.1), (3.4, 12.7)):
        game = rolling(x, y)
        game.flip(LEFT)
        assert game.vy < -8
        ways.append(game.vx)
    assert ways[0] < 0 < ways[1]
    game = rolling(4.9, 12.7)
    game.flip(LEFT)
    assert game.vy >= 0                          # the other side
    game.flip(RIGHT)
    assert game.vy < -8 and game.vx < 0


def test_the_stroke_is_short():
    game = rolling(3.0, 11.0, 0, 2)
    game.flip(LEFT)
    game.update(0.35)
    assert not game.good                         # much too early
    game = rolling(3.0, 11.75, 0, 3)
    game.flip(LEFT)
    game.update(0.08)
    assert game.good == 1                        # just in time


def test_a_held_flipper_stays_up():
    game = rolling(4, 5)
    game.flip(LEFT, True)
    game.update(0.6)
    assert game.up[LEFT] > 0
    game.let_go(LEFT)
    game.update(0.3)
    assert game.up[LEFT] == 0


def test_three_balls():
    game = Pinball(TABLES["Comet"])
    for ball in (1, 2, 3):
        assert game.ball == ball and game.state == READY
        game.state, game.inside, game.x, game.y = MOVING, True, 4.15, 14.5
        game.update(0.2)
    assert game.state == OVER


@pytest.mark.parametrize("table", TABLES)
def test_whole_games(table):
    """The ball stays on the table, and the steps do not matter."""
    def play(seed, chunk):
        game, dice, plan = Pinball(TABLES[table], seed), random.Random(
            seed), None
        while game.state != OVER and game.ticks < 60000:
            if game.state == READY:
                shoot(game, dice.randrange(4))
            for _ in range(5 // chunk):
                game.update(0.01 * chunk)
            assert -0.1 < game.x < 9.1 and -0.1 < game.y < 15
            assert math.hypot(game.vx, game.vy) < FASTEST + 1
            for event in game.take_events():
                if event[0] == "near" and dice.random() < 0.6:
                    plan = event[1]
            if plan:
                game.flip(plan)
                plan = None
        return game.score, game.ticks
    for seed in range(3):
        score, ticks = play(seed, 1)
        assert (score, ticks) == play(seed, 5) and ticks < 60000


def test_the_time_game():
    game = Pinball(TABLES["Comet"], seconds=5)
    game.update(9)                               # the shooter costs none
    assert game.left == 5
    while game.state != OVER:
        if game.state == READY:
            shoot(game)
        game.update(0.05)
    assert game.left == 0 and ("time left", 3) in game.events


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "extended")
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 1, 0.05)
    app.draw()
    app.key(pygame.K_SPACE)
    run_for(app, 0.5, 0.05)
    app.draw()
    app.key_up(pygame.K_SPACE)
    run_for(app, 1, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game"


def test_a_player_who_only_listens(app):
    hits = []
    for listens in (False, True):
        app.start_play("Flipper practice", 4)
        while app.game.state != OVER:
            before = len(app.played)
            app.update(0.02)
            for sound in app.played[before:]:
                if listens and sound[1] == "ready":
                    app.key(pygame.K_LEFT if sound[2] == "left"
                            else pygame.K_RIGHT)
        hits.append(app.game.good)
    assert hits[0] == 0 and hits[1] >= 8
    run_for(app, 2)
    assert "you hit" in app.spoken[-1]


def test_losing_the_window_lets_the_shooter_go(app):
    app.start_play("Comet", 4)
    app.key(pygame.K_SPACE)
    run_for(app, 0.2)
    app.let_go()
    assert app.game.state == MOVING


def test_changed_rules_do_not_count_as_a_record(app):
    app.set_option("Balls in a game", "5")
    app.start_play("Comet", 4)
    assert not app.now.RECORD and app.game.balls == 5
