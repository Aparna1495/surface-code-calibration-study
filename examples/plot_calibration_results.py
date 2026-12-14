
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


RESULTS_DIR = Path("results")
PLOTS_DIR = RESULTS_DIR / "plots"


def plot_logical_error_rates(csv_file, output_file, title):
    data = pd.read_csv(RESULTS_DIR / csv_file)

    required = {
        "epoch",
        "strategy",
        "logical_error_rate",
        "ci_lower",
        "ci_upper",
    }

    missing = required.difference(data.columns)

    if missing:
        raise ValueError(
            f"Missing required columns in {csv_file}: {sorted(missing)}"
        )

    fig, ax = plt.subplots(figsize=(9, 5))

    for strategy, group in data.groupby("strategy"):
        group = group.sort_values("epoch")

        ax.plot(
            group["epoch"],
            group["logical_error_rate"],
            marker="o",
            label=strategy,
        )

        ax.fill_between(
            group["epoch"],
            group["ci_lower"],
            group["ci_upper"],
            alpha=0.15,
        )

    ax.set_xlabel("Experiment epoch")
    ax.set_ylabel("Logical error rate")
    ax.set_title(title)
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()

    PLOTS_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(PLOTS_DIR / output_file, dpi=300)
    plt.close(fig)

    print(f"Saved: {PLOTS_DIR / output_file}")


def main():
    plot_logical_error_rates(
        "oracle_drift_results.csv",
        "oracle_drift_comparison.png",
        "Decoder Performance under Calibration Drift",
    )

    plot_logical_error_rates(
        "noisy_calibration_results.csv",
        "noisy_calibration_comparison.png",
        "Decoder Performance with Noisy Calibration Estimates",
    )


if __name__ == "__main__":
    main()
