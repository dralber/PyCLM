# Using PyCLM with Claude Code

PyCLM comes with a plugin for [Claude Code](https://claude.com/claude-code),
a coding agent that runs in a terminal on the microscope PC. With the
plugin, Claude can set PyCLM up on a microscope, write and check an
experiment, run it, follow it and export the data. It runs the `pyclm`
commands described elsewhere in this documentation. Light goes on cells
only after you approve a design, and decisions about the science stay
with you.

## Getting started

On the microscope PC:

1. **Install Claude Code.** The plugin runs in the command-line version
   of Claude Code (the CLI), which you start by typing `claude` in a
   terminal (PowerShell on Windows). Follow the
   [install instructions](https://code.claude.com/docs/en/setup), then run
   `claude` once and sign in with your Claude account.
2. **Install the PyCLM plugin** from its marketplace, in the same terminal:

   ```bash
   claude plugin marketplace add toettchlab/PyCLM
   claude plugin install pyclm@pyclm-plugins
   ```

3. **Ask.** Start `claude` in the folder where you keep your experiments
   and say what you want, for example:

   > Set up PyCLM on this microscope and run an experiment today.

Claude takes it from there: it installs PyCLM and anything else it needs,
and asks you for what it cannot find or do itself. To update the plugin
later: `claude plugin marketplace update pyclm-plugins`, then
`claude plugin update pyclm@pyclm-plugins`.

## What to have on hand

Claude can find most of this itself, but it goes faster if you know where
it is:

- **Micro-Manager**, with a hardware configuration (`.cfg`) that loads your
  camera, stage, light sources and DMD, if you already have one. If not,
  Claude can likely help install and configure it.
- **Vendor software for the DMD and camera:** drivers and SDK files some
  Micro-Manager adapters need (the Mightex Polygon, for example, needs its
  SDK folder).
- **The names of your hardware:** camera, DMD, stage, focus lock, light
  sources, and the objectives you use.
- **Administrator rights** on the PC, if your lab needs them to install
  software.
- **A fluorescent slide** for DMD calibration and first light.
- **Your sample and plate**, and which wells you want to use.

(first-day)=
## The first day

What Claude will try to get working on the first day, in this order. It
checks each item before the next and tells you where it needs you.

- [ ] **Lab context**: your lab's approval rules, roles and data folders
  (`lab.md`), and a note for this microscope. Every later session reads
  them. *Say "Set up PyCLM for our lab" to start here.*
- [ ] **PyCLM installed**, in its own environment, with the Micro-Manager
  driver library matched to your DMD's device adapter.
- [ ] **Micro-Manager configuration** read by PyCLM: channels as presets,
  the right pixel size for each objective.
- [ ] **DMD calibration**: where the DMD's pixels land in the camera image,
  measured on the fluorescent slide. *You put the slide on and focus.*
- [ ] **Camera-to-stage orientation**, so scouts of a well stitch correctly.
- [ ] **First light**: a whole-field pattern lit edge to edge, then a bar
  moving the right way. *You look at the result, or at the eyepiece if the
  camera cannot see the stimulation light.*
- [ ] **Focus**: the stage and focus lock reach each position and hold
  focus; a timed visit to each position.
- [ ] **A rehearsal** of your experiment on the virtual microscope.
- [ ] **A real run** on your sample, after you approve the positions and
  the design ([What you approve](agent_approvals.md)).
- [ ] **A session record**: what was run, what you decided, and notes for
  the next session.

[First-time setup](first_time_setup.md) is the same work done by hand.

## Launching

On a PC that one person uses, start `claude` in a project folder. On a
microscope PC that several people share, the lab context's
`launcher\Start-PyCLM.bat` (a desktop shortcut) asks who you are, which
project, and which session, then starts Claude Code there:

```{figure} imgs/plugin/hierarchy.svg
:alt: Person, project and session

Each **person** has a profile with their own Claude sign-in, settings,
history and plugin. A **project** is a folder shared by everyone on the PC.
A **session** is one conversation, new or continued.
```

The start file also shows when a PyCLM run holds the microscope, offers to
update the plugin, and can offer a guest profile that is deleted on exit.
`launcher\Start-MicroManager.bat` opens Micro-Manager with that microscope's
start-up steps and refuses while a run holds the microscope. Settings for one
PC go in `launcher\local.json` (copy `local.example.json`).

## Next

- [A run, step by step](agent_run.md): the six steps and where you come in,
  with a real example.
- [What you approve](agent_approvals.md): the decisions that stay with
  you and what Claude does on its own.
- [Following a run from elsewhere](agent_remote.md): Remote Control and
  phone notifications.

## Without the plugin

Three of the skills (`pyclm-microscope-bringup`, `pyclm-design-experiment`,
`pyclm-write-pattern-method`) are also in
[`.claude/skills/`](https://github.com/toettchlab/PyCLM/tree/main/.claude/skills).
Start Claude Code in a clone of PyCLM to use them, or copy them into another
folder's `.claude/skills/`. Everything Claude does is a `pyclm` command you
can run yourself ([the `pyclm` command](command_line.md)).
