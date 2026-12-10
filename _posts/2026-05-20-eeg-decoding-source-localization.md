---
layout: post
title: eeg_decoding -> source_localization
date: '2026-05-20 01:43:56'
obsidian_sync: true
obsidian_source: Source Localization/eeg_decoding -> source_localization.md
tags:
- research
- eeg
- source-localization
- motor-imagery
---

---
### Problem Statement & Goals

EEG signals recorded at the scalp are a linear mixture of electrical activity from many distributed cortical sources. Motor imagery (MI) — imagining limb movements without executing them — produces characteristic patterns (ERD/ERS in mu and beta bands) that deep learning models can classify from raw electrode data. However, these models operate entirely in **sensor space**: they learn *that* a mental state occurred, not *where* in the brain it originated. Source localization — inverting the EEG forward model to recover the underlying neural generators — is inherently ill-posed (far fewer equations than unknowns) and requires strong priors or constraints.

This research bridges the two domains: train a high-accuracy EEG-MI decoder, use the model's learned representations and interpretability to produce data-driven spatial evidence, and apply that evidence to constrain the source localization inverse problem.

**Pipeline:** `EEG Decoding → GradCAM Attributions → Source Localization`

#### Goals

| # | Goal | Success Criterion |
|---|------|-------------------|
| G1 | **High-accuracy EEG-MI decoder** | ≥85–90% 4-class accuracy across 108 subjects |
| G2 | **Sensor-space attribution maps** | GradCAM highlights neurophysiologically plausible electrodes (contralateral C3/C4 in mu/beta) |
| G3 | **Cortical source localization** | GradCAM maps used as spatial priors to regularize the ill-posed inverse problem, recovering source estimates |

<div class="callout callout-important" markdown="1">
<p class="callout-title">Gate: G1 → G2 → G3</p>

G2 is only meaningful once G1 is reliable — attribution maps from an uncertain model reflect noise, not neuroscience. G3 is blocked until G2 produces valid maps. Accuracy is the rate-limiting step.

</div>

---
### Lit Review

1.  **Learning Representations from EEG with Deep Recurrent Convolutional Neural Networks (RCNN)**
2. **Cascade & Parallel Neural Architectures for EEG-MI**
3. **EEG-Based Intention Recognition with Deep Learning and Grad-CAM**

<div class="callout callout-note" markdown="1">
<p class="callout-title">Goal Alignment</p>

Papers 1–2 establish the RCNN backbone architecture targeted at **G1**. Paper 3 provides the GradCAM methodology that bridges **G1 → G2**. Source localization literature (**G3**) is a separate track, currently in progress — see Literature Review section below.

</div>

---
### Neuro-prerequisites

*   **ERS / ERD (Event-Related Synchronization / Desynchronization)**
*   **Frequency Bands:**
	* **Beta waves (13-30Hz)**  
	* **Mu rhythms (8-12Hz)**
*   **Brain Activation Patterns & Electrode Topography** 
	* **C3-C4-Cz** 
* **Window-sizes for segmentation**

<div class="callout callout-note" markdown="1">
<p class="callout-title">Goal Alignment</p>

Directly supports **G2 validation**: contralateral C3/C4 suppression in mu/beta during MI is the neurophysiological ground truth against which GradCAM maps must be checked. Without this grounding, attribution maps cannot be interpreted as meaningful or dismissed as noise.

</div>

---
### Source code upgrade

