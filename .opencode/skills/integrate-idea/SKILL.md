---
name: integrate-idea
description: Process for integrating pending ideas and project priorities into the main LaTeX document
---

## What I do
- Identify pending ideas from the project priorities and the user's request
- Plan where they fit in the current document structure
- Draft new content following the project's tone and style
- Compile and verify the integration

## When to use me
Use this when working on a pending idea, advancing project priorities, or planning new content integration.

## Process

### 1. Identify the idea
Clarify the idea to integrate from the user's request and the priorities in `AGENTS.md`. Identify:
- What new content is needed
- Where it fits in the current structure
- If new figures/tables are required

### 2. Locate insertion point
Read `latex/particle-music.tex` to find:
- The closest section/subsection
- The logical flow of content
- Existing cross-references

### 3. Prepare content
- Write in accessible academic Spanish
- Use analogies and examples before abstraction
- Maintain consistent terminology
- Create figures/tables if needed

### 4. Insert and compile
- Add content to `.tex`
- Compile with `lualatex`
- Verify no errors

### 5. Verify and report
- Explain in the PR what was integrated and what remains pending

## Current priorities

### High
1. Blue note analysis as symmetric additional note
2. Quartal harmony structures

### Medium
3. Full introduction (what is this, who am I, why)
4. Musical examples per section
5. Comparison tables: traditional vs particle

### Low
6. TikZ code optimization
7. Visual concept map
8. Exercises section
