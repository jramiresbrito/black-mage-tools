# What we learned building Black Mage's tools

## Drawing (`art/`)
- Don't ask a language model for pixels. Ask for a program that makes them: it can't place 4,704 letters, but it can place 31 capsules.
- Round the light to a few shades per material. That is what makes it look drawn.
- Volume alone looks like nobody. The face is 45 flat details, placed by hand.
- Pictures can't show the direction of a movement. Every walk was a moonwalk from 9.0 to 9.0.3, and no still showed it.
- Attach things to what holds them. A bow drawn at a fixed spot floats as soon as the arm swings. Drawing the hand again, over the grip, is what makes it look held.
- Art made by code can answer questions about itself: where the hand is in each frame comes from the script that drew it.
- Look for a new pose in the old ones. A back view with raised arms is the front view's arms with the middle of the back view over it, at no cost in image bytes.
- **Make a generator deterministic before you trust it.** `max(set(x), key=x.count)` breaks a tie by hash order, which Python changes on every run, so one to four pixels of some sprites changed each time. `max(x, key=x.count)` doesn't. It only showed when this repository first compared the output with the saved sprites.

## Building (`patches/`)
- A patch that says which text it replaces and how often it expects to find it (`assert t.count(a) == n`) fails loudly when the game has changed underneath it. Most mistakes stopped there.
- Keep the hash of what a build should give. All three versions here come out byte for byte as released.
- Start from what's released, not from your last build. 9.0.4 was first built on 9.0.2, when the maintainer had already released 9.0.3 with changes of their own.

## Layout
- Ask what the screen is for. A tile two rows tall had no room for a dungeon until the calendar's window went away during a fight: nobody reads a calendar mid-fight.
- A layout that changes height in the middle of a game leaves saved positions behind. Clamp them where they're read.
- After a layout change, look at every size, not only the ones being fixed. 9.0.5's work on small tiles hid the level and XP box on mid-size ones, and the maintainer put it back in 9.0.6.

## Measuring (`profiler/`)
- If the platform has no profiler, look for its engine as a library, and run the real thing in a harness.
- Ask when a number is written. A warning logged as an average crosses 4 ms always says about 4.
- Counts beat times on a phone, whose speed changes by the minute. But the platform judges time.
- Check that what you measure runs: one benchmark's scenes wore the wrong outfit, so the new code was never drawn.
- After fixing the real cost, try removing the clever fix that came before it.
- Don't write a saved value every frame. 9.0.5 stored the pet's place on every frame, sitting still too; 9.0.6 writes it only while it moves.

## Testing (`playtests/`, `profiler/Same.java`, `profiler/Scenes.java`)
- **A test has to fail first.** Put the bug back, see the test catch it, then test the fix. `last.py` does both.
- Before comparing two versions' pictures, compare the old one with itself. That is the noise (`regress.py`).
- Ask the game for its values rather than reading them off the screen: a `probe` state whose handler writes them out as JSON (`rules.py`).
- Stop the clock, so one scene always draws the same picture.
- **A test can hurt what it tests.** Loading dozens of copies of the game on a phone short of memory is the likely reason the launcher restarted, with the terminal inside it. The test that survived loads two, waits between them, and flushes every line to disk.
- A timestamp is only good with the clock that made it. Store how long something has played rather than when it began (`p74_v904.py`).
- Work out a pose from the movement. A pet whose place and pose came from different rules slid across the room sitting down. `Motion.java` follows such things over time, which stills can't.
- Give a question one answer. Which way the hero faces was worked out in about ten places, and they disagreed in a fight.
- To film the game, load it once and move its clock (`showcase/rec905.py`), rather than load it again for every picture.
- Test in proportion: comparing 34,080 moments for a hundred-line fix cost more time than the fix.
- Look at what ships, not only at what's tested. The store's pictures are drawn by setting a save's values, and setting the XP set off the level-up effect in every one of them. No test caught it; looking at the store page did.

## Balancing (`balance/`)
- Real-world data makes a nice backdrop and a bad gate. A quest that waited for dry weather could wait for weeks, and the player couldn't do anything about it.
- A model of 50 lines is enough to compare three sets of numbers before anyone plays one.
- Simulate the choice, not only the fight. The Druid's question is whether to fight on the way to a boss or dodge, so the table has both.
- The model is hand-written from the rules, so it shows where a class is impossible or trivial, and not how it feels. That still takes playing.
