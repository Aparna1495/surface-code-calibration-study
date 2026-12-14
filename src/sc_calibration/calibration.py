
import numpy as np
import pandas as pd

from .simulation import (
    evaluate_on_shared_samples,
    exact_binomial_ci,
    make_matching,
    make_memory_circuit,
)


def _make_cached_decoder(distance, rounds, p_reset, p_readout):
    """Create and cache decoders for different assumed noise rates."""
    cache = {}

    def cached_decoder(p):
        key = round(float(p), 8)

        if key not in cache:
            circuit = make_memory_circuit(
                distance,
                rounds,
                key,
                p_reset,
                p_readout,
            )
            cache[key] = make_matching(circuit)

        return cache[key]

    return cached_decoder


def run_oracle_drift_experiment(
    actual_noise_drift=None,
    shots_per_epoch=10_000,
    periodic_interval=2,
    drift_threshold=0.002,
    seed=20261201,
    distance=5,
    rounds=5,
    p_reset=0.001,
    p_readout=0.001,
):
    """
    Simulate calibration drift using an idealized oracle.

    At update points, the strategy receives the exact current
    noise parameter. This is not a physical calibration measurement.
    """

    if actual_noise_drift is None:
        actual_noise_drift = [
            0.004, 0.006, 0.008, 0.010,
            0.012, 0.010, 0.008, 0.006
        ]

    if shots_per_epoch <= 0 or periodic_interval <= 0:
        raise ValueError("Shots and periodic interval must be positive.")

    rng = np.random.default_rng(seed)

    cached_decoder = _make_cached_decoder(
        distance, rounds, p_reset, p_readout
    )

    rows = []
    masks = {}

    static_p = float(actual_noise_drift[0])
    last_periodic = static_p
    last_threshold = static_p

    for epoch, true_p in enumerate(actual_noise_drift):

        circuit = make_memory_circuit(
            distance, rounds, true_p, p_reset, p_readout
        )

        sampler = circuit.compile_detector_sampler(
            seed=int(rng.integers(0, 2**31 - 1))
        )

        dets, obs = sampler.sample(
            shots=shots_per_epoch,
            separate_observables=True,
        )

        if epoch % periodic_interval == 0:
            last_periodic = true_p

        if abs(true_p - last_threshold) >= drift_threshold:
            last_threshold = true_p

        assumptions = {
            "Static": static_p,
            "Periodic": last_periodic,
            "Threshold-based": last_threshold,
        }

        for strategy, assumed_p in assumptions.items():

            mask = evaluate_on_shared_samples(
                dets,
                obs,
                cached_decoder(assumed_p),
            )

            masks[(epoch, strategy)] = mask

            failures = int(mask.sum())
            lo, hi = exact_binomial_ci(
                failures, shots_per_epoch
            )

            rows.append({
                "epoch": epoch + 1,
                "actual_p": true_p,
                "strategy": strategy,
                "assumed_p": assumed_p,
                "failures": failures,
                "shots": int(shots_per_epoch),
                "logical_error_rate": failures / shots_per_epoch,
                "ci_lower": lo,
                "ci_upper": hi,
            })

    return pd.DataFrame(rows), masks


def run_noisy_calibration_experiment(
    actual_noise=None,
    calibration_shots=10_000,
    shots_per_epoch=10_000,
    periodic_interval=2,
    drift_threshold=0.002,
    calibration_seed=20261202,
    data_seed=20261203,
    distance=5,
    rounds=5,
    p_reset=0.001,
    p_readout=0.001,
):
    """
    Compare calibration strategies using noisy binomial estimates.

    Calibration estimates are simplified probe measurements,
    not a complete physical gate-characterization protocol.
    """

    if actual_noise is None:
        actual_noise = np.array([
            0.004, 0.006, 0.008, 0.010,
            0.012, 0.010, 0.008, 0.006
        ])

    actual_noise = np.asarray(actual_noise, dtype=float)

    if calibration_shots <= 0 or shots_per_epoch <= 0:
        raise ValueError("Shot counts must be positive.")

    if periodic_interval <= 0:
        raise ValueError("Periodic interval must be positive.")

    if np.any((actual_noise < 0) | (actual_noise > 1)):
        raise ValueError("Noise probabilities must be between 0 and 1.")

    cal_rng = np.random.default_rng(calibration_seed)
    data_rng = np.random.default_rng(data_seed)

    calibration_estimates = (
        cal_rng.binomial(calibration_shots, actual_noise)
        / calibration_shots
    )

    calibration_df = pd.DataFrame({
        "epoch": np.arange(1, len(actual_noise) + 1),
        "actual_p": actual_noise,
        "estimated_p": calibration_estimates,
    })

    cached_decoder = _make_cached_decoder(
        distance, rounds, p_reset, p_readout
    )

    initial = float(calibration_estimates[0])
    static_p = initial
    last_periodic = initial
    last_threshold = initial

    rows = []
    masks = {}

    for epoch, true_p in enumerate(actual_noise):

        circuit = make_memory_circuit(
            distance, rounds, true_p, p_reset, p_readout
        )

        sampler = circuit.compile_detector_sampler(
            seed=int(data_rng.integers(0, 2**31 - 1))
        )

        dets, obs = sampler.sample(
            shots=shots_per_epoch,
            separate_observables=True,
        )

        estimated_p = float(calibration_estimates[epoch])

        if epoch % periodic_interval == 0:
            last_periodic = estimated_p

        if abs(estimated_p - last_threshold) >= drift_threshold:
            last_threshold = estimated_p

        assumptions = {
            "Static": static_p,
            "Periodic": last_periodic,
            "Threshold-based": last_threshold,
        }

        for strategy, assumed_p in assumptions.items():

            mask = evaluate_on_shared_samples(
                dets,
                obs,
                cached_decoder(assumed_p),
            )

            masks[(epoch, strategy)] = mask

            failures = int(mask.sum())
            lo, hi = exact_binomial_ci(
                failures, shots_per_epoch
            )

            rows.append({
                "epoch": epoch + 1,
                "actual_p": true_p,
                "strategy": strategy,
                "estimated_assumed_p": assumed_p,
                "failures": failures,
                "shots": int(shots_per_epoch),
                "logical_error_rate": failures / shots_per_epoch,
                "ci_lower": lo,
                "ci_upper": hi,
            })

    noisy_cal_df = pd.DataFrame(rows)

    resource_df = pd.DataFrame({
        "strategy": [
            "Static",
            "Periodic",
            "Threshold-based",
        ],
        "calibration_measurements": [
            1,
            len(range(0, len(actual_noise), periodic_interval)),
            len(actual_noise),
        ],
    })

    resource_df["calibration_shots"] = (
        resource_df["calibration_measurements"]
        * calibration_shots
    )

    return calibration_df, noisy_cal_df, resource_df, masks
