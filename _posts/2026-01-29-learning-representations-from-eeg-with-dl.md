---
layout: post
title: Learning Representations from EEG with DL
date: '2026-01-29 16:46:48'
obsidian_sync: true
obsidian_source: Source Localization/Learning representations from EEG with DL.md
tags:
- eeg
- deep-learning
- representation-learning
---

### Abstract

Find representations invariant to inter and intra-subject differences, and noise: through converting multi-channel time series to multi-spectral topology-preserving spatial images, and then using a deep CNN to learn representations.

Preserving EEG data within time, space and frequency.

Inter and Intra-subject representations issues

![]({{ '/assets/obsidian/screenshot-2026-01-29-at-5-55-52-pm.png' | relative_url }})
### Introduction:

CNNs are good at extracting representations that are immune to partial translation and deformation of input patterns(How?). 
RNNs good for dynamics in temporal sequences- time-series data(Linear transformers?)

Restricted Boltzman Machine layers for deep belief network works better than other classifiers.

Common mental states that can be detected include:

- **Emotional states**: happiness, stress, anxiety, frustration
- **Cognitive states**: attention level, mental workload, drowsiness, fatigue
- **Neurological states**: sleep stages, seizure activity, meditation depth

EEG is particularly useful for mental state recognition because:


**Strengths:**

- High temporal resolution (millisecond-level precision)
- Can detect various frequency bands (delta, theta, alpha, beta, gamma) associated with different mental states(signal processing)

**Common Applications:**

- Detecting drowsiness in drivers
- Monitoring attention and engagement in learning environments
- Brain-computer interfaces
- Clinical diagnosis (epilepsy, sleep disorders)
- Meditation and neurofeedback training
- Gaming and entertainment applications

**Limitations:**

- Lower spatial resolution compared to fMRI
- Susceptible to noise from muscle movements, eye blinks
- Individual variability requires calibration
- Detecting deep brain structures is difficult

## Power Features in EEG

**Power features** refer to the amount of electrical energy (power) present in different frequency bands of the EEG signal. They quantify "how much activity" is happening at specific frequencies.

### How They're Extracted

1. **FFT (Fast Fourier Transform)** converts the time-domain EEG signal into the frequency domain
2. This reveals which frequencies are present and their amplitudes
3. **Power** is calculated as the squared magnitude of these frequency components
4. The result shows the energy distribution across the frequency spectrum

### Why Power Features Matter

Different mental states produce characteristic patterns of power in specific frequency bands:

- **Delta (0.5-4 Hz)**: Deep sleep, unconsciousness
- **Theta (4-8 Hz)**: Drowsiness, meditation, memory processing
- **Alpha (8-13 Hz)**: Relaxed wakefulness, closed eyes
- **Beta (13-30 Hz)**: Active thinking, focus, alertness
- **Gamma (30-100 Hz)**: High-level cognitive processing

### In Your Context

When you apply FFT to the complete trial duration and get a "3-channel image," you're likely:

- Processing 3 EEG electrodes/channels separately
- Computing the power spectrum for each channel
- Creating a visual representation where each channel's power across frequencies forms one dimension of your image

This single representation captures the overall frequency content of the entire trial, making it suitable for classification of the mental state during that trial.

## Related
[ERD-ERS]({% post_url 2026-02-13-erd-ers %})  Mu Rhythm  [Beta Waves]({% post_url 2026-02-12-beta-waves-13-30hz %})  Brain activation patterns
