---
layout: post
title: 1 Wavelet Transform
date: '2026-11-23 14:32:51'
obsidian_sync: true
obsidian_source: Source Localization/1 Wavelet Transform.md
---

The paragraph you quoted actually contains **two distinct ideas**:
1. **The epoching & baseline strategy** (`8.5s` unified epoch $$\rightarrow$$ artifact removal $$\rightarrow$$ shared `[-1s, 0s]` baseline $$\rightarrow$$ slice `2s` Delay + `2s` Amount).
2. **The Morlet wavelet transform itself** (converting raw voltage $$\mu\text{V}$$ into `50`-frequency log-power spectrograms).

In [01_preprocess.ipynb](file:///Users/hetthakkar/Desktop/Research/Github/localize-ds006446/01_preprocess.ipynb), we **kept 100% of #1**, and we **skipped #2** only because of your project constraint (`Objective 2`: *use raw time-domain amplitude rather than frequency-band transformations*).

However, from an EEG neuroscience and deep-learning perspective, **what the Morlet transform does is very important**—and if we don't account for *why* the paper used it, a naive raw-amplitude model will miss key signals. Here is why:

---

### 1. What We Already Kept From That Paragraph (and Why It Was Critical)
Even in raw time-domain voltage, three points from that paragraph are already built into [01_preprocess.ipynb](file:///Users/hetthakkar/Desktop/Research/Github/localize-ds006446/01_preprocess.ipynb):
- **Unified `8.5s` epoch (`[-2.0s, +6.5s]`) before slicing (`Delay` + `Amount`):** Ensures `AutoReject` and `Infomax ICA` apply the **exact same spatial unmixing matrix** to both the Delay and Amount windows.
- **Filtering before slicing (`1–100 Hz` bandpass + `60 Hz` notch on the full recording):** Avoids filter ringing/edge artifacts at the boundaries of the `2.0s` windows (the time-domain equivalent of Torrence & Compo's boundary effect).
- **Single pre-delay baseline (`[-1.0s, 0.0s]`) used for both `Delay` and `Amount`:** If an EFT cue triggers sustained mental imagery that carries over into the jittered blank screen and the Amount window, re-baselining right before the Amount screen would subtract out the very imagery signal we want to decode.

---

### 2. Why the Morlet Transform Itself Matters (What You Lose Without It)
The paper's core findings are **oscillatory power effects**, not just slow time-locked ERPs:
- **EFT Cue effect:** High-gamma (`~83 Hz`) at `T7`, plus theta/alpha (`4–15 Hz`) at `AF3` and `O1`.
- **Vividness effect:** Alpha/beta suppression (`8–20 Hz`) at left parietal `P3` during Construction (`Delay`) and Elaboration (`Amount`).

If you feed **raw time-domain voltage** directly into a spatial network without a wavelet-like step, three problems happen:

1. **Phase cancellation across trials (Induced vs. Evoked activity):**
   - Slow ERPs (e.g., a P300 wave at `t = 300 ms`) are *phase-locked* to stimulus onset—every trial peaks at roughly `+300 ms`.
   - High-frequency oscillations (`10 Hz` alpha or `83 Hz` gamma) are **not phase-locked**: at `t = 500 ms`, Trial 1 might be at a wave peak (`+4 uV`) while Trial 2 is at a wave trough (`-4 uV`).
   - A Morlet wavelet computes the **power envelope** $$|W(f, t)|^2$$, throwing away random phase shifts so Trial 1 and Trial 2 both register as *"high 83 Hz power at `T7`"*.
2. ** EEG's $$1/f$$ power law (Delta/Theta drowns out Gamma in raw $$\mu\text{V}$$):**
   - In raw microvolts, `1–4 Hz` delta waves have amplitudes of `~15–20 uV`, whereas `60–100 Hz` gamma oscillations have amplitudes of `~0.2–0.5 uV` (`~100×` smaller!).
   - In raw amplitude, a standard neural network's gradients are dominated by the huge slow waves unless it has frequency-selective temporal filters + normalization (`BatchNorm` / log-power). The Morlet step equalizes frequencies by computing log-power separately at each of the 50 frequencies.
3. **Time-domain baseline subtraction $$\neq$$ Power baseline subtraction:**
   - Subtracting the mean voltage over `[-1.0s, 0.0s]` only removes **0 Hz DC drift**. Because an oscillation wiggles equally above and below zero, its mean voltage during the baseline is already $$\approx 0\,\mu\text{V}$$ regardless of whether baseline alpha power was huge or tiny.
   - The paper's Morlet baseline subtracts **baseline log-power** ($$\log P(f, t) - \overline{\log P_{\text{base}}(f)}$$), which measures whether alpha/gamma power *changed* relative to fixation on that trial.

---

### 3. Can We Ignore It? How Our Two Architectures in `02_decode_localize.ipynb` Handle This

You **do not** need to compute 50-frequency Morlet wavelets in preprocessing (which would also blow up your data size by $$50\times$$ and violate `Objective 2: raw amplitude`), **provided the neural network has a temporal filter-bank stage before the spatial GradCAM layer**:

| Architecture in `02_decode_localize.ipynb` | Does ignoring Morlet hurt it? | Why? |
| :--- | :--- | :--- |
| **`FrameCNNGRU` (Arch B)**<br>*(2D Spatial CNN on each raw time frame $$\rightarrow$$ GRU)* | **Yes, significantly.** | Each `Conv2d` frame only sees a single millisecond snapshot $$(10 \times 11)$$ of raw signed voltage. A single time instant has no frequency information, cannot separate `83 Hz` gamma from `2 Hz` delta, and suffers from phase cancellation before the GRU ever sees the spatial embeddings. |
| **`TemporalSpatialCNN` (Arch A)**<br>*(1D Per-Electrode Temporal Conv Bank $$\rightarrow$$ Envelope Pooling $$\rightarrow$$ 2D Spatial CNN)* | **No — it learns a wavelet-like transform end-to-end from raw amplitude.** | Stage 1 applies a bank of 1D temporal filters (`Conv3d` with kernel `(K_t, 1, 1)`) independently to every electrode's raw voltage time series, followed by `BatchNorm` (which normalizes small-amplitude high frequencies to the same scale as large-amplitude low frequencies), rectification/squaring (`ELU`/`ReLU`), and temporal envelope pooling—**before** the `10 × 11` 2D spatial convolutions where GradCAM is computed. |

### Takeaway for Our Use Case
- **In `01_preprocess.ipynb`:** You can safely **skip the explicit Morlet transform** so your input remains true **raw time-domain amplitude** (satisfying Objective 2).
- **In `02_decode_localize.ipynb`:** This exact passage from the paper explains **why we designed `TemporalSpatialCNN` (Architecture A) to compete against `FrameCNNGRU` (Architecture B)**. In fact, in `TemporalSpatialCNN`, we can initialize or structure Stage 1's 1D temporal filters as a multi-scale temporal filter bank (spanning slow ERPs down to `83 Hz` gamma envelopes) + log-power/BatchNorm so the network gets the mathematical benefit of a wavelet transform **inside the model** while taking raw $$\mu\text{V}$$ amplitude as input and computing GradCAM on the 64 electrodes.

## Sources:

The justification for skipping an offline Morlet wavelet transform—**provided the neural network includes a 1D temporal convolution + nonlinearity + temporal pooling stage** (like our `TemporalSpatialCNN`)—comes from both signal-processing theory and the foundational EEG deep-learning literature:

---

### 1. Mathematical Equivalence: Wavelet Transform = 1D Conv $$\rightarrow$$ Nonlinearity $$\rightarrow$$ Temporal Pooling
- **Mallat, S. (2012).** *"Group Invariant Scattering."* **Communications on Pure and Applied Mathematics**, 65(10), 1331–1398. [DOI: 10.1002/cpa.21413](https://doi.org/10.1002/cpa.21413)
- **Mallat, S. (2016).** *"Understanding Deep Convolutional Networks."* **Philosophical Transactions of the Royal Society A**, 374(2065), 20150203. [DOI: 10.1098/rsta.2015.0203](https://doi.org/10.1098/rsta.2015.0203)
  - **Core proof:** A continuous wavelet power transform at frequency $$f$$ is defined as convolving raw signal $$x(t)$$ with a bandpass filter $$\psi_f(t)$$, taking the magnitude/modulus (rectification), and smoothing over time (local average pooling):
    $$P(f, t) = \text{AvgPool}_t\Big(\big|x(t) * \psi_f(t)\big|^2\Big)$$
  - Mallat proved that a **1D temporal convolution layer $$\rightarrow$$ pointwise nonlinearity (`ReLU` / `ELU` / squaring) $$\rightarrow$$ temporal average pooling** has the **exact same mathematical operator structure** as a wavelet modulus/power transform, except the filter bank $$\{\psi_k\}_{k=1}^K$$ is optimized for the task rather than fixed to 50 log-spaced Morlet wavelets.

---

### 2. Seminal EEG Deep Learning Papers Showing Raw Time-Domain CNNs Replace Wavelet / Band-Power Pipelines
- **Schirrmeister, R. T., Springenberg, J. T., Fiederer, L. D. J., Glasstetter, M., Eggensperger, K., Tangermann, M., Hutter, F., Burgard, W., & Ball, T. (2017).** *"Deep learning with convolutional neural networks for EEG decoding and visualization."* **Human Brain Mapping**, 38(11), 5391–5420. [DOI: 10.1002/hbm.23730](https://doi.org/10.1002/hbm.23730)
  - **What they showed:** Introduced `ShallowConvNet` and `DeepConvNet` operating directly on **raw time-domain EEG voltage** (no wavelet or Fourier preprocessing) and benchmarked them against traditional frequency-band pipelines (FBCSP).
  - **Key takeaway:** In `ShallowConvNet`, the first layers apply a **1D temporal convolution** per electrode (acting as learnable bandpass filters), followed by a **squaring nonlinearity ($$x^2$$)**, **temporal average pooling**, and a **$$\log(\cdot)$$ transform**—explicitly replicating the Morlet wavelet log-power pipeline *inside* the CNN end-to-end from raw voltage, while matching or outperforming hand-crafted frequency decompositions and enabling gradient-based scalp topomaps.

- **Lawhern, V. J., Solon, A. J., Waytowich, N. R., Gordon, S. M., Hung, C. P., & Lance, B. J. (2018).** *"EEGNet: a compact convolutional neural network for EEG-based brain–computer interfaces."* **Journal of Neural Engineering**, 15(5), 056013. [DOI: 10.1088/1741-2552/aace8c](https://doi.org/10.1088/1741-2552/aace8c)
  - **What they showed:** Evaluated a single compact CNN (`EEGNet`) on **raw time-domain EEG** across both **time-locked ERP tasks** (P300, ERN) and **non-phase-locked oscillatory tasks** (SMR alpha/beta oscillations).
  - **Key takeaway:** Showed that a 1D temporal convolution bank (`Conv + BatchNorm`) followed by spatial convolution + `ELU` + `AvgPool` on raw voltage has two advantages over an offline Morlet wavelet transform:
    1. It captures **both** phase-locked ERPs and phase-invariant oscillatory envelopes simultaneously (whereas taking wavelet power $$|W(f,t)|^2$$ offline discards ERP phase polarity).
    2. `BatchNorm` after the temporal filter bank automatically normalizes each learned frequency channel, compensating for EEG's $$1/f$$ amplitude drop-off without requiring a 50-frequency wavelet expansion.

- **Borra, D., Fantozzi, S., & Magosso, E. (2020).** *"Interpretable and lightweight convolutional neural network for EEG decoding: Application to movement execution and imagination."* **Neural Networks**, 129, 55–68. [DOI: 10.1016/j.neunet.2020.05.032](https://doi.org/10.1016/j.neunet.2020.05.032)
  - **What they showed:** Demonstrated that learnable 1D FIR/sinc temporal filters on raw EEG combined with spatial layers and **gradient-based attribution (Grad-CAM / saliency)** localize the same neurophysiologically valid sensorimotor scalp regions as traditional wavelet/ERSP analyses while using `~10–20×` fewer parameters.

---

### 3. The One Caveat These Papers Emphasize (Why Architecture Choice Matters)
Those citations **do not** say *"any neural network can ignore wavelets on raw EEG."* In fact, **Schirrmeister et al. (2017)** specifically warn that:
1. **A network MUST filter along time before pooling/mixing:** That is why **`TemporalSpatialCNN` (Architecture A)** in [02_decode_localize_plan.md](file:///Users/hetthakkar/Desktop/Research/Github/localize-ds006446/docs/02_decode_localize_plan.md#L50-L69) is backed by Lawhern et al. (2018) and Schirrmeister et al. (2017), whereas **`FrameCNNGRU` (Architecture B)** (which applies 2D spatial convolutions to single raw millisecond frames before any temporal filtering) lacks a temporal filter bank and therefore *will* struggle with high-frequency oscillatory features.
2. **Explicit log-power envelope pooling helps on small sample sizes:** On ~116 training trials per within-subject fold, adopting **Schirrmeister et al. (2017)'s log-variance/log-power temporal pooling** ($$\log(\text{AvgPool}_t(F_{\text{temp}}^2) + \epsilon)$$) inside `TemporalSpatialCNN` makes the first stage an exact differentiable analogue of Kinley et al.'s log-power Morlet step, while still taking **raw time-domain $$\mu\text{V}$$ amplitude** as the model input.