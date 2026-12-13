# Using PyCLM with Claude Code

PyCLM comes with a plugin for [Claude Code](https://claude.com/claude-code),
a coding agent that runs in a terminal on the microscope PC. With the
plugin, Claude can set PyCLM up on a microscope, write and check an
experiment, run it, follow it and export the data. It runs the `pyclm`
commands described elsewhere in this documentation. Light goes on cells
only after you approve a design, and decisions about the science stay
with you.

Start with [Setting up a new microscope with PyCLM + Claude](agent_install.md):
three steps to install, what to have on hand, and what Claude will try to
get working on the first day.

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