- Grabbed official parallel and cascade RCNN code: [Github](https://github.com/dalinzhang/Cascade-Parallel)
- Code revamp
	- Updated libraries
	- Modularized code
	- Functional changes
- Added local hyperparam **sweeping** file for multiple 10 epoch runs(concat-add-concatFC-concateConv1D)
- **Visualizations** for tracking results
- **Lazy loading** for Datasets
- Optimized for apple silicon MPS
- Adjusted hyperparams for local run
- **Code-runs centered around Parallel RCNN Model**
- Data pre-processed into `.npz` windows: `W=10` frames per sample.

<div class="callout callout-note" markdown="1">
<p class="callout-title">Goal Alignment</p>

Infrastructure prerequisite for **G1**. A reproducible, sweep-ready codebase is necessary before systematic accuracy improvement is possible. Does not advance G2 or G3 directly, but makes the entire pipeline executable.

</div>

---

### Paper Hyperparameters

| Category       | Parameter         | Value         |     |
| -------------- | ----------------- | ------------- | --- |
| Architecture   | Fusion            | concat        |     |
|                | CNN Layers        | 3             |     |
|                | Kernel Size       | 3×3           |     |
|                | Kernel Stride     | 1             |     |
|                | Filters           | 32 → 64 → 128 |     |
|                | CNN FC Size       | 1024          |     |
|                | RNN FC Input      | 1024          |     |
|                | RNN FC Output     | 1024          |     |
|                | LSTM Layers       | 1             |     |
|                | LSTM Hidden Size  | 16            |     |
|                | Activation        | ELU           |     |
| Regularization | Dropout           | 0.5           |     |
|                | L2 Coefficient    | 0.0005        |     |
|                | L2 Enabled        | False         |     |
| Training       | Optimizer         | Adam          |     |
|                | Learning Rate     | 0.0001        |     |
|                | Epochs            | 400           |     |
|                | Batch Size        | 300           |     |
|                | Train/Test Split  | 75% / 25%     |     |
|                | Random Seed       | 33            |     |
| Data / Input   | Subjects          | 108           |     |
|                | Window Size       | 10            |     |
|                | Time Steps        | 10            |     |
|                | EEG Electrodes    | 64            |     |
|                | CNN Input Shape   | 10 × 11 × 1   |     |
|                | Number of Classes | 4             |     |
|                | Normalization     | 2D            |     |
|                | Calibration       | N             |     |

<div class="callout callout-note" markdown="1">
<p class="callout-title">Goal Alignment</p>

Reference baseline for **G1**. Defines the architectural envelope proven by the authors. Deviations from this (upscaled hidden sizes, different fusion) are explored in GCP runs to push toward the ≥85–90% target.

</div>

---


### Experiments — Local (Apple M2 Pro, MPS)

> **Subjects used locally:** 12 subjects (10 train/val pool + 2 blind test)
> **Baseline chance accuracy:** 25% (4 classes)

#### Results 1 — Baseline (100 epochs)

| Setting       | Value                        |
| ------------- | ---------------------------- |
| Epochs        | 100 (checkpoints at 65, 100) |
| Batch         | 32, LR 1e-4                  |
| CNN depth     | 3× Conv2d (32→64→128)        |
| Fusion        | add                          |
| GRU hidden    | 16, 2 layers                 |
| Bidirectional | No                           |

- First full training run; validated that the pipeline works end-to-end.
---

#### Results 2 — Hyperparameter Sweep + 70 epochs

- Played around with different hyperparams for batch size and learning rates.
- Results(top)
- Batch_size=32 works best since data is already overfitting. Adaptable learning rate- yet to implement(1e-4 works well currently).

| Setting      | Value     |
| ------------ | --------- |
| Epochs       | 70        |
| Best val acc | **43.7%** |

**Fusion sweep** (10 epochs each):

| Fusion          | Best Val Acc |
| --------------- | ------------ |
| `add (256)`     | **0.3445** ✓ |
| `concat_fc`     | 0.3422       |
| `concat_conv1d` | 0.3383       |
| `concat`        | 0.3347       |

→ Confirmed **`add` fusion** as default going forward.

---

#### Results 3 — Deeper CNN + Bidirectional GRU (80 epochs)

| Change | Detail |
|---|---|
| CNN depth | Added 4th Conv2d layer (→ 256 channels) |
| GRU | Bidirectional enabled |
| Best val acc | **39.6%** |

- Performance *regressed* vs. Results 2.
- Hypothesis: more parameters without more data → overfitting on 12 subjects; bidirectional GRU may not help on short W=10 windows.

---

#### Results 4 — Reverted / Refined (50 epochs)

| Setting | Value |
|---|---|
| Epochs | 50 |
| Best val acc | **49.9%** |

- Recovered best local accuracy to date.
- Kept 4th conv layer but turned off bidirectional (or tuned other settings).

---

#### Results 5 — LR Scheduler + Gaussian Noise (50 epochs)

| Addition | Detail |
|---|---|
| LR schedule | CosineAnnealingLR (T_max=100, η_min=1e-6) |
| Noise augmentation | Gaussian noise σ=0.05 on training samples only |
| Best val acc | **36.7%** |

- Significant regression.
- Likely cause: noise std too high for the small 12-subject training set; cosine schedule may be decaying too fast at 50 epochs relative to T_max=100.

---

#### Results 6 — Gradient Accumulation (60 epochs)

| Addition | Detail |
|---|---|
| Grad accum | 4 steps → effective batch = 128 |
| Best val acc | **49.0%** |

- Comparable to Results 4; smoother gradients didn't hurt but didn't significantly improve either.
- Kept as a feature for the GCP run where larger batches are feasible.

<div class="callout callout-note" markdown="1">
<p class="callout-title">Goal Alignment — Local Experiments</p>

These runs advance **G1** only as far as data scale allows. Best local result: 49.9% (12 subjects) vs. 25% chance — a signal that the architecture learns, not that it's sufficient. Overfitting at small N means most optimization techniques cannot be meaningfully evaluated here. **G2 and G3 are unaffected** — accuracy is too low for attribution maps to be meaningful at any scale.

</div>

---

## Conclusion 1:

- Overfitting locally at 12 subjects.
- Not enough local compute for >12 subjects.
- Optimization techniques improve the validation accuracy but only ever so slightly. 
- Real jumps in validation accuracy would come from increasing the number of subjects to >50. 
- Other things matter too:
	- More depth(another CNN layer)= better results
	- Gradient Accumulation, Annealing Learning rate, LR Scheduler, switching to GRU (Gradcam paper)

Yet to explore whether the following optimization techniques provide better results @ subjects = 108:
- Gaussian Noise, Bidirectional GRU, adding a layer to the GRU
- GradCAM
- Sweeping file use- fusion strategies

---

### Latest Test — Google Cloud (GCP Compute VM)

>  **GCP Compute VM Instance** (`c3-standard-8`).
>  **GCP Boot disk: 20GB**
> **Data:** pulled from GCS bucket `parallel_eeg_decoding`
> **All 108 subjects used** (88 train / 10 val / 10 blind test)

### Model Config (GCP — upscaled)

{% raw %}
```python
PARALLEL_CFG = dict(
    conv_channels = 32,
    cnn_fc        = 512,       # ↑ from 256
    n_electrodes  = 64,
    rnn_fc_in     = 512,       # ↑ from 256
    gru_hidden    = 128,       # ↑ from 16
    gru_layers    = 2,
    rnn_fc_out    = 512,       # ↑ from 256
    fusion        = "concat_fc",
)
```
{% endraw %}

### GCP Hyperparameters

| Param       | Value                                     |
| ----------- | ----------------------------------------- |
| Epochs      | 100 (early stopping patience=15)          |
| Batch       | 32                                        |
| LR          | 1e-4                                      |
| Grad accum  | 4 steps (eff. batch 128)                  |
| LR schedule | CosineAnnealingLR (T_max=100, η_min=1e-6) |
| Noise       | σ=0.05 (train only)                       |
| Dropout     | 0.5                                       |

### GCP Results (50 epochs — stagnated)
#### Scale-Out Performance Run (`results_50_2026-05-09_11-53-54`):

Training full Parallel RCNN on the massive cohort produced state-of-the-art convergence:
*   **Configurations**: 108 Subjects | 100 planned epochs | Batch 32 with **Gradient Accumulation (4)** | `concat_fc` fusion | `gru_hidden=128` | `noise_std=0.05`.
*   **Accuracy Jump**: Achieved a stellar **77.48% Test Accuracy** (77.43% Validation).
*   **Stagnancy Observation**: Reached a flat plateau around epoch 45-50 where validation loss hit `0.539` and learning rate bottomed out at `1e-6` before cyclicly returning.

<div class="callout callout-note" markdown="1">
<p class="callout-title">Goal Alignment — GCP Run</p>

Largest advance toward **G1** to date: 77.48% at full scale. This is the first result that proves the architecture is learning generalizable representations, not memorizing small-N artifacts. An 8–12% gap remains before GradCAM (**G2**) becomes reliable. **G3 remains fully blocked** — no attribution maps, no source constraints.

</div>

---

## Conclusion 2

1.  Increase the period of the `CosineAnnealingLR` to stretch out the decay curve, preventing the learning rate from hitting `1e-6` too prematurely.
2. Investigate Readout depth- would a readout layer with another FC attached work better?
3. Experiment runs- optimization techniques listed in conclusion 1.
4. GradCAM after an accuracy > 85-90%

---

### Literature Review:

We can break this down into three parts:
- Core concepts- to understand the inverse-ill-posed problem better mathematically
- Field Surveys- Surveys and reviews on foundational models, and the current state of the field
- Papers on the current State of the art

I have some papers worth looking into that I'm planning on going through while the experiments run, we should take a look this Saturday.

<div class="callout callout-note" markdown="1">
<p class="callout-title">Goal Alignment</p>

Directly targets **G3**. Without formal grounding in the forward model, regularization strategies (LORETA, eLORETA, MNE, beamforming), and the current state of the art, the source localization step cannot be designed. This track runs in parallel with the accuracy work but feeds into G3 exclusively.

</div>

---

### Gaps

These are the open gaps between the current state and the three goals.

#### Gap 1 — Accuracy (G1, immediate)
**Current:** 77.48% → **Target:** ≥85–90%

The LR schedule decays too aggressively: `CosineAnnealingLR` with `T_max=100` hits `η_min=1e-6` by epoch 45–50, stalling training prematurely. Extending `T_max` (e.g., 200–300) or using a warmup + cosine schedule is the most direct lever. Additionally, the following optimizations from Conclusion 1 have not been tested at 108 subjects and could each contribute incrementally: Gaussian noise augmentation, bidirectional GRU, deeper GRU stack, full fusion strategy sweep.

#### Gap 2 — Model Interpretability (G2, blocked on G1)
**Current:** Not started → **Target:** GradCAM activation maps over electrodes × time

GradCAM has not been implemented or validated. Even defining what a "correct" GradCAM result looks like requires G1 to close first — contralateral C3/C4 suppression in mu/beta is the expected pattern, but this is only recoverable from a model that reliably predicts the correct class. Until accuracy clears the threshold, this gap cannot be meaningfully narrowed.

#### Gap 3 — Source Localization Formulation (G3, blocked on G2)
**Current:** Not formalized → **Target:** Source estimates from GradCAM-constrained inverse problem

The EEG inverse problem setup (forward model, lead field matrix, regularization) has not been formally defined for this pipeline. Two sub-gaps exist:
- **Math gap:** The ill-posed inverse problem and how to parameterize GradCAM maps as spatial priors (e.g., weighted minimum-norm, Bayesian prior on source covariance) is not yet specified.
- **Literature gap:** The review of source localization methods is in progress but incomplete — the specific regularization approaches that can incorporate learned spatial weights are not yet identified.

#### Gap 4 — Sensor-to-Source Bridge (G2 → G3, design gap)
Even once G2 produces valid attribution maps, there is no designed method to translate electrode-space GradCAM activations into source-space constraints. This is an architectural gap in the pipeline itself — the interface between the decoding stage and the localization stage needs to be explicitly designed.

#### Gap 5 — Generalization (cross-subject, latent)
All experiments use within-dataset splits on PhysioNet. Cross-subject generalization — critical for any real-world BCI or clinical source localization application — has not been evaluated. This gap does not block G1–G3 but will become relevant before the approach can be considered externally valid.

---
