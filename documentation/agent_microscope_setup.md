# Setting up a new microscope with Claude

Say *"Set up PyCLM on this microscope"* (or, to aim for a first real run
the same day, *"Set up PyCLM on this microscope and run an experiment
today"*). Claude works through the steps below in order and checks each
one before the next. [First-time setup](first_time_setup.md) is the same
work by hand.

## Before the day

These can be done the day before, and save the first hour:

- Claude Code installed and signed in on the microscope PC, the plugin
  installed, and `python` on the `PATH` ([Using PyCLM with Claude
  Code](agent_skills.md)).
- Micro-Manager opens the `.cfg` you use, with the imaging channels and
  the light path to the DMD as presets.
- The name of the DMD's Micro-Manager device adapter. It decides which
  pymmcore version PyCLM needs.
- A fluorescent slide for calibration and first light.

## What Claude does, and where you come in

1. **Inventory.** Claude lists the camera, DMD, stage, focus lock, light
   sources and objectives. *You:* answer what it cannot read from the `.cfg`.
2. **Install.** PyCLM goes into its own environment, with pymmcore matched
   to the DMD adapter's device interface. *You:* admin rights, if the lab
   needs them.
3. **Micro-Manager configuration.** `pyclm check --mm-config` checks the
   presets and pixel sizes. *You:* confirm the pixel size for each
   objective.
4. **Calibration.** The camera-to-DMD affine (with the Projector plugin, or
   a spot grid on the slide when the plugin fails) and the camera-to-stage
   orientation. *You:* put the slide on the stage and focus.
5. **First light.** A whole-field pattern lit edge to edge, then a bar
   moving the right way. *You:* look at the result, or at the eyepiece when
   the camera cannot see the light.
6. **Focus.** The position mover (`basic`, `pfs` or `pfs_keep`) and a timed
   visit to each position (`pyclm timing`).
7. **Record.** A microscope note in the lab context: the calibration, the
   checks that work on this rig, and known faults. *You:* an admin accepts
   it.

Calibration and anything else in `pyclm_config.toml` are admin decisions
in the default `lab.md`.

The microscope's file is described on [`pyclm_config.toml`](pyclm_config.md);
problems that come up during setup are on [Troubleshooting](troubleshooting.md).
