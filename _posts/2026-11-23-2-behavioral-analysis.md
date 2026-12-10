---
layout: post
title: 2 Behavioral analysis
date: '2026-11-23 15:27:41'
obsidian_sync: true
obsidian_source: Source Localization/2 Behavioral analysis.md
---

We've exclude. Why?

Section **2.6.1 can be completely ignored** for our project. Here is what it is doing in the paper and why we don't need it:

---

### 1. What Section 2.6.1 Actually Is (Purely Behavioral Economics, No EEG)
In the experiment, every trial offered a choice between **\$50 immediately ($$v_I = 50$$)** and a larger **delayed reward ($v_D \in [\$50, \$100]$$)** at a delay of **$$t$ days**.
- On **uncued trials**, the authors fit a behavioral curve $$\delta(t; p) \in [0, 1]$$ to each participant's button presses (`imm` vs. `del`) to estimate how steeply that person discounts future money.
- The sole output of Section 2.6.1 is a behavioral number for each trial called **Subjective Value**:
  $$SV = v_D \cdot \delta(t; p)$$
  *(For example: "\$80 in 180 days feels like \$55 today to Participant 1.")*

---

### 2. Why the Paper Needed It vs. Why We Don't
Kinley et al. ran **two completely separate EEG analyses** in their paper:

| Paper Analysis | Target Variable | Uses Section 2.6.1 ($$\delta(t; p)$$)? | In Our Project? |
| :--- | :--- | :--- | :--- |
| **Analysis 1: Valuation on Uncued Trials** *(Paper §3.2.1, LV 1)* | **Subjective Value ($$SV = v_D \delta(t; p)$$)** of the money on uncued trials (localized to left central `C5`). | **Yes** — $$SV$$ cannot be computed without fitting $$\delta(t; p)$$ from Eq. 3. | **No** — our objective is not money valuation. |
| **Analysis 2: Episodic Future Cuing & Vividness** *(Paper §3.2.2, LV 2b & LV 2c)* | **1. `is_cued` (`0` vs. `1`)**<br>**2. `viv` (`1–4` imagination strength)**<br>(localized to `AF3`, `O1`, `T7`, `P3`). | **No** — uses the raw `is_cued` and `viv` columns directly from `events.tsv`. | **Yes — this is 100% of our `Setup Two` multi-task model.** |

---

### 3. Summary
- Because our multi-task network in [02_decode_localize_plan.md](file:///Users/hetthakkar/Desktop/Research/Github/localize-ds006446/docs/02_decode_localize_plan.md#L7-L11) predicts **Head 1: `is_cued` (Cued vs. Uncued)** and **Head 2: `viv` (Imagination Vividness `1–4`)**, neither target depends on the discount function $$\delta(t; p)$$ or Equation 3.
- In fact, Section 2.6.1 is also the *only* reason the paper had to throw away `choice == "na"` trials (because you can't fit $$P(I)$$ in Eq. 3 when a participant skipped the money choice, even though they already saw the EFT cue and rated vividness `1–4`).
- *(Note: We still saved `val` ($$v_D$$), `delay_days` ($$t$$), and `choice` in every `sub-PXX_preprocessed.npz` file in [01_preprocess.ipynb](file:///Users/hetthakkar/Desktop/Research/Github/localize-ds006446/01_preprocess.ipynb#L835-L837) as metadata, so nothing is lost if you ever want them later.)*