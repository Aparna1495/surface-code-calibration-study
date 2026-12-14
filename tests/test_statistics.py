
import pandas as pd
import pytest

from sc_calibration.statistics import (
    summarize_logical_errors,
    paired_failure_comparison,
    logical_error_rate,
)


def test_logical_error_rate():
    result = logical_error_rate(10, 1000)

    assert result == 0.01


def test_logical_error_rate_rejects_invalid_inputs():
    with pytest.raises(ValueError):
        logical_error_rate(10, 0)

    with pytest.raises(ValueError):
        logical_error_rate(101, 100)


def test_paired_failure_comparison():
    mask_a = [True, True, False, False]
    mask_b = [True, False, True, False]

    result = paired_failure_comparison(mask_a, mask_b)

    assert result["both_fail"] == 1
    assert result["only_a_fails"] == 1
    assert result["only_b_fails"] == 1
    assert result["both_succeed"] == 1


def test_paired_comparison_rejects_different_shapes():
    with pytest.raises(ValueError):
        paired_failure_comparison(
            [True, False],
            [True, False, True],
        )


def test_summary_combines_failures_and_shots():
    results = pd.DataFrame({
        "strategy": ["Static", "Static", "Periodic"],
        "failures": [10, 20, 5],
        "shots": [1000, 1000, 1000],
    })

    summary = summarize_logical_errors(results)

    static = summary[summary["strategy"] == "Static"].iloc[0]
    periodic = summary[summary["strategy"] == "Periodic"].iloc[0]

    assert static["total_failures"] == 30
    assert static["total_shots"] == 2000
    assert static["logical_error_rate"] == 0.015

    assert periodic["total_failures"] == 5
    assert periodic["total_shots"] == 1000
    assert periodic["logical_error_rate"] == 0.005
