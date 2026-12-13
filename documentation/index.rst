PyCLM
=====

PyCLM runs many optogenetic experiments at once on one microscope. Each
imaging position gets its own light pattern, projected through a DMD, that can
be fixed, change over time, follow individual cells, or respond to what the
cells are doing. Experiments are written as short TOML files, so running a new
one needs no programming; a new kind of light rule is a small Python class.

.. image:: imgs/pyclm-overview-a.png
   :alt: PyCLM overview

.. _start-here:

Start here
----------

- **With Claude Code** (recommended): install the plugin and set up your
  lab, :doc:`agent_skills`.
- **Without a microscope:**

  .. code-block:: bash

     pip install "closed-loop-microscopy[gui]"
     pyclm new demo --demo
     pyclm run demo --dry --gui

Method zoo
----------

Every built-in pattern method on a sample image; click a card for its
``[pattern]`` table (:doc:`method_zoo`).

.. include:: _zoo_index.md
   :parser: myst_parser.sphinx_

.. toctree::
   :maxdepth: 2
   :caption: With Claude Code

   agent_skills
   agent_run
   agent_approvals
   agent_microscope_setup
   agent_remote

.. toctree::
   :maxdepth: 2
   :caption: Reference

   command_line
   pyclm_config
   experiment_tomls
   viewer
   data_format
   method_zoo
   custom_pattern_methods
   tracking
   troubleshooting
   api/index

.. toctree::
   :maxdepth: 2
   :caption: Without the plugin

   installation
   first_time_setup
   usage
