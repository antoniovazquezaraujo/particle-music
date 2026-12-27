# What does it mean to be far from a tritone?

[Theory notebook in Spanish](orientacion.md) ·
[Tables by degree](orientation.md) · [Data](orientation.json)

## Question and method

Does the distance to WHITE's only diminished triad tell us how many notes
we can stack before completing a tritone? What survives with two tritones?

Use the five seven-note families of Particle Music with D as the center. Transposition preserves
intervals. Start on each degree and take every other degree upwards. Stepping
by two modulo seven visits all seven degrees once before returning. Read the
first two intervals in semitones as the triad shape. Stop the free prefix
immediately before both members of any tritone would be present.

For WHITE also walk the same cycle of triad roots in **either** direction.
Count the fewest steps to B–D–F. Each positive distance has one major and
one minor triad. At distance three, C–E–G and A–C–E have free prefixes of
five and six notes respectively. D–F–A is just one step away but also
allows six notes. The two measures rank roots differently.

## Bound and limits

Every pitch class has a unique opposite in the twelve-note cycle. The T
opposite pairs in a set of N pitches are disjoint. Removing one member of
each pair is necessary and sufficient to eliminate all tritones. Thus N − T
is the largest unrestricted tritone-free subset size. In these five families
at least one ascending stack attains the bound. RED contains two tritones
in shapes 24 and 42 and has no 33. All four alternatives to WHITE have a 44.

## Open questions

Does a listener track a pair of pitches, a triad shape or the direction of
a phrase? Can repetition change an expectation of departure into a sense
of rest? These counts describe the maps. They give no probabilities for
a musician's next choice and measure no listener responses.

## Reproduce from the repository root with Node 22

The generator lists all five scales explicitly. It uses only Node's built-in
modules. Run the tests, regenerate the tables, then compare the files with
the committed versions.

```sh
node scripts/research-orientation.test.cjs
node scripts/research-orientation.cjs
git diff --exit-code -- research/particle-orientation/orientation.md research/particle-orientation/orientation.json
```
