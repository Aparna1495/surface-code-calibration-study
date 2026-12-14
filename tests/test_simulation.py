
import numpy as np
import pytest

from sc_calibration.simulation import (
    make_memory_circuit,
    make_matching,
    exact_binomial_ci,
    evaluate_decoder,
)


def test_memory_circuit_is_generated():
    circuit = make_memory_circuit(
        distance=3,
        rounds=3,
        p_gate=0.001,
    )

    assert circuit.num_detectors > 0
    assert circuit.num_observables > 0


def test_matching_decoder_is_created():
    circuit = make_memory_circuit(
        distance=3,
        rounds=3,
        p_gate=0.001,
    )

    matching = make_matching(circuit)

    assert matching is not None


def test_confidence_interval_is_valid():
    lower, upper = exact_binomial_ci(5, 100)

    assert 0 <= lower <= upper <= 1
    assert lower < 0.05 < upper


def test_zero_failures_confidence_interval():
    lower, upper = exact_binomial_ci(0, 100)

    assert lower == 0
    assert 0 < upper < 1


def test_invalid_confidence_interval_input():
    with pytest.raises(ValueError):
        exact_binomial_ci(101, 100)


def test_decoder_evaluation_is_reproducible():
    circuit = make_memory_circuit(
        distance=3,
        rounds=3,
        p_gate=0.001,
    )
    matching = make_matching(circuit)

    result_a = evaluate_decoder(
        circuit, matching, shots=100, seed=1234
    )
    result_b = evaluate_decoder(
        circuit, matching, shots=100, seed=1234
    )

    assert result_a["failures"] == result_b["failures"]
    np.testing.assert_array_equal(
        result_a["failure_mask"],
        result_b["failure_mask"],
    )
