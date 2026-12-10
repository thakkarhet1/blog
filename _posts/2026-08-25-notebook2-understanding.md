---
layout: post
title: notebook2_understanding
date: '2026-08-25 22:09:42'
obsidian_sync: true
obsidian_source: Synaptic Learning/nalin/notebook2_understanding.md
---

# Understanding Notebook 2

*Companion doc to [`nalin_reference.md`](./nalin_reference.md) and [`notebook1_understanding.md`](./notebook1_understanding.md). This walks through `notebook-2.ipynb` ("Dynamic allocation of contrastive local credit — CHL-controller extension") section by section, in plain language plus the underlying math.*

## What the notebook is testing

Notebook 1 asked "does routing credit to active neurons help a *recurrent* network?" Notebook 2 asks the same allocation question in a completely different learning framework — **Contrastive Hebbian Learning (CHL)**, a free-energy-style algorithm where the network learns from the *difference between two settled states* rather than from backpropagated gradients.

The question, stated in the notebook's own words:

> If a network can generate a local credit candidate from the difference between a free phase and a target-clamped phase, does assigning a fixed amount of that credit to the most active postsynaptic neurons improve learning relative to an exactly matched random assignment?

Same shape of experiment as Notebook 1: build a controller that gives a fixed budget of "real" learning signal to the most active neurons, and see if it beats giving that identical budget to randomly chosen neurons.

---

## 1. The network: free phase vs. target phase

The model (`SymmetricEquilibriumNet`) is a small two-layer network (784 → hidden → 10, MNIST digits) with weights `W1` (input→hidden) and `W2` (hidden→output), settled iteratively rather than computed in one forward pass.

**Free phase** — the network settles toward its own prediction, with the output feeding back into the hidden layer through `W2ᵀ` (symmetric feedback, gain `γ`):

{% raw %}
```
h̃⁻ = σ(W1·x + γ·W2ᵀ·y⁻ + b1)     h⁻ ← (1−α)·h⁻ + α·h̃⁻   (damped update)
ỹ⁻ = σ(W2·h⁻ + b2)                y⁻ ← (1−α)·y⁻ + α·ỹ⁻
```
{% endraw %}

**Target phase** — the output is *clamped* to the (smoothed one-hot) correct label `t̄`, and only the hidden state is allowed to re-settle around that clamped answer:

{% raw %}
```
h⁺ ← (1−α)·h⁺ + α·σ(W1·x + γ·W2ᵀ·t̄ + b1)      y⁺ = t̄  (fixed)
```
{% endraw %}

The gap between what the network "would settle to on its own" (`h⁻`, `y⁻`) and "what it settles to when told the right answer" (`h⁺`, `y⁺`) is the raw material for learning — this is the CHL analogue of an error signal, but computed with no backprop at all.

*Caveat the notebook states directly:* because the feedback gain makes the forward and feedback directions unequal in magnitude, this is conservatively called a **CHL-like phase-difference model**, not a claim of an exact energy-gradient implementation.

---

## 2. The two learning-rule candidates

**Contrastive Hebbian (task-related) candidate** — literally the outer-product difference between the target-phase and free-phase activity:

{% raw %}
```
C1 = (1/B)·Σ_b [ h⁺_b·xᵀ_b − h⁻_b·xᵀ_b ]        (input→hidden)
C2 = (1/B)·Σ_b [ y⁺_b·(h⁺_b)ᵀ − y⁻_b·(h⁻_b)ᵀ ]   (hidden→output)
```
{% endraw %}

Bigger phase difference for a neuron → bigger task-related update suggestion for its incoming weights.

**Oja (local, label-free) candidate** — the same normalized Hebbian/decay rule as Notebook 1, but computed on free-phase activity only (never sees the label):

{% raw %}
```
O_j: = (1/B)·Σ_b y_bj·xᵀ_b − ( (1/B)·Σ_b y_bj² )·W_j:
```
{% endraw %}

Applied to `W1` using the pair `(x, h⁻)` and to `W2` using the pair `(h⁻, y⁻)`. Biases have no Oja analogue, so they only ever receive gated CHL updates.

Exactly like Notebook 1, **both candidates are computed densely for every row before any mask is applied** — the controller decides *which rule* updates each row, not whether computation happens at all.

