# Particle Music - Project Guide

## 🎯 Overview
**"Música de Partículas"** - Un nuevo marco para la comprensión de la armonía musical  
**Author:** Antonio Vázquez Araújo  
**Status:** Work in progress (PDF available in GitHub releases)

## 📁 Key Files

| File | Purpose |
|------|---------|
| `latex/particle-music.tex` | Main LaTeX manuscript (~4,150 lines) |
| `latex/translated-particle-music.tex` | English translation (synced with the Spanish manuscript) |
| `latex/build/particle-music.pdf` | Compiled PDF (generated, not versioned) |
| `README.md` | Brief project description |
| `AGENTS.md` | This file - project instructions |

## 🔧 Compilation

```bash
# Recommended: build via script (latexmk + lualatex, output in latex/build/)
bash scripts/build.sh

# Or directly with LuaLaTeX (pgf graphdrawing needs LuaTeX)
lualatex latex/particle-music.tex

# Clean build artifacts
bash scripts/clean.sh
```

⚠️ **Do NOT use pdflatex** - will fail on TikZ graphdrawing library

## 📚 Core Theory Summary

### Seven Base Scales
- **WHITE** - Diatonic (7 notes, 1 tritone, centered on RE)
- **BLUE** - Melodic minor (7 notes, 2 tritones)
- **RED** - Double harmonic major (7 notes, 2 tritones)
- **GREEN** - Harmonic minor (7 notes, 2 tritones)
- **PINK** - Harmonic major (7 notes, 2 tritones)
- **TONES** - Whole tone (6 notes, 3 tritones)
- **BLACK** - Diminished (8 notes, 4 tritones, space-centred)

WHITE, BLUE, RED and BLACK use two-letter views (U = up, D = down): `<PARENT> <UU|DD|DU|UD>`. They vary in cardinality, semitones and surviving tritones: WHITE/BLUE give 5-note views (some keep one or two tritones), RED gives 3/4-note views with no tritones, BLACK gives 4-note views with two tritones, TONES is the identity. No view has more tritones than its parent.

GREEN and PINK use one letter per semitone because the two semitones of the same tritone are not equivalent: three letters, eight views (`DDD`, `DDU`, `DUD`, `DUU`, `UDD`, `UDU`, `UUD`, `UUU`), in order from degree 1. The two-letter views are the subset where the two semitones of the same tritone move together. `GREEN UDD` and `PINK UUD` keep both tritones and produce the same tetrachord, D-F-Ab-B.

GREEN and PINK have two tritones separated by three semitones between the lower notes and three between the upper notes. RED and BLUE alternate distances of four and two semitones. Phrygian dominant is the fifth mode of GREEN, not a base scale.

Tritones are **oriented by their first appearance in the scale**: `F-B` and `B-F` are different. Modulation by tritone count preserves orientation; `INVERT` (`KEY + 6`) is a separate operation.

