
import numpy as np
import pymatching
import stim
from scipy.stats import beta


def make_memory_circuit(
    distance, rounds, p_gate,
    p_reset=None, p_readout=None
):
    if p_reset is None:
        p_reset = p_gate

    if p_readout is None:
        p_readout = p_gate

    return stim.Circuit.generated(
        "surface_code:rotated_memory_z",
        distance=distance,
        rounds=rounds,
        after_clifford_depolarization=float(p_gate),
        after_reset_flip_probability=float(p_reset),
        before_measure_flip_probability=float(p_readout),
    )


def make_matching(circuit):
    dem = circuit.detector_error_model(
        decompose_errors=True
    )
    return pymatching.Matching.from_detector_error_model(dem)




def exact_binomial_ci(k, n, confidence=0.95):
    if not isinstance(k, (int, np.integer)):
        raise TypeError("k must be an integer.")

    if not isinstance(n, (int, np.integer)):
        raise TypeError("n must be an integer.")

    if n <= 0:
        raise ValueError("n must be a positive integer.")

    if k < 0 or k > n:
        raise ValueError("k must be between 0 and n.")

    if not 0 < confidence < 1:
        raise ValueError("confidence must be between 0 and 1.")

    alpha = 1 - confidence

    lo = (
        0.0 if k == 0
        else beta.ppf(alpha / 2, k, n - k + 1)
    )

    hi = (
        1.0 if k == n
        else beta.ppf(1 - alpha / 2, k + 1, n - k)
    )

    return float(lo), float(hi)



   


def evaluate_decoder(circuit, matching, shots, seed):
    sampler = circuit.compile_detector_sampler(
        seed=int(seed)
    )

    dets, obs = sampler.sample(
        shots=shots,
        separate_observables=True
    )

    pred = matching.decode_batch(dets)
    failures = np.any(pred != obs, axis=1)

    k = int(failures.sum())
    lo, hi = exact_binomial_ci(k, shots)

    return {
        "shots": int(shots),
        "failures": k,
        "logical_error_rate": k / shots,
        "ci_lower": lo,
        "ci_upper": hi,
        "failure_mask": failures,
    }


def evaluate_on_shared_samples(
    detection_events,
    actual_observables,
    matching
):
    pred = matching.decode_batch(detection_events)

    return np.any(
        pred != actual_observables,
        axis=1
    )
