---
layout: post
title: Cascade and Parallel CRNN on EEG-based Intention Recognition for BCI
date: '2026-01-31 22:16:16'
obsidian_sync: true
obsidian_source: Source Localization/Cascade and Parallel CRNN on EEG-based Intention
  Recognition for BCI.md
tags:
- eeg
- bci
- deep-learning
---

<div class="callout callout-abstract" markdown="1">
<p class="callout-title">Problem Statement</p>

Looking at this chunk of EEG data, what is the subject imagining right now?

</div>

<div class="callout callout-info" markdown="1">
<p class="callout-title">Experimental Dataset</p>

 https://www.physionet.org/content/eegmmidb/1.0.0/

</div>

| Run | Task     | Type                        | T1 =       | T2 =       |
| --- | -------- | --------------------------- | ---------- | ---------- |
| R01 | Baseline | Eyes open                   | —          | —          |
| R02 | Baseline | Eyes closed                 | —          | —          |
| R03 | Task 1   | **Real** left/right fist    | Left fist  | Right fist |
| R04 | Task 2   | **Imagery** left/right fist | Left fist  | Right fist |
| R05 | Task 3   | **Real** both fists/feet    | Both fists | Both feet  |
| R06 | Task 4   | **Imagery** both fists/feet | Both fists | Both feet  |
| R07 | Task 1   | **Real** left/right fist    | Left fist  | Right fist |
| R08 | Task 2   | **Imagery** left/right fist | Left fist  | Right fist |
| R09 | Task 3   | **Real** both fists/feet    | Both fists | Both feet  |
| R10 | Task 4   | **Imagery** both fists/feet | Both fists | Both feet  |
| R11 | Task 1   | **Real** left/right fist    | Left fist  | Right fist |
| R12 | Task 2   | **Imagery** left/right fist | Left fist  | Right fist |
| R13 | Task 3   | **Real** both fists/feet    | Both fists | Both feet  |
| R14 | Task 4   | **Imagery** both fists/feet | Both fists | Both feet  |

Authors explore **imagery runs only**:

- **R04, R08, R12** — imagined left fist / right fist
- **R06, R10, R14** — imagined both fists / both feet
- **R02** — eyes-closed baseline (if including rest as a class)

We work with imagery runs only because BCI systems focus on predicting muscle movement based by thought itself.

---

EEG data has a lot of noise and is varied from experiment to experiment; previously people used to do manual feature extraction which is meh. So, we try to extract spatio-temporal features with deep learning. All the while trying to achieve good generalization in cross-subject and multi-class situations for data that is OOD.

---

*(embedded: Screenshot 2026-03-01 at 6.36.13 PM)*
*(embedded: Screenshot 2026-03-01 at 6.37.32 PM)*

---

<div class="callout callout-info" markdown="1">
<p class="callout-title">Model Selection</p>


</div>
`segment=True` always, `convert=True` for everything except pure RNN, `parallel=True` only for the parallel model.

### Questions:

- What is the OOD testing dataset used in the paper? Can it be found?
- What if I were to add the rest class R02 instead of filtering it out?
- How do different window sizes affect the accuracy of it all?

Journal Indexed by:

Scopus
WebofScience

Quartiles(Impact Score):
Q1
Q2

h-index

## Related
[ERD-ERS]({% post_url 2026-02-13-erd-ers %})  Mu Rhythm  [Beta Waves]({% post_url 2026-02-12-beta-waves-13-30hz %})  C3-C4-Cz  Brain activation patterns  [Segmentation calculation]({% post_url 2026-03-01-segmentation-calculation %})
