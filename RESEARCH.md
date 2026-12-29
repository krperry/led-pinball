# Research

The original is Wildfire by Parker Brothers of 1979. Its manual gives all
rules and points with a picture of the table. Its patent explains the lights,
the flippers, the nudges and the tilt. Notes by the MAME project give the
exact place of each light.

## Sources

Read in December 2026:

- **Manual:** the rules of [Parker Brothers'
  Wildfire](https://archive.org/details/manuals-handheld-games-ParkerBros-Wildfire)
  at the Internet Archive
- **Patent:** [US 4,334,679, Pinball simulator
  game](https://patents.google.com/patent/US4334679A/en). It prints the
  program too, which was not used.
- **Places of the lights:** the [layout in
  MAME](https://github.com/mamedev/mame/blob/master/src/mame/layout/wildfire.lay),
  in the public domain. No program code was used.

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Lights | 48 small ones for the ball, and long ones for flippers, gates, the kicker and tilt | patent, MAME |
| Numbers | three red digits, which show thousands | manual, MAME |
| Buttons | a left and a right flipper button and the shooter | manual |
| Players and balls | one to four, with five balls each | manual |
| Speeds | 1, 2 and 3, and it starts with 2 | manual |
| Points | as in the help of this game | manual |
| Flipper | early sends the ball high, late low, on three to five ways | patent |
| Nudges | six points | manual, patent |
| Tilt | more than two presses in a second | manual |
| Hole | holds the ball for a time by chance | patent |

## Guesses and choices

- The ways between the features. The patent has a picture of them, but these
  are new ones. So the ball feels alike, but does not go the same ways.
- How often each way is taken, how long one step takes, and how long a flipper
  can be pressed.
- The kicker stays on until the ball is lost.
- The exact sounds.

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- Ticks for the place of the ball, and the signals for the flippers and nudges
- P, which stops the ball and tells the table
- The shooter with two presses
- Words for the end of each ball

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