---

## 3. The controller and the row-wise update

The activity score is just the batch-mean free-phase activity of each postsynaptic neuron:

{% raw %}
```
a_j = (1/B)·Σ_b z⁻_bj
```
{% endraw %}

(`z⁻` = `h⁻` for the hidden layer, `y⁻` for the output layer — always the *free*-phase activity, never the target-clamped one, so the controller never peeks at the label).

Exact top-k selection per layer: `k = round(ρ·N)`, gate `G_j = 1` iff `a_j` is among the top `k` scores, so `Σ G_j = k` exactly (ties broken deterministically by neuron index).

The row-wise update is the same "selected rows get the task-related rule, the rest get the stabilizing rule" structure as Notebook 1:

{% raw %}
```
ΔW_j: = η · [ G_j·C_j:  +  (1−G_j)·s_O·O_j: ]
```
{% endraw %}

`s_O` is a per-layer scalar that calibrates the Oja candidate's scale to match the CHL candidate's scale (`s_O = ‖C‖_F / ‖O‖_F`), computed once on the initial model and the first training batch, then frozen for the rest of training.

---

## 4. Why so many methods — what each one isolates

Same logic as Notebook 1: total credit budget and switching schedule are held fixed across the paired conditions, so any accuracy difference is about *which* neurons got the real signal, not *how much* signal existed.

| Method | What it is | Role |
|---|---|---|
| `activity_chl` | Top-k by free-phase activity get CHL; rest get Oja | The controller under test |
| `flux_random` | Same k, same per-step occupancy, same number of membership changes (switching flux) as `activity_chl` — but the identities are random | **Primary comparison partner** — the only method that's genuinely allocation-and-flux-matched to `activity_chl` |
| `activity_credit_null` | Replays `activity_chl`'s exact mask sequence, but the "selected" rows get **zero** instead of CHL | Isolates whether the *credit itself* helped, vs. just being protected from Oja |
| `all_chl` | Every row gets CHL, always | Tests whether dynamic allocation is even necessary — is credit-everywhere good enough? |
| `all_oja` | Every row gets Oja, always | Fully unsupervised floor — no task signal reaches any weight |
| `frozen_features` | `W1` never updates; only `W2` gets CHL | Tests whether a fixed random hidden representation is already sufficient |
| `gradient` | Conventional backprop (Adam) through the unrolled free-phase settling dynamics | Optimization ceiling/reference, not allocation-matched |

The notebook is explicit that **only `activity_chl` vs. `flux_random` is an equal-allocation primary comparison** — everything else answers a different mechanistic question and shouldn't be read as a matched alternative.

**The decisive logic laid out in the notebook** for what a "strong" result would require, all on independent seeds:
1. `activity_chl` beats `flux_random` at matched allocation and flux;
2. `activity_chl` beats `activity_credit_null` (the selected CHL updates actually help);
3. it beats `frozen_features` (better than a fixed random representation);
4. the effect survives multiple-testing correction and a protected final test; and
5. it generalizes beyond clean static MNIST.

If activity beats random but not frozen, the honest reading is only "activity finds less harmful locations." If `all_chl` wins outright, dynamic allocation wasn't needed. If the null matches activity, the credit itself isn't doing the work.

---

## 5. Protocol hygiene built into the notebook

Several things exist purely to prevent p-hacking / accidental peeking, mirroring Notebook 1's frozen-protocol discipline:

- **Protected MNIST split:** the official 60k training set is deterministically split 50k development / 10k validation (seed `20260721`), with SHA-256 hashes of the exact indices used saved to disk, so a later run can verify it used the same examples.
- **Oja-scale calibration** happens once on the *initial* model and *first batch only*, then is frozen — the notebook flags that a real confirmatory study should instead calibrate on separate seeds/splits.
- **Protected test lock:** `UNLOCK_TEST = False` by default; the official MNIST test set is never touched unless explicitly unlocked, and the notebook lists the required workflow order (inspect quick runs → calibrate → freeze protocol → validation-only confirmatory seeds → unlock test once).
- **Exact allocation/flux audit:** after training, the notebook asserts (not just plots) that `activity_chl` and `flux_random` had identical cumulative credit occupancy and identical cumulative switching flux, in every layer, at every step.
- **Deterministic corruption audit:** every trained model is also evaluated on blurred, occluded, and noise-corrupted validation images — a basic robustness check beyond clean-test accuracy.

