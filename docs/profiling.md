# How we profiled and debugged black mage

The tools, the experiments and the dead ends behind 9.0.2, in enough detail to write about or to do again. The lessons are in `lessons.md`. Everything ran on the phone itself.

## The difficulty

A widget has no profiler. The launcher says one thing, once: "drawing takes 4.2 ms per frame; animating at half rate". No frame rate, no flame chart, no line number, and no way to ask again. The only other instrument was a pair of eyes on the screen.

So we built six, each to answer a question the last one raised.

## The tools (`profiler/`)

| Question | Tool | How it answers |
|---|---|---|
| What is drawn, and by which line? | `Prof.java` | Loads the real widget into the real language engine (`owl.jar`), copies the launcher's drawing rules, and counts calls per source line |
| How long does a frame take, and how even is it? | `Bench.java` | The same over the real Compose runtime, with the launcher's own moving average worked out from it |
| What does each frame look like? | `series.py` | Every frame's time and calls, to a CSV for a chart |
| Did the optimization change the picture? | `Same.java` | Compares every drawing command of two versions, over 194 to 210 scenes and 160 moments each |
| Are the baked images the old art? | `p70_heroes.py`, `Pals.java` | Puts the layers together and compares with the sprites pixel for pixel, with palettes taken from the game's engine |
| What does the player get? | The fps counter in the game | Checked by `Fps.java`, which runs it at known rates |

And `look.py`, which draws old and new side by side on the phone with the clock stopped.

**The key idea: the language engine is a plain Java library.** We couldn't profile inside the launcher, but could take the engine out and run the real game in a harness of our own.

### Running them

```sh
cd profiler && bash setup.sh                      # libraries and compiling, once
CP=.:$(cat cp.txt)
java -Dtop=15 -cp $CP Prof ../versions/w903.owl scenes/knight-walk.json              # calls by line
java -Dwarm=1500 -Dmeas=480 -cp $CP Bench ../versions/w903.owl scenes/p-walk.json    # time; -Dlines=true -Dnl=20 by line,
                                                                     # -Dlets=true by value, -Dreads=true by global
java -cp $CP Same ../old.owl ../new.owl scenes/x-*.json                     # same drawing? a few minutes
java -cp $CP Fps ../work/9.0.2/w902.owl   # is the counter right? 9.0.2 is the only version with one; build it first
python3 series.py scenes/archer-walk.json out.csv 9.0.1=../versions/w901.owl 9.0.3=../versions/w903.owl
python3 look.py ../versions/w901.owl ../versions/w903.owl knight kn-gold default walk out.png
```

A scene is a JSON file with the game's state (class, outfit, where he is), so a run can be repeated exactly. `p-*` and `<class>-*` are for measuring, `x-*` for comparing.

### What their output looks like

`Prof`, pointing at the line to fix (the Knight, before he was an image):
```
knight-walk.json: 586 calls drawn a frame
   423.8  x0.4   line 9831: sprite(hdArt, kLean - 2 * q_mpx, ...
    34.5  x0.2   line 9834: if kSh > 0 && !kBack && !kUpW { sprite(...
     4.0  x4.0   line 9942: circle(tx, q_topW - 6, ...
```
One line was 72% of the frame. No guessing needed after that.

`Bench`, showing what an average hides (with the cache the average frame is 6-22% cheaper, but the worst ten-frame stretch is about a third dearer; seven runs each):
```
with the cache   median 0.415, p90 1.605    <- usually faster, in bursts
without          median 0.995, p90 1.039    <- every frame the same
```

## The experiments, in order

| | Tried | Result |
|---|---|---|
| 1 | Read the clock where it's drawn, so the launcher can reuse drawings | Calls at home 1,645 → 504; walking hardly changed |
| 2 | Work out poses outside the drawing | Walking 1,611 → 806, home got *worse* |
| 3 | Groups the launcher sees as moving | 363 / 640. **On the phone: still flagged** |
| 4 | Put an fps counter in the game | 30 standing, 15 moving: the first real number |
| 5 | The Archer as images (one outfit, a prototype) | Home 15 → 30 |
| 6 | Dungeon floors and walls as images; globals copied to locals | Walking 238 → 162 calls; locals take roughly 10–20% off drawing time |
| 7 | Move every local to the top of its block | Nothing. Dropped |
| 8 | A separate layer for the status bar | Not allowed past 500 nodes. Dropped |
| 9 | Skip what's off screen; the menu in the background | 162 → 74 |
| 10 | Ask for 60 fps when moving, so half is 30 | Dungeons 30, boss 30 to 60 |
| 11 | Every class and outfit as images | Knight 586 → 134 |
| 12 | Take the cache out again | More calls (134 → 197), but even frames |
| | **On the phone: 30 fps, battery saver on or off** | The floor was reached, 60 wasn't |

Experiments 3 and 12 are the heart of the article: a clever fix that looked right on paper, and was undone once the real cost was gone.

## Debugging stories worth telling

- **The frozen counter.** It "froze" at 15, then 30. Bug, or real? Rather than argue, we ran the game's own counter at known rates (5 to 60): exact, and off by 2 on deliberately uneven frames. It was real, and the launcher's log agreed.
- **The head that was slightly off.** Images land on whole dp, sprites on real pixels. Found by reading both branches of the launcher's drawing code.
- **The benchmark that got slower the longer it ran.** It leaked an observer every frame. *Profile the profiler.*
- **The benchmark that tested nothing.** Its scenes wore the wrong outfit, so the new images were never drawn. *Check that the code you're measuring runs.*
- **The compression surprise.** A nicer edge made images 60% bigger, because it broke the pixel grid.

## How to trust a number from a phone

- **Its speed changes by the minute.** The same file measured 0.21 and 0.99 ms a frame within a few hours. Run the versions in turn, several times, and compare shapes (median against p90), not single numbers.
- **Counts beat times.** Calls per frame come out nearly the same every run.
- **The counts aren't the goal, and the launcher's "4.x ms" isn't a measurement.** It's written when the average crosses 4, climbing from 0: a game needing 5 ms a frame reports 4.1, and so does one needing 12.
- **The benchmark isn't the launcher.** It leaves out real drawing and Android's slower runtime: it says 1 ms or less where the launcher says 4. Good for comparing versions, not for predicting the phone.
- **The player's eyes decide.** Several times the model said fixed and the counter on the phone said no.

## Questions still open

- **The control we never ran:** 9.0.1 with only the `fps:` line changed to 60. It might get 30 too, so we can't say yet which part made the difference on the phone.
- What makes up the launcher's 4 ms? Probably working out expressions, and a CPU that clocks down. A trace from the launcher itself (Simon could take one) would tell.
- Would renewing the cache's marks give 60? Only Simon can try.
- How does it run on a slow phone?

## After 9.0.2

Simon Schubert released 9.0.3 right after merging it: 10 fps in battery saver, 20 standing at home, still 60 on adventures and walking, and no counter on the screen.
