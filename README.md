<p align="center">
  <a href="https://abohasanmater97-netizen.github.io/space-game/"><img src="docs/cover.jpg" width="100%" alt="Vanguard leads a squadron over an ice planet"></a>
</p>

<h1 align="center">Space Game · Ultimate Edition</h1>

<p align="center">
  <strong>A local co-op arcade shooter for one to four pilots.</strong><br>
  Fly 12 missions, fight three bosses and share one team beam.
</p>

<p align="center">
  <a href="https://github.com/abohasanmater97-netizen/space-game/raw/refs/heads/main/SpaceGame.exe"><strong>Download SpaceGame.exe for Windows</strong></a>
  &nbsp; · &nbsp; <a href="https://abohasanmater97-netizen.github.io/space-game/">Game website</a>
  &nbsp; · &nbsp; <a href="https://github.com/abohasanmater97-netizen/space-game/releases">Release notes</a>
  &nbsp; · &nbsp; <a href="#run-from-source">Run with Python</a>
</p>

## First flight

1. Download and open [SpaceGame.exe](https://github.com/abohasanmater97-netizen/space-game/raw/refs/heads/main/SpaceGame.exe) on 64-bit Windows. It includes Python and Pygame. If you used **Code → Download ZIP**, extract the ZIP and double-click **SpaceGame.exe** next to **README.md**.
2. Use **Up / Down** to choose Campaign or Boss Rush. Use **Left / Right** or **1–4** to set the number of players.
3. Press **Enter**. Each pilot uses their movement keys to choose a ship, then presses fire to lock in. The countdown starts when everyone is ready.

Press **H** in the menu for the flight guide. All players share one screen and can mix controllers with keyboard controls.

![Four pilots fight the Hive Queen in mission ten](docs/battle.png)

## Two ways to play

| Mode | Flight plan |
| --- | --- |
| **Campaign** | Destroy enemy formations, collect supplies and survive timed waves. Visit the shop after missions 3, 6, 9 and 11. |
| **Boss Rush** | Fight the Guardian, Hive Queen and Destroyer back to back. Spend your credits between fights. |

Each boss changes tactics as its armour breaks. Shoot down homing missiles, watch the beam warnings and aim for a gap in the barrage.

## Fleet

![Ship selection showing all four classes and their stats](docs/hangar.png)

| Ship | How to fly it |
| --- | --- |
| **Vanguard** | Hold fire and track targets with a steady stream of lasers. A good first ship. |
| **Juggernaut** | Line up both heavy cannons. Extra armour buys time to dodge. |
| **Phantom** | Cut across the screen and hit several enemies with a piercing shot. |
| **Support** | Fire through allies to repair them. Every tenth kill drops a repair kit. |

## Controls

| Pilot | Move | Fire / lock in | Bomb / unlock | Team beam |
| --- | --- | --- | --- | --- |
| P1 | W A S D | Space | B | E |
| P2 | Arrow keys | Right Ctrl | Right Shift | / |
| P3 | Numpad 8 4 5 6 | Numpad 0 | Numpad . | Numpad + |
| P4 | I J K L | U | O | Y |
| PlayStation | Stick / D-pad | Cross | Circle | L1 / R1 |
| Xbox | Stick / D-pad | A | B | LB / RB |

Solo players can also use the arrow keys. Turn Num Lock on for P3. Some keyboards limit how many keys can register at once.

- **P / Esc** pauses or resumes. **Q** returns to the menu while paused.
- **M** toggles music. **V** cycles sound effects volume. **F** reduces flashes and screen shake. **F11** toggles fullscreen where supported.
- In the shop, move up or down and press fire to buy. Select **Ready** to continue. Purchases spend credits and leave your score intact.

## Scoring

Chain kills less than 2.5 seconds apart. The whole team shares the chain. Enemy points double at five kills, triple at ten and reach **4×** at fifteen. A hit that gets through your shield breaks the chain.

Pick up a teal **T** for six seconds of Time Warp. Hostile shots and enemies slow down while your controls stay at full speed. Collect crystals or deal damage to fill the team meter. At 100%, any pilot can trigger the beam.

Campaign and Boss Rush keep separate records for each player count. The Windows download saves scores and preferences in `%LOCALAPPDATA%\SpaceGameUltimate`. A source checkout uses the game folder so existing campaign records still work.

## Run from source

Tested with Python 3.13 and Pygame 2.6.1. From PowerShell on Windows, run the following commands.

```powershell
git clone https://github.com/abohasanmater97-netizen/space-game.git
Set-Location space-game
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

### Tests and Windows build

With the virtual environment activated, run the tests and build a self-contained executable.

```powershell
.\.venv\Scripts\Activate.ps1
python -m unittest -v
python -m pip install pyinstaller==6.22.3
.\build.ps1
```

The build script checks startup using SDL's dummy drivers and prints the SHA-256 hash of `dist\SpaceGame.exe`. The tests simulate input, mission completion and combat events. Physical gamepads and sound output need a separate playtest.

## Project

- [Game code](main.py) · [Local saves](storage.py) · [Tests](test_game.py) · [Website](docs/)
- [Original edition](https://github.com/abohasanmater97-netizen/space-game/tree/original) · [Report a bug or request a feature](https://github.com/abohasanmater97-netizen/space-game/issues)

Game sprites, effects and music are created in code. The cover illustration was generated with OpenAI image generation. The screenshots come from the game.
