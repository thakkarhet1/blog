---
layout: post
title: nalin_reference
date: '2026-08-25 22:12:13'
obsidian_sync: true
obsidian_source: Synaptic Learning/nalin/nalin_reference.md
---

# Nalin Reference Notes

*Companion docs: [`notebook1_understanding.md`](./notebook1_understanding.md) (RNN/SNN activity controller, full math + real 280-run results) and [`notebook2_understanding.md`](./notebook2_understanding.md) (CHL-controller extension, full math + real quick-run results).*

## Project Overview: Oja Learning + e-Prop Spiking Neural Network for Bio-Inspired Learning

This project investigates a biologically inspired learning framework that combines unsupervised Hebbian learning (Oja's rule) with supervised e-propagation (e-prop) in a recurrent Spiking Neural Network (SNN). The goal is to explore alternative learning mechanisms beyond traditional backpropagation and study more biologically plausible approaches for NeuroAI and neuromorphic computing.

A recurrent SNN based on Leaky Integrate-and-Fire (LIF) neurons was implemented, including membrane potential dynamics, spike generation, reset mechanisms, and surrogate gradient approximations. The model adopts a two-stage learning strategy:

**1. Unsupervised feature learning with Oja's rule**
- Implemented local synaptic plasticity for input weight adaptation.
- Enabled neurons to extract latent representations from visual inputs without labels.
- Used Poisson spike encoding to transform static MNIST images into temporal spike sequences.

**2. Supervised learning with e-propagation (e-prop)**
- Implemented eligibility trace-based learning for recurrent neural connections.
- Replaced full Backpropagation Through Time (BPTT) with local learning signals.
- Updated input and recurrent weights using biologically motivated three-factor learning rules.

The project includes analysis and visualization of:
- Oja-learned receptive fields
- LIF membrane potential dynamics
- spike raster activity
- training performance
- classification predictions

This work explores the intersection of computational neuroscience and artificial intelligence, focusing on biologically plausible learning algorithms, local credit assignment, and efficient neural computation for future NeuroAI systems.

---

## Overview: Activity-Dependent Top-K Controller

We use an activity-dependent top-k controller. It watches every hidden neuron during the sequence and keeps two memories of its activity: a short-term memory and a longer-term background memory. It then asks whether each neuron has recently become more active than usual.

Neurons are ranked by this relative activity score, and exactly half of them receive task-related eligibility (e-prop-style) credit updates. The other half receive local Oja learning. We use a fixed 50% allocation instead of a simple firing threshold so the controller always uses the same total learning budget.

Our matched-random control uses exactly the same amount of credit and repeats the same switching frequency, but assigns credit to random neurons. Therefore, the main difference between the two conditions is *which* neurons are selected.

This same controller principle is what both notebooks below test — Notebook 1 in a recurrent RNN/SNN setting, Notebook 2 in a Contrastive Hebbian Learning (CHL) setting.

### Measuring activity across model types

- **RNN:** activity is measured using the magnitude of each neuron's hidden-state value.
- **SNN:** activity is measured using whether and how often each LIF neuron spikes.

These raw values are different, so we can't say that an RNN activation is physically equal to an SNN spike. Instead, both are converted into the same relative score: recent activity divided by longer-term activity. The controller therefore asks the same general question in both models: *"Is this neuron more active than its own recent background?"* — and then selects the top 50%.

### Why the comparison is fair

Both networks:
- receive the same sequential data
- have the same hidden-network size
- use the same output structure
- use the same credit budget
- are tested with the same methods and seeds

The input weights are frozen in both models, and the controller acts on the recurrent connections in both.

**What still differs:** neuron dynamics remain different — the RNN uses continuous tanh states, while the SNN uses discrete spikes and membrane potential. Their eligibility equations are also slightly different.

**Conclusion:** we are testing whether the controller *principle* transfers between two kinds of recurrent networks, not that the two networks are biologically or mathematically identical.

### In very simple terms

| Question            | RNN                                        | SNN                              |
| ------------------- | ------------------------------------------ | -------------------------------- |
| What is "activity"? | How large is my current hidden activation? | How much am I currently spiking? |
| Controller question | Am I more active now than I normally was?  | (same)                           |
| High-ranked 50%     | receive task-related credit                | (same)                           |
| Remaining 50%       | receive local Oja learning                 | (same)                           |

The central idea is that the controller logic is shared, while the neural dynamics underneath it are different. This is why success in both models would support a more general learning-allocation principle.

---

## Introduction to Notebooks

The first two notebooks explore the idea that "active neurons learn better," but they do it in completely different ways:

- **Notebook 1** builds a brain-like network where activation automatically drives learning through spike timing — active neurons naturally strengthen their connections, and the network learns to recognize digits.
- **Notebook 2** tests whether this idea is actually a *smart strategy*. It builds a network where a controller deliberately chooses which neurons get the best learning signal. If the controller picks the most active neurons and this beats picking random neurons, it proves that "active neurons learn better" isn't just a fact — it's a useful strategy worth actively using.

In the quick test (Notebook 2), the random strategy actually won, suggesting that active selection might not always be the best approach. :)

---

## Notebook 1: Activity-Dependent Allocation of Local Credit in RNNs and snnTorch LIF Networks

*(Notebook file located in the project folder. See [`notebook1_understanding.md`](./notebook1_understanding.md) for the full section-by-section walkthrough with the underlying math.)*

We compared the same 64-neuron recurrent network in two forms: a continuous tanh RNN and a spiking snnTorch LIF network, on two tasks — a **delayed-evidence memory task** and **Sequential MNIST**. At each time step, a controller compared each neuron's recent activity with its longer-term activity and selected exactly half the neurons. All incoming recurrent synapses of selected neurons received eligibility-based local credit; the other half received a small Oja update.

