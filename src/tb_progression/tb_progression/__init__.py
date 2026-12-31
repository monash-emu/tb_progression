"""Progression from infection to active TB, estimated from contact cohorts (the progression stage).

Takes the landscape of active disease as given, from the cohort stage: the ``tb_acf`` package, installed from a tag of
https://github.com/monash-emu/tb_acf (``pixi.toml``). Method: ``docs/progression-stage.md``; structure:
``docs/progression-from-infection-structure.md``.

- ``model``: the progression cohort model (infection states, the active landscape, detection
  specific to contact cohorts) and its cumulative-diagnosis curve.
- ``latency_data``, ``likelihood``, ``fit``: the contact cohorts, their likelihood, and the fit.
- ``natural_history``: the untreated course of a newly infected person, from infection to outcome.
"""

import tb_acf  # noqa: F401  first, before JAX starts: it switches off a JAX pass that gives wrong results (tb_acf/__init__.py)

__version__ = "0.1.0"