### Notation System
- Scales shown as 3×5 grids with central note/space at center
- Modes numbered **-3 to +3** (not Greek names)
- **Particle notation**: Stacks of alternating degrees (0=empty, 1=small, 2=big, 3=black)
- Notes: A-G with lowercase for flats (a = A#/Bb)

### Key Concepts
- **Central orientation** - Scales centered on their tonal centre, NOT the tonic
- **Tritone distance** - Determines stability/tension of scale degrees
- **Triads as geometry** - Major/minor as small/large stacking relationships

## 📋 Current Priorities

### High
1. ~~Add compact views section~~ (done: 4 variants for WHITE/BLUE/RED/BLACK, 8 for GREEN/PINK)
2. Blue note integration analysis
3. Quartal harmony structures

### Medium
4. Write full introduction chapter (qué es, quién soy, por qué lo hago)
5. Add musical examples to each theory section
6. Comparison tables: Traditional vs Particle notation

### Low
7. Optimize TikZ code for faster compilation
8. Create concept map/visual outline
9. Add exercises/practice section

## 🛠️ Common Tasks

### Edit main document
```bash
# Read current state
read latex/particle-music.tex

# After changes: compile
lualatex latex/particle-music.tex
```

### Check recent changes
```bash
git log --oneline -10
git status
```

## Twelve-cell ASCII frames

WHITE DU removes F and B. The last two frames show the same view with note names and occupied cells.

```text
WHITE     WHITE DU  WHITE DU
|G|.|A|   |G|.|A|   |x|.|x|
|.| |.|   |.| |.|   |.| |.|
|F| |B|   |.| |.|   |.| |.|
|E| |C|   |E| |C|   |x| |x|
|.|D|.|   |.|D|.|   |.|x|.|
```

Start at the bottom middle and move clockwise to the left, one semitone per cell.
A dot marks an empty cell. The three interior spaces lie outside the cycle.
Use letters for notes (lowercase for flats), numbers for degrees or `x` for geometry.

Use ASCII for comparisons and short examples. Keep the book's TikZ frames for the first appearance of each scale,
for major figures and whenever red lines connect tritone pairs.

## 🎨 TikZ Conventions

- All scale diagrams: 3-column × 5-row grid (positions 11-35)
- Styles: `st` (gray), `st=white` (white)
- Particles: `\iparticle{1,2,3,0,1}` (inline) or `\particle{args}{caption}{label}`
- All figures: `baseline=(current bounding box.center)`

## ℹ️ When Starting New Session

1. Read this file (AGENTS.md)
2. Read `latex/particle-music.tex` to see current state
3. Ask user which priority to tackle

## 📝 Writing Guidelines

- **Tone:** Academic but accessible, Spanish
- **Voice:** Direct, uses analogies and real-world examples
- **Structure:** Examples before abstraction
- **Terminology:** Consistent - avoid switching between "grado"/"nota"

## ⚠️ Common Issues

- Overfull hbox in figures with subcaptions → adjust widths
- Missing `\phantomsection` breaks TOC anchors
- Table width exceeds textwidth → use `\resizebox`
- TikZ baseline misalignment → check `baseline=` option

## 🌿 Git Workflow

- **Never commit directly to `main` or `develop`**: every change goes on a branch (`feat/`, `fix/`, `docs/`, `chore/`).
- Open a Pull Request for every change, even small ones: `gh pr create --base develop`.
- **Only the author merges.** Agents must never merge their own PRs: leave them open for review and wait for explicit approval before merging.
- After the PR is merged (by the author), delete the branch (local and remote).
- Releases: bump `\docversion`, fast-forward `main`, tag, and publish with `gh release create` — only with explicit author approval at each step.

## 🤖 Agents

Agents are specialized configurations for different types of work. Located in `.opencode/agents/`:

| Agent | File | Purpose |
|-------|------|---------|
| LaTeX Editor | `latex-editor.md` | Edits and maintains the main document |
| TikZ Artist | `tikz-artist.md` | Creates scale diagrams and particle visualizations |
| Content Integrator | `content-integrator.md` | Integrates pending ideas into the manuscript |
| Theory Reviewer | `theory-reviewer.md` | Reviews theoretical coherence and terminology |
| Miles (Jazz Harmony Expert) | `miles.md` | Provides and verifies jazz practice (repertoire, substitutions, modal interchange) without inventing framework theory |

## 🛠️ Skills

Skills are reusable workflows for common tasks. Located in `.opencode/skills/`:

| Skill | File | Purpose |
|-------|------|---------|
| Compile LaTeX | `.opencode/skills/compile-latex/SKILL.md` | Compile with lualatex and diagnose errors |
| TikZ Scale Diagram | `.opencode/skills/tikz-scale-diagram/SKILL.md` | Generate 3×5 grid scale diagrams |
| Music Particle | `.opencode/skills/music-particle/SKILL.md` | Create particle visualizations (0/1/2/3 stacks) |
| Integrate Idea | `.opencode/skills/integrate-idea/SKILL.md` | Process for integrating pending ideas into the manuscript |

## 🎯 Project Goals

1. Provide clearer explanations than traditional theory
2. Replace arbitrary rules with physical/mathematical reasoning
3. Create notation that reveals the tritone structure
4. Make harmony accessible without losing precision