We compared this against:
- random masks with exactly the same switching schedule (flux-matched random)
- exact-mask no-credit controls (same mask, no credit)
- frozen recurrence
- all-credit learning
- BPTT

### Illustrative demonstration run

The table below is a compact, single-seed demonstration run on the delayed-evidence memory task (not the confirmatory study — see below) — a quick sanity check that the pipeline runs end-to-end for both architectures:

| Architecture | Activity controller | Flux-matched random | Same-mask null | Frozen recurrence | All credit | BPTT |
|---|---|---|---|---|---|---|
| Rate RNN | 58.01% | 58.01% | 58.01% | 59.38% | 59.96% | 79.49% |
| LIF-SNN | 64.06% | 64.06% | 63.87% | 63.28% | 62.70% | 78.52% |

**Plain-language read of this run:** the spiking network (LIF-SNN) landed higher than the regular network (Rate RNN) — about 64% vs. 58%. The "active neuron" strategy performed exactly the same as random or no-credit-at-all. Giving credit to everyone didn't help either — it actually made the SNN worse (62.70%) than the activity strategy (64.06%). BPTT beat everything at ~79%. In short: at this demo scale, *where* the learning signal went didn't matter much, and more learning wasn't automatically better.

### The real evidence: 280-run confirmatory study

The notebook's actual evidence comes from a frozen, hashed protocol run across **280 confirmatory training runs** (10 seeds × 4 task/architecture combinations × conditions), with a protected test set opened only after all runs completed. Headline results (Activity vs. exact-flux random, Holm-corrected):

| Task | Architecture | Mean Δ (activity − random) | Significant? |
|---|---|---|---|
| Delayed evidence | RNN | −0.07 pp | No |
| Delayed evidence | SNN | −0.35 pp | No |
| Sequential MNIST | RNN | **+19.11 pp** | **Yes** |
| Sequential MNIST | SNN | **+44.32 pp** | **Yes** |

But activity never beat simply **freezing the recurrent weights** (−20.9 pp on RNN/MNIST, −4.6 pp on SNN/MNIST), and the strongest SNN result failed the prespecified firing-health screen (unhealthy over-firing).

**Finding:** activity routing clearly found better locations than random on Sequential MNIST, but it did not beat leaving the recurrent weights frozen, failed on the delayed-evidence memory task, and pushed the mixed SNN into unhealthy high firing. Thus the current controller is an informative experimental mechanism, not a validated general learning solution.

---

## Notebook 2: Dynamic Allocation of Contrastive Local Credit (CHL-Controller Extension)

*(See [`notebook2_understanding.md`](./notebook2_understanding.md) for the full section-by-section walkthrough with the underlying math.)*

We built a network that first makes its own prediction (the **free phase**) and then observes how its internal state would change if the correct answer were imposed (the **target phase**). That difference produces a local learning suggestion — a Contrastive Hebbian Learning (CHL) credit signal, computed with no backpropagation. The task is standard MNIST digit classification.

Our controller gives this task-related suggestion to exactly half of the neurons, chosen from their current free-phase activity, while the remaining neurons use Oja's local stabilizing rule. The decisive comparison gives the same amount of task-related learning and exactly the same amount of switching to randomly chosen neurons (`flux_random`) — so any difference is about *where* credit was allocated, not *how much* was available.

The notebook also tests:
- `activity_credit_null` — whether the selected credit itself matters (same mask, zero credit)
- `all_chl` / `all_oja` — whether using one rule everywhere is already good enough
- `frozen_features` — whether a fixed, untrained representation is already sufficient
- `gradient` — a conventional backprop reference

> The included quick run is a functionality demonstration; it becomes evidence only after the protocol is frozen and repeated on independent seeds without looking at the protected test set.

### Quick-run results (single seed, PROFILE="medium")

| Method                 | Train accuracy | Val accuracy |
| ---------------------- | -------------- | ------------ |
| `gradient`             | 97.9%          | 93.5%        |
| `all_chl`              | 62.0%          | 64.6%        |
| `frozen_features`      | 43.2%          | 46.5%        |
| **`flux_random`**      | **26.2%**      | **26.5%**    |
| **`activity_chl`**     | **14.2%**      | **14.9%**    |
| `all_oja`              | 10.2%          | 9.9%         |
| `activity_credit_null` | 9.4%           | 8.5%         |
|                        |                |              |

### Plain-language summary

The main experiment tested whether it's smarter to give the best CHL learning signal to the most active neurons (`activity_chl`) or to randomly selected neurons matched on budget and switching rate (`flux_random`). Surprisingly, the "active neuron" strategy did **not** win — the matched-random control clearly beat it (26.5% vs. 14.9% validation accuracy). Giving credit to everyone (`all_chl`) did best among the CHL variants (64.6%), and freezing the input weights entirely still beat the activity controller (46.5%). The credit-null control dropped to near-chance (8.5%), showing the CHL signal itself does carry real information — the controller just isn't choosing good recipients for it here. The notebook's own automatic verdict: *"The quick run does not show an activity-allocation advantage over its matched random control."*

**In a nutshell:** across both notebooks, the "active neurons deserve the learning signal" strategy has not yet shown a clear, validated advantage over a matched-random baseline — random selection matched or beat it in the delayed-evidence task and in the CHL/MNIST demo, and only won cleanly (over random) on Sequential MNIST, where it still lost to simply freezing the weights. The results so far suggest that, at least for these tasks, brain-like local learning rules (STDP, CHL, Oja) remain far behind standard AI methods like BPTT/gradient descent, and *where* you route a fixed learning budget matters much less than the notebooks' initial hypothesis expected.
