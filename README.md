# End-to-End Surface-Code Simulation and Decoding under Circuit-Level Noise

A simulation study of quantum error correction using **Stim** and **PyMatching**, investigating logical error rates, code-distance scaling, decoder mismatch, spatially varying noise, and calibration drift.

## Overview

This project investigates the performance of rotated surface-code memory circuits under circuit-level noise using Stim and Minimum-Weight Perfect Matching (MWPM).

The study examines how decoder performance changes when the assumed noise model differs from the simulated device noise. Particular attention is given to global noise mismatch, spatial variation, calibration drift, and noisy calibration estimates.

## Research Objectives

- Simulate rotated surface-code memory circuits.
- Construct detector error models using Stim.
- Decode detection events using PyMatching.
- Investigate logical error rates under different noise strengths.
- Compare performance across code distances.
- Evaluate sensitivity to decoder noise-model mismatch.
- Study calibration drift and adaptive decoder-update strategies.
- Quantify calibration measurement overhead.

## Technology Stack

- Python
- Stim
- PyMatching
- NumPy
- SciPy
- pandas
- Matplotlib
- Google Colab

## Experimental Scope

The project comprises ten experimental milestones:

1. Surface-code memory simulation and baseline decoding.
2. Detector-event and logical-failure analysis.
3. Noise-dependent logical error-rate evaluation.
4. Code-distance scaling.
5. Refined noise sweeps and statistical analysis.
6. Reproducibility testing.
7. Global decoder calibration mismatch.
8. Spatially varying noise and stale calibration.
9. Calibration drift and decoder updating.
10. Noisy calibration estimation and resource-aware updating.

## Statistical Analysis

The simulations employ binomial confidence intervals and paired exact binomial tests to compare decoder outcomes on shared detection-event samples.

## Important Limitations

The calibration experiments use simplified simulated noise models and calibration-probe assumptions. They do not constitute experimental validation on physical quantum hardware.

The results should be interpreted within the assumptions of the simulated circuits, noise models, and decoding methods. Statistical significance and reproducibility are considered when interpreting performance differences.

## Future Work

- More realistic qubit-specific calibration models.
- Time-dependent and correlated noise.
- Calibration uncertainty and measurement overhead.
- Improved decoder strategies.
- Hardware-informed validation.

## Author

**Aparna Sasi**

Research interests: Quantum Error Correction, Fault-Tolerant Quantum Computing, Quantum Hardware, and Quantum Device Characterization.
