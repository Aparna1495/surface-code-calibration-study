
from sc_calibration.calibration import (
    run_noisy_calibration_experiment,
    run_oracle_drift_experiment,
)


def test_oracle_drift_experiment_runs():
    results, masks = run_oracle_drift_experiment(
        actual_noise_drift=[0.004, 0.006],
        shots_per_epoch=100,
        seed=123,
    )

    assert len(results) == 6
    assert len(masks) == 6
    assert set(results["strategy"]) == {
        "Static",
        "Periodic",
        "Threshold-based",
    }


def test_noisy_calibration_experiment_runs():
    calibration, results, _resources, masks = (
        run_noisy_calibration_experiment(
            actual_noise=[0.004, 0.006],
            calibration_shots=100,
            shots_per_epoch=100,
            calibration_seed=123,
            data_seed=456,
        )
    )

    assert len(calibration) == 2
    assert len(results) == 6
    assert len(masks) == 6


def test_noisy_calibration_resource_accounting():
    _, _, resources, _ = run_noisy_calibration_experiment(
        actual_noise=[0.004, 0.006, 0.008, 0.010],
        calibration_shots=100,
        shots_per_epoch=100,
        periodic_interval=2,
        calibration_seed=123,
        data_seed=456,
    )

    measurements = dict(
        zip(resources["strategy"], resources["calibration_measurements"])
    )

    assert measurements["Static"] == 1
    assert measurements["Periodic"] == 2
    assert measurements["Threshold-based"] == 4
