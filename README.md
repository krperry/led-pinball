# LED Pinball

Pinball for blind and sighted players. The original game plays like Parker
Brothers' Wildfire of 1979: a table with 48 small lights, where the ball jumps
from light to light, with four flippers, three bumpers, a cave and a tilt. You
can play it entirely by ear, and both kinds of player play the same game by
the same rules.

The extended games are three new tables where the ball really rolls and
bounces.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-pinball/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none. Stereo headphones are best, but one ear or
one speaker is enough.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like Parker Brothers' Wildfire of 1979. You have five balls. Hold
Space and let go: the longer you hold it, the harder is the shot, and the
farther to the left the ball falls into one of three lanes. All points are
thousands.

Left and Right Arrow are the flippers, two on each side. Press when the ball
comes to one. An early press sends the ball high, and a late one low, or over
to the other flipper.

For blind players the ball ticks from light to light, high when it is high up.
Two low beeps mean: press left now. One high beep means: press right now. Thin
and quiet beeps are nudge points, where the button pushes the ball back or
away from the exit lane.

Three presses of one button in a second are a tilt. It costs the ball and its
bonus.

A lane brings 1 and lights the bumper below it for the whole game. Bumpers
bring 1, or 3 when lit. The three knock-out targets and the kicker target
bring 5 each. The kicker then saves balls from the exit lane. Behind the top
arch gate the ball goes back to the lanes, and behind the free ball gate you
shoot it again.

The cave brings 1, or 10 when it is lit. The hole brings 1 for each second.
After a ball you get 15 for three lit bumpers, 20 for all four targets, and 40
for the lit cave.

Before a shot, 1, 2 and 3 choose the speed.

| Key | What it does |
|---|---|
| Left Arrow, A or Z | Left flippers, or a nudge |
| Right Arrow, D or Slash | Right flippers, or a nudge |
| Space, Enter or Down Arrow | The shooter: hold it and let go |
| F | Stop the ball and hear the table, and go on |
| S | Score |
| T | What is lit |
| W | Where the ball is |
| 1, 2 or 3 | The speed, before a shot |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Players:** 1; 2; 3; 4. At first 1. In the original: one to four, who take
  turns.
- **Speed of the ball:** 1; 2; 3. At first 2. In the original: 1, 2 or 3. The
  keys 1, 2 and 3 change it before a shot.
- **Shooter:** hold the key; press twice. At first hold the key. Hold the key
  and let go, as on the handheld, or press it twice.

### The extended games

- **Comet:** a new table with three bumpers, four stars and three lanes
- **Harbor:** a new table with a lighthouse, two buoys and four ships
- **Crystal:** a new table with crystals, rocks, a cavern and two tunnels
- **Two minutes:** on the Comet table, with as many balls as you need

Options:

- **Ball speed:** slow; regular; fast. At first regular. On the new tables.
- **Walls:** soft; regular; lively. At first regular. On the new tables: how
  much the ball bounces. Only regular walls and three balls count for the high
  scores.
- **Flippers:** one tap; up while held. At first one tap. On the new tables:
  one tap, or up as long as you hold the key.
- **Balls in a game:** 3; 5. At first 3. On the new tables.
- **Shooter:** hold the key; press twice. At first hold the key. Hold the key
  and let go, as on the handheld, or press it twice.
- **Practice:** Flipper practice.

## How to play the extended games

On these tables the ball rolls and bounces. Hold Space and let go to shoot:
four rising tones tell the power. You have three balls, or five.

Left and Right Arrow are the flippers. Two low beeps mean that the ball can be
hit with the left one, and one high beep means the right one. An early press
sends the ball up on the same side, and a late one across the table.

The ball ticks all the time. The ticks are high when it is high up, and come
faster when it is near the flippers. You also hear from which side they come.

Bumpers throw the ball away. Targets go dark when they are hit, and all of
them together bring a bonus and light up again. Lanes bring points when the
ball rolls through.

Comet has three bumpers, four stars at the sides and three lanes. Harbor has a
big lighthouse, two buoys and four ships at the top. Crystal has three
crystals, three rocks, a cavern and two tunnels.

In the time game you have two minutes and as many balls as you need. In the
practice slow balls fall on the flippers, and you hear if you pressed early or
late.

F, for freeze, stops the ball at any time and tells the table. F again counts
you in and goes on.

| Key | What it does |
|---|---|
| Left Arrow, A or Z | Left flippers, or a nudge |
| Right Arrow, D or Slash | Right flippers, or a nudge |
| Space, Enter or Down Arrow | The shooter: hold it and let go |
| F | Stop the ball and hear the table, and go on |
| S | Score |
| T | What is lit |
| W | Where the ball is |

## Why there is no game with two balls

Two balls at once cannot be followed fairly by ear. So there is only one ball
on all tables.

## Practice

Practice is in Options, when Game type is extended.

- **Flipper practice:** ten slow balls that fall on the flippers

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left | Left flippers, or a nudge. |
| Directional pad or left stick, right | Right flippers, or a nudge. |
| Directional pad or left stick, down | The shooter: hold it and let go. |
| A | The shooter: hold it and let go. |
| B | Score. |
| X | Stop the ball and hear the table, and go on. |
| Y | Where the ball is. |
| Left bumper or Left trigger | Left flippers, or a nudge. |
| Right bumper or Right trigger | Right flippers, or a nudge. |
| Right stick, left and right | Choose a character. Press the stick to type it. The speed, before a shot. |
| Right stick, up and down | Choose one of these, and press the stick to do it: What is lit. |

### The new tables

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left | Left flippers, or a nudge. |
| Directional pad or left stick, right | Right flippers, or a nudge. |
| Directional pad or left stick, down | The shooter: hold it and let go. |
| A | The shooter: hold it and let go. |
| B | Score. |
| X | Stop the ball and hear the table, and go on. |
| Y | Where the ball is. |
| Left bumper or Left trigger | Left flippers, or a nudge. |
| Right bumper or Right trigger | Right flippers, or a nudge. |
| Right stick, up and down | Choose one of these, and press the stick to do it: What is lit. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Pinball`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game, and three
ticks count you in when you go on.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDPinballSetup-<version>.exe` with Inno Setup 6. If Inno Setup is
not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `classic.py`: the original table: its lights, ways and points
- `game.py`: the rolling ball and the three new tables
- `handheld.py`: keys, words and sounds of the original
- `tables.py`: keys, words and sounds of the new tables
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Pinball is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Parker Brothers or Hasbro,
and contains no part of its programs, manuals, recordings or artwork.
