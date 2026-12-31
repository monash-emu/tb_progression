"""What this project takes from the cohort stage (the tb_acf package): its model and its published fit."""

import os

from tb_acf.cohort_stage.published import load_published, load_published_meta

import tb_progression  # noqa: F401


def test_published_cohort_fit_comes_with_the_package():
    idata, meta = load_published("main"), load_published_meta("main")
    assert idata["posterior"].sizes["draw"] == meta["n_draws_per_chain"]
    assert {"extent_diffusion_closed", "extent_diffusion_open", "focus_diffusion", "focus_drift"} <= set(idata["posterior"].data_vars)


def test_jax_pass_that_gives_wrong_results_is_off():
    """Set by importing tb_acf, which this package does first."""
    assert "--xla_disable_hlo_passes=fusion" in os.environ["XLA_FLAGS"]
