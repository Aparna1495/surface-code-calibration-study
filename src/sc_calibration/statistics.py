
import numpy as np
import pandas as pd


def summarize_logical_errors(results, group_by="strategy"):
    """
    Summarize logical error rates and confidence intervals
    across experimental groups.
    """

    required = {
        group_by,
        "failures",
        "shots",
    }

    missing = required.difference(results.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    summary = []

    for group, data in results.groupby(group_by):
        failures = int(data["failures"].sum())
        shots = int(data["shots"].sum())

        summary.append({
            group_by: group,
            "total_failures": failures,
            "total_shots": shots,
            "logical_error_rate": failures / shots,
        })

    return pd.DataFrame(summary)


def paired_failure_comparison(mask_a, mask_b):
    """
    Compare two decoding strategies using the same detection events.

    Returns the number of samples where:
    - Both strategies fail.
    - Only strategy A fails.
    - Only strategy B fails.
    - Both strategies succeed.
    """

    mask_a = np.asarray(mask_a, dtype=bool)
    mask_b = np.asarray(mask_b, dtype=bool)

    if mask_a.shape != mask_b.shape:
        raise ValueError("Both masks must have the same shape.")

    return {
        "both_fail": int(np.sum(mask_a & mask_b)),
        "only_a_fails": int(np.sum(mask_a & ~mask_b)),
        "only_b_fails": int(np.sum(~mask_a & mask_b)),
        "both_succeed": int(np.sum(~mask_a & ~mask_b)),
    }


def logical_error_rate(failures, shots):
    """Calculate the logical error rate."""

    if shots <= 0:
        raise ValueError("Number of shots must be positive.")

    if failures < 0 or failures > shots:
        raise ValueError("Failures must be between zero and shots.")

    return failures / shots
