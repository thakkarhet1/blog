---
layout: post
title: notebook1_understanding
date: '2026-08-25 22:05:43'
obsidian_sync: true
obsidian_source: Synaptic Learning/nalin/notebook1_understanding.md
---

# Understanding Notebook 1

*Companion doc to [`nalin_reference.md`](./nalin_reference.md). This walks through `notebook-1.ipynb` ("Activity-dependent allocation of local credit in RNNs and snnTorch LIF networks") section by section, in plain language plus the underlying math.*

## What the notebook is testing

The core hypothesis: **can ongoing neuron activity decide *where* a fixed budget of local learning updates gets used in a recurrent network** — and does that decision actually help?

The notebook builds one 64-neuron recurrent network in two physical forms (a standard rate RNN and a spiking LIF-SNN), runs the same activity-based controller on both, and checks whether routing credit to "currently more active" neurons beats routing it randomly, freezing it, or giving it to everyone.

> **Final study decision (stated up front in the notebook):** *"We can't say it's a general controller."* Activity routing found less harmful update locations on Sequential MNIST, but it did not beat frozen recurrence, did not generalize to the delayed-evidence memory task, and the strongest SNN mixed-update result failed the prespecified firing-health screen.

---

## 1. The two sequence tasks

### Delayed evidence

A binary cue is shown for `T_e` steps, then a **blank delay** of `T_d` steps, then a **blank decision window** of `T_y` steps. The network only sees noise/zeros during the delay and decision windows, so it must *internally store* the cue and retrieve it later — it can't just read the answer off the current input.

- Loss/accuracy are only evaluated during the final decision window (`T_e + T_d < t <= T_e + T_d + T_y`).
- This is a genuine working-memory test: the answer is never visible when it's needed.

### Sequential MNIST

Each 28×28 digit image is fed in **one row at a time** (28 recurrent steps, each a 28-dim vector). It's a standard temporal benchmark for recurrent memory/sequence processing — not meant to be a biologically realistic vision model, just a harder, longer-horizon classification task than the delayed-evidence toy task.

---

## 2. The two architectures

Both share the same fixed input matrix `W_in`, a learned recurrent matrix `W`, a learned readout `W_out`, and a fixed random feedback matrix `B` (used for the local learning signal, not backprop).

