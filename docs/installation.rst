
.. _installation:


Installation
============

PyDCOP requires Python 3.13 or later.
Install `uv <https://docs.astral.sh/uv/getting-started/installation/>`_ if it
is not already available. On Linux, use the standalone installer::

  curl -LsSf https://astral.sh/uv/install.sh | sh

On macOS, you can install uv with Homebrew::

  brew install uv

Clone the repository and install the project dependencies with uv::

  git clone https://github.com/khoihd/DCOPs.git
  cd DCOPs
  uv sync --no-dev

When developing on pyDCOP, sync the default development dependencies, including
pytest and Ruff::

  uv sync

To build the documentation, sync the docs dependency group and build the HTML::

  uv sync --group docs
  uv run --group docs make html

For computation distribution, pyDCOP uses the
`glpk <https://www.gnu.org/software/glpk/>`_ linear program solver, which must
be installed separately from the Python dependencies. On Ubuntu or Debian::

  sudo apt-get install glpk-utils

On macOS, install it with Homebrew::

  brew install glpk

For exact centralized solves with ``pydcop solve -a pulp``, HiGHS is the default
PuLP backend and requires the ``highs`` executable to be installed and available
on ``PATH``. On macOS with Homebrew::

  brew install highs

CBC can also be used with ``-p solver:cbc``. pyDCOP prefers a ``cbc``
executable found on ``PATH`` before falling back to PuLP's bundled CBC solver.



.. note::  When installing pyDCOP over many machines (or virtual machines),
  for a really distributed system, we recommend automating the process.
  We provide ansible playbook that can help you with this task.
  See the guide :ref:`usage_provisioning`.
