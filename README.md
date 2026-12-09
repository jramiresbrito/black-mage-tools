# Black Mage tools

The code behind my work on [Black Mage](https://github.com/SimonSchubert/omarchy-widgets/tree/main/widgets/madhermit/black-mage), madhermit's pixel-art game for the Omalauncher home screen: what draws its HD art, builds its versions, measures it and tests it. All of it was written and run on a phone.

| Folder | What it does | Start with |
|---|---|---|
| `art/` | Draws sprites from lit capsules. No pixel is placed by hand | `knightart.py`: the renderer, class `K` |
| `patches/` | Each change to the game as a script that edits the last version | `p70_heroes.py`, `p74_v904.py` |
| `profiler/` | Counts and times what the game draws, outside the launcher; compares two versions | `Prof.java`, `Same.java`, `Scenes.java`, `Motion.java`; `frames.py` renders moments in the launcher |
| `balance/` | Plays thousands of simulated trips, to tune a class | `table.py`; `druid.csv` is its result |
| `playtests/` | Checks the game's rules while it runs on the phone | `rules.py`, `last.py` |
| `showcase/` | Records scenes as GIFs, videos and store pictures | `cap.py`, `artgif.py` |
| `versions/` | The versions of the game the patches start from | |
| `docs/` | [What we learned](docs/lessons.md), and [how the game was profiled](docs/profiling.md) | |

## Running it

```sh
cd art && mkdir -p shots && python3 knightart.py       # draws the Knight into knight.json and shots/. Needs Pillow
./build.sh 9.0.5                                       # rebuilds a version in work/ and checks it: 9.0, 9.0.2, 9.0.4 or 9.0.5
python3 balance/table.py > druid.csv                   # two minutes on a phone

# the profiler: Java 17, and a clone of SimonSchubert/omarchy-widgets beside this one
profiler/setup.sh && cd profiler && CP=.:$(cat cp.txt)
java -Dtop=10 -cp $CP Prof ../versions/w901.owl scenes/knight-home.json       # calls a frame, by line
java -cp $CP Same ../versions/w903.owl ../work/9.0.4/w904.owl scenes/x-mage*   # is the drawing the same? 9.0.4 changes the walks and the timing of scenes
java -cp $CP Scenes ../versions/w903.owl                                      # does each scene play once?
```

**Careful with `playtests/` and `showcase/`.** They put a test widget on the phone and some edit its home layout. They were written for the versions of their day (7.0 to 9.0) and are kept to learn from: read one before running it, and expect to adapt it. Never publish a picture of the bottom of the game's tile, as it shows the phone's calendar.

The sprites saved in `art/*.json` are the ones released. Running the scripts again changes a few pixels of some: they used to settle ties at random, and now always settle them the same way.

## Whose work this is

The game is madhermit's, under [the MIT license of its store](versions/LICENSE), and so are the copies in `versions/` and the pieces of it inside the patches. Omalauncher, its widget language and `owl.jar` are Simon Schubert's. The tools were written with Claude Code.

The tools are under the [MIT license](LICENSE): use and change them freely, and keep the copyright notice as credit.
