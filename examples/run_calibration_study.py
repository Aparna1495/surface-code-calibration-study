
from pathlib import Path

from sc_calibration.calibration import (
    run_noisy_calibration_experiment,
    run_oracle_drift_experiment,
)


def main():
    output_dir = Path("results")
    output_dir.mkdir(exist_ok=True)

    print("Running oracle calibration drift experiment...")

    oracle_results, _ = run_oracle_drift_experiment(
        shots_per_epoch=10_000,
        seed=20261201,
    )

    oracle_results.to_csv(
        output_dir / "oracle_drift_results.csv",
        index=False,
    )

    print("Running noisy calibration experiment...")

    calibration, noisy_results, resources, _ = (
        run_noisy_calibration_experiment(
            calibration_shots=10_000,
            shots_per_epoch=10_000,
            calibration_seed=20261202,
            data_seed=20261203,
        )
    )

    calibration.to_csv(
        output_dir / "calibration_estimates.csv",
        index=False,
    )

    noisy_results.to_csv(
        output_dir / "noisy_calibration_results.csv",
        index=False,
    )

    resources.to_csv(
        output_dir / "calibration_resources.csv",
        index=False,
    )

    print("\nAll experiments completed.")
    print(f"Results saved in: {output_dir.resolve()}")


if __name__ == "__main__":
    main()