---

## 6. The included run — what it actually showed

This notebook ships with `PROFILE = "medium"` (4,096 training examples, 64 hidden units, 12 epochs, **single seed = 0**) — a demonstration run, explicitly *not* a confirmatory experiment.

### Endpoint validation accuracy (1 seed)

| Method | Train accuracy | Val accuracy | Val loss |
|---|---|---|---|
| `gradient` | 97.9% | 93.5% | 0.245 |
| `all_chl` | 62.0% | 64.6% | 1.717 |
| `frozen_features` | 43.2% | 46.5% | 2.130 |
| **`flux_random`** | **26.2%** | **26.5%** | 2.260 |
| **`activity_chl`** | **14.2%** | **14.9%** | 2.286 |
| `all_oja` | 10.2% | 9.9% | 2.303 |
| `activity_credit_null` | 9.4% | 8.5% | 2.303 |

**This is the "quick test" referenced in the main reference doc's notebook intro** — and it's the striking result: the matched-random control (`flux_random`, 26.5%) clearly *beat* the activity controller (`activity_chl`, 14.9%), not the other way around.

### Paired contrasts (single seed, so no p-values — explicitly exploratory)

| Contrast | Δ accuracy |
|---|---|
| `activity_chl − flux_random` | **−11.5 pp** |
| `activity_chl − activity_credit_null` | +6.4 pp |
| `activity_chl − frozen_features` | −31.5 pp |
| `activity_chl − all_chl` | −49.7 pp |

The notebook's own automatic check reads these in order (random → null → frozen) and stops at the first failure. Since `activity_minus_random ≤ 0`, it immediately concludes:

> **"Automatic critical reading:** The quick run does not show an activity-allocation advantage over its matched random control."**

(The notebook explicitly flags that with only 1 seed there are no inferential p-values — this is a directional demonstration, not a statistical claim.)

### Corruption robustness (clean / blur / noise / occlusion)

`flux_random` also held up better than `activity_chl` across every corruption type tested (e.g. clean: 26.5% vs. 14.9%; occlusion: 21.5% vs. 18.3%) — `activity_chl` never caught up to its random-matched control at this profile/seed, and `activity_credit_null` sits at chance-ish accuracy throughout (~8.5%), showing that when selected rows get *zero* instead of CHL, performance collapses — the CHL signal itself clearly carries information; the controller just isn't picking its recipients well here.

---

## 7. Reading these numbers correctly

Two things to keep in mind before treating this as "the controller failed":

1. **It's one seed, one profile, PROFILE="medium"**, not the frozen/independent-seed confirmatory protocol the notebook describes as required (Section 14). The notebook is explicit that this becomes real evidence only after the protocol is frozen and repeated on independent seeds without looking at the protected test set — that hasn't happened here.
2. **The protected test set is still locked** (`UNLOCK_TEST = False`) — all numbers above are on the validation split only, exactly as intended at this stage.

So the honest reading of this run is: *in this one demonstration, giving CHL credit to the most active neurons did not outperform giving the identical budget to random neurons — if anything it did notably worse* — which is a real, if preliminary, data point against the "active neurons deserve credit" hypothesis in the CHL setting, consistent with what Notebook 1 found for the delayed-evidence memory task.

---

## 8. One-paragraph summary (matches the notebook's own closing cell)

We built a network that first makes its own prediction and then observes how its internal state would change if the correct answer were imposed. That difference produces a local learning suggestion. Our controller gives this task-related suggestion to exactly half of the neurons, chosen from their current activity, while the remaining neurons use Oja's local stabilizing rule. The decisive comparison gives the same amount of task-related learning and exactly the same amount of switching to randomly chosen neurons — so any difference is about **where** credit was allocated, not how much was available. The notebook also tests whether the selected credit itself matters, whether using credit everywhere is better, and whether a fixed representation is already sufficient. **The included quick run is a functionality demonstration; it becomes evidence only after the protocol is frozen and repeated on independent seeds without looking at the protected test set.**
