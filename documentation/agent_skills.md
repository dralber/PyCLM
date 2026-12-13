# Using PyCLM with Claude Code

PyCLM comes with a plugin for [Claude Code](https://claude.com/claude-code),
a coding agent that runs in a terminal on the microscope PC. Claude sets
PyCLM up, writes and checks experiments, runs and follows them, and exports
the data, using the same `pyclm` commands described in this documentation.

## Install

Follow [Setting up a new microscope with PyCLM + Claude](agent_install.md):
three steps to install, what to have on hand, and what Claude will try to
get working on the first day.

## A run in six steps

```{figure} imgs/plugin/six_steps.svg
:alt: The six steps of a run

Describe, position, review, run, follow, export. You answer questions,
approve fields and the design, and take the data.
```

[A run, step by step](agent_run.md) walks through each step with a real
example.

## What stays with you

```{figure} imgs/plugin/page_design.jpg
:alt: The Design page
:width: 70%

Light goes on cells only after you approve a design like this one.
```

Conditions, controls, positions and stopping a run are your decisions.
[What you approve](agent_approvals.md) lists them, and what Claude does on
its own.

## Starting Claude

### On your own PC

Open a terminal in a project folder and type `claude`.

### On a shared microscope PC

Double-click the `Start-PyCLM.bat` shortcut from the lab context's
`launcher` folder. It asks who you are, which project, and which session:

```{figure} imgs/plugin/hierarchy.svg
:alt: Person, project and session

Each **person** has their own Claude sign-in and settings. A **project** is
a folder shared by everyone. A **session** is one conversation.
```

The launcher also:

- shows when a PyCLM run holds the microscope;
- offers to update the plugin;
- can open a guest profile that is deleted on exit.

`Start-MicroManager.bat` opens Micro-Manager with that microscope's start-up
steps, and refuses while a run holds the microscope. Settings for one PC go
in `launcher\local.json` (copy `local.example.json`).

## Following a run from elsewhere

[Following a run from elsewhere](agent_remote.md) covers Remote Control and
phone notifications.

## Without the plugin

Three of the skills (`pyclm-microscope-bringup`, `pyclm-design-experiment`,
`pyclm-write-pattern-method`) are also in
[`.claude/skills/`](https://github.com/toettchlab/PyCLM/tree/main/.claude/skills).
Start Claude Code in a clone of PyCLM to use them, or copy them into another
folder's `.claude/skills/`. Everything Claude does is a `pyclm` command you
can run yourself ([the `pyclm` command](command_line.md)).