|                                    | Rate RNN                                                                                                | snnTorch LIF-SNN                                                                              |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| State update                       | `a_t = g_in·W_in·x_t + W·h_{t-1}`, `h_t = tanh(a_t)`                                                    | Synaptic current `I_t = g_in·W_in·x_t + W·z_{t-1}`, then standard LIF membrane/spike dynamics |
| "Activity" fed to controller       | `r_j(t) = h_j(t)` (continuous magnitude)                                                                | `r_j(t) = z_j(t) ∈ {0,1}` (did it spike?)                                                     |
| Derivative used for local learning | `φ'_j(t) = 1 − h_j(t)²` (exact tanh derivative)                                                         | Fast-sigmoid **surrogate** derivative around threshold `ϑ` (spikes aren't differentiable)     |
| Readout                            | Same for both: leaky-integrated `y_t = λ_y·y_{t-1} + W_out·o_t`, where `o_t = h_t` (RNN) or `z_t` (SNN) |                                                                                               |

This is the same "different raw activity, same relative-score question" point made in the main reference doc — here you can see exactly where that shows up in the equations.

---

## 3. The activity controller, mechanically

At each time step, the controller keeps a **fast** and a **slow** exponential trace of each neuron's activity:

- `s_j(t) = α_s·s_j(t-1) + (1−α_s)·r̄_j(t)` — short-term trace
- `ℓ_j(t) = α_ℓ·ℓ_j(t-1) + (1−α_ℓ)·r̄_j(t)` — long-term trace
- decay factors: `α_s = e^(-1/τ_s)`, `α_ℓ = e^(-1/τ_ℓ)` (short vs. long time constants)

The **relative-activity score** is short divided by long:

{% raw %}
```
q_j(t) = (s_j(t) + ε) / (ℓ_j(t) + ε)
```
{% endraw %}

<mark style="background: #ADCCFFA6;">This is *not* a raw firing threshold — it's "am I currently more active than my own recent background?", exactly as described in the reference doc.</mark>

A small **persistence bonus** discourages a neuron from flickering in and out of the selected group every step:

{% raw %}
```
q̃_j(t) = q_j(t) + ρ_p · sd(q_t) · G_j(t-1)
```
{% endraw %}

<mark style="background: #ADCCFFA6;">Then it's an **exact top-k selection**: for N=64 neurons and credit fraction f=0.5, exactly k=32 neurons are chosen every step</mark> —

{% raw %}
```
G_j(t) = 1 if j ∈ TopK(q̃(t), 32) else 0
```
{% endraw %}

so `Σ G_j(t) = 32` always. <mark style="background: #ADCCFFA6;">Crucially, the gate is **per postsynaptic neuron**, not per synapse — if neuron `j` is selected, *all* of its incoming recurrent synapses get local credit; if not, *all* of them get the Oja update instead (`M_ji(t) = G_j(t)`).</mark>

*(The demo cell in the notebook — synthetic activity bursts on a 12-neuron toy — visualizes exactly this: the gate always keeps exactly half the neurons "red" (credit) and half "blue" (Oja) at every step.)*

---

## 4. The two learning rules being routed between

**Local credit (e-prop-style):** built from an eligibility trace of presynaptic × postsynaptic-derivative activity, filtered again, then multiplied by a feedback-projected error signal:

- eligibility: `ε_ji(t) = λ_e·ε_ji(t-1) + φ'_j(t)·p_i(t)`
- filtered eligibility: `e_ji(t) = λ_y·e_ji(t-1) + ε_ji(t)`
- learning signal: `L_j(t) = Σ_c B_jc·δ_c(t)` (fixed random feedback, not true backprop)
- credit candidate: `ΔC_ji(t) = −η_C·L_j(t)·e_ji(t)`

**Oja (unsupervised, stabilizing):** a filtered, weight-decaying Hebbian rule applied to the *other* half of the neurons:

{% raw %}
```
ΔO_ji(t) = (η_O/T)·ō_j(t)·[p̄_i(t) − ō_j(t)·W_ji] − (η_O·λ_W/T)·W_ji
```
{% endraw %}

The combined per-batch weight update just mixes the two candidates through the mask, then clips the whole thing by Frobenius norm so no single update is too large:

{% raw %}
```
ΔW = Σ_t [ M(t)⊙c_C·ΔC(t) + (1−M(t))⊙ΔO(t) ]
```
{% endraw %}

<mark style="background: #D2B3FFA6;">**Important caveat the notebook flags explicitly:** both dense candidates (credit *and* Oja) are computed for *every* synapse before the mask is applied. So this demonstrates *selective allocation of which rule updates which neuron*, not actual sparse computation or energy savings — the controller decides "what to learn," not "how much to compute."</mark>

---

## 5. Why so many control conditions are needed

The notebook's central methodological point: "50% of neurons get credit" isn't a fair comparison by itself, because *which* 50% and *how often the selection changes* could matter independently. So every condition below gets **exactly the same total credit budget and the same switching schedule**, and only *which neurons* differs:

| Condition | What it isolates |
|---|---|
| **Activity** | Real top-k neuron identities, real (activity-driven) flux schedule |
| **Exact-flux random** | Random identities, but replays the *exact same number of switches per step* as the paired activity run |
| **Exact-mask credit-null** | Replays the activity mask exactly, but selected neurons get **zero** instead of credit — isolates "does credit itself help" from "does protection from Oja help" |
| **Frozen recurrence** | No recurrent update at all (readout still trains) — the no-learning floor |
| **All credit** | Every neuron gets local credit, all the time — not a matched-budget comparison, but tests whether the signal helps at all |
| **BPTT** | Full backprop-through-time — the optimization ceiling/gold standard |

So: **Activity vs. Exact-flux random** is the decisive test of the paper's actual hypothesis (does *where* you route credit matter, given identical budget and switching)? Everything else is a sanity check around it.

---

## 6. Demo run vs. the real study — don't conflate them

The notebook contains **two very different result sets**, and it's easy to mix them up:

1. **The "compact demo"** (Section 7 of the notebook): 2 epochs, 1 seed, small synthetic delayed-evidence data, just to show the pipeline runs end-to-end. Its numbers (RNN ≈ 64%, SNN ≈ 59% for every mixed method, identical across activity/random/null) are **not evidence** — they're a functionality check, and the notebook says so directly. This is the same table quoted in the main reference doc's Notebook 1 discussion.
2. **The real confirmatory study** (Section 9 onward): loads pre-computed results from **280 actual training runs** (seeds 10–19, 4 task×architecture combinations × conditions), preceded by 12 calibration runs and 120 pilot runs, with a hashed/frozen protocol and a protected test set opened only after all runs completed.

**The real results are what actually support the conclusions** — the compact demo is just there so the notebook executes quickly without needing the full run.

---

## 7. What the real 280-run study found

Integrity audit: 280/280 runs present, exact 50% allocation confirmed, exact flux/mask replay confirmed, protected-test policy followed, all metrics finite — but **SNN firing health failed**, so the overall audit is **not a clean GO**.

Primary comparison (Activity vs. exact-flux random), Holm-corrected across seeds:

| Task | Architecture | Mean Δ (activity − random) | Significant (p<0.05)? |
|---|---|---|---|
| Delayed evidence | RNN | −0.07 pp | No |
| Delayed evidence | SNN | −0.35 pp | No |
| Sequential MNIST | RNN | **+19.11 pp** | **Yes** |
| Sequential MNIST | SNN | **+44.32 pp** | **Yes** |

But activity vs. **frozen recurrence** tells a different story:

| Task | Architecture | Mean Δ (activity − frozen) | Significant? |
|---|---|---|---|
| Sequential MNIST | RNN | −20.9 pp | not supported |
| Sequential MNIST | SNN | −4.6 pp | not supported |

And activity vs. its own **exact-mask credit-null** control was only significant for Sequential-MNIST SNN (+27.0 pp) — everywhere else, having credit at all didn't significantly beat replaying the same mask with zero credit.

### Interpretation, condition by condition

1. **Delayed evidence:** activity did **not** beat exact-flux random in either architecture, and was ~19.7 pp *below* frozen recurrence in the RNN. The controller did not generalize to a task that explicitly required memory.
2. **Sequential MNIST, RNN:** activity beat random by ~19.1 pp, but was still ~20.9 pp below simply freezing the recurrent weights, and didn't significantly beat its own credit-null control. Reading: activity found *less harmful* places to update, not a *solution* to credit assignment.
3. **Sequential MNIST, SNN:** activity beat both random and its null replay — but mixed SNN conditions blew through the prespecified firing-rate and saturation limits (unhealthy over-firing), so this result fails the health screen and can't be trusted at face value.
4. **All-credit:** stable and useful on Sequential MNIST (shows the local-credit signal *can* carry task information) — but that's giving credit to *everyone*, so it says nothing about whether the *controller's choice* of who gets it was good.

**Overall verdict repeated at the end of the notebook:** *"The tested activity controller is not a successful general recurrent credit-assignment mechanism."* It's an informative experimental mechanism — not a validated general learning strategy.

---

## 8. One-paragraph summary (matches the notebook's own closing cell)

We compared the same 64-neuron recurrent network in two forms: a continuous tanh RNN and a spiking snnTorch LIF network. At each time step, a controller compared each neuron's recent activity with its longer-term activity and selected exactly half the neurons; all incoming recurrent synapses of selected neurons received eligibility-based local credit, the other half received a small Oja update. Compared against random masks with the same switching schedule, exact-mask no-credit controls, frozen recurrence, all-credit learning, and BPTT: activity routing clearly found better locations than random on Sequential MNIST, but it did not beat leaving the recurrent weights frozen, failed on delayed memory, and pushed the mixed SNN into unhealthy high firing. **The current controller is an informative experimental mechanism, not a validated general learning solution.**
