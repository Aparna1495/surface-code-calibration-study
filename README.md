# Surface-Code Calibration Study

A Python research project investigating calibration-aware decoding and logical error rates in rotated surface-code memory experiments using **Stim** and **PyMatching**.

## Overview

This project studies how changes in physical noise and calibration estimates affect quantum error-correction performance.

It explores different decoder-update strategies and compares their logical failure rates under simulated noise conditions.

The project also examines the trade-off between calibration resources and decoder performance.

## Research Objectives

- Simulate rotated surface-code memory circuits.
- Decode detection events using minimum-weight perfect matching (MWPM).
- Evaluate logical error rates across different noise conditions.
- Investigate decoder performance under calibration drift.
- Compare static, periodic and threshold-based decoder updates.
- Study the effect of noisy calibration estimates.
- Quantify calibration resource requirements.
- Evaluate statistical uncertainty using binomial confidence intervals.

## Methodology

The project uses:

- **Stim:** Quantum error-correction circuit generation and detector sampling.
- **PyMatching:** MWPM decoding.
- **NumPy:** Numerical computation and random sampling.
- **SciPy:** Statistical calculations and confidence intervals.
- **Pandas:** Experiment results and data analysis.
- **Pytest:** Automated testing.
- **Ruff:** Python code-quality checks.

### Calibration strategies

Three decoder strategies are investigated:

1. **Static:** Uses an initially calibrated decoder without subsequent updates.
2. **Periodic:** Updates the decoder at predefined intervals.
3. **Threshold-based:** Updates the decoder when the estimated noise changes beyond a specified threshold.

The experiments compare these strategies using shared detection-event samples to support paired comparisons.

## Statistical Evaluation

The project includes:

- Logical error-rate estimation.
- Exact binomial confidence intervals.
- Paired failure comparisons.
- Calibration measurement and shot accounting.

## Project Structure

```text
surface-code-calibration-study/
├── src/
│   └── sc_calibration/
│       ├── __init__.py
│       ├── simulation.py
│       ├── calibration.py
│       └── statistics.py
├── tests/
│   ├── test_simulation.py
│   ├── test_calibration.py
│   └── test_statistics.py
├── notebooks/
│   └── surface_code_calibration_study.ipynb
├── .github/
│   └── workflows/
│       └── ci.yml
├── pyproject.toml
└── README.md
```

## Installation

Requires Python 3.10 or later.

Clone the repository:

```bash
git clone https://github.com/Aparna1495/surface-code-calibration-study.git
cd surface-code-calibration-study
```

Install the project and development dependencies:

```bash
pip install -e ".[dev]"
```

## Quick Start

Generate a rotated surface-code memory circuit, create an MWPM decoder, and evaluate its performance.

```python
from sc_calibration import (
    make_memory_circuit,
    make_matching,
    evaluate_decoder,
)

circuit = make_memory_circuit(
    distance=3,
    rounds=3,
    p_gate=0.001,
)

matching = make_matching(circuit)

results = evaluate_decoder(
    circuit,
    matching,
    shots=1000,
    seed=1234,
)

print("Logical error rate:", results["logical_error_rate"])
print("Failures:", results["failures"])
print("Confidence interval:", results["ci_lower"], results["ci_upper"])
```


## Running Tests

Run the automated test suite:

```bash
pytest -v
```

Run code-quality checks:

```bash
ruff check src tests 
```

## Continuous Integration

GitHub Actions automatically runs the test suite and Ruff code-quality checks when changes are pushed to the main branch or submitted through a pull request.


## Reproducibility

The experiment scripts use fixed random seeds to support reproducible
simulation runs.

Run the complete experiment workflow from the repository root:

```bash
python examples/run_calibration_study.py
```

The default configuration uses:

- 10,000 quantum error-correction shots per epoch.
- 10,000 calibration shots per epoch in the noisy-calibration experiment.
- Fixed random seeds for the oracle-drift, calibration-estimation,
  and QEC sampling procedures.

The random seeds are:

| Experiment | Seed |
|---|---:|
| Oracle drift | 20261201 |
| Calibration estimation | 20261202 |
| QEC sampling | 20261203 |

The experiment outputs are saved as CSV files in the `results/` directory.

To generate plots after running the experiments:

```bash
python examples/plot_calibration_results.py
```

Plots are saved in `results/plots/`.

Reproducibility applies to the same software environment and simulation
configuration. Results are based on simulated noise models, not
experimental quantum hardware measurements.

## API Reference

The `sc_calibration` package provides reusable functions for surface-code
simulation, decoder evaluation, calibration experiments, and statistical
analysis.

### Simulation

- `make_memory_circuit()` — Generates a rotated surface-code Z-memory
  circuit using Stim.
- `make_matching()` — Constructs a minimum-weight perfect matching
  decoder using PyMatching.
- `evaluate_decoder()` — Evaluates decoder performance using sampled
  detection events and logical observables.
- `evaluate_on_shared_samples()` — Compares decoder performance on
  the same detection-event samples.
- `exact_binomial_ci()` — Calculates an exact binomial confidence
  interval for a measured failure probability.

### Calibration experiments

- `run_oracle_drift_experiment()` — Compares static, periodic, and
  threshold-based decoder updates under an idealized oracle-calibration
  model.
- `run_noisy_calibration_experiment()` — Studies decoder updates using
  noisy calibration estimates and compares calibration resource usage.

### Statistical analysis

- `logical_error_rate()` — Calculates the logical error rate from
  failure and shot counts.
- `paired_failure_comparison()` — Compares two decoder failure masks
  on shared samples.
- `summarize_logical_errors()` — Aggregates failures and shots by
  experimental strategy.

### Importing the package

```python
from sc_calibration import (
    make_memory_circuit,
    make_matching,
    evaluate_decoder,
    run_oracle_drift_experiment,
    run_noisy_calibration_experiment,
)
```

Install the package using the instructions in the Installation section
before importing it.



## Scope and Limitations

The calibration experiments use simplified simulated noise and calibration-estimation models. In particular, oracle calibration represents an idealized reference strategy rather than a physical calibration measurement protocol.

The results should therefore be interpreted as simulation-based studies, not experimental hardware benchmarks.

## Author

**Aparna Sasi**

MSc Applied Physics | Quantum Computing and Quantum Error Correction

GitHub: [Aparna1495](https://github.com/Aparna1495)

