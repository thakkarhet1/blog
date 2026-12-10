---
layout: post
title: Optimizer
date: '2025-11-28 20:46:58'
obsidian_sync: true
obsidian_source: History/00-Here/Domains/Deep Learning/Optimizers/Optimizer.md
tags:
- deep-learning
- optimization
---

#### What is an optimizer?

Dynamical rules that define how a model(parameters) changes over time, or how learning should unfold in time, within a system. The learning trajectory is decided by optimizers(speed, stability, locations to avoid, minimas to reach). They determine the path of least resistance.

How you learn, determines what emerges.

- SGD limitations:
	- Fixed learning rate- because of which:
	- Doesn't adjust with the changes in topology
	- Different transformer modules experience different gradient changes- attention has big gradients, embeddings have small gradients, etc.
	- SGD has no memory

---

- Momentum:
	- Considers all gradient updates. Updates every weight in the w vector at once- same learning rate.
	- Mixes a large portion(0.9) of the previous gradient updates strength with a small portion of the current gradient change(0.1).
		$$v = β * v + (1 - β) * grad$$
		$$w = w - lr * v$$
	- This helps with a better smoother topology trajectory- avoid plateaus, and doesn't zig zag like a pingpong ball but instead works like a heavy ball.
		- β controls _friction_
	    - v is _velocity_
	    - grad is _force_
	- Momentum still has limitations:
		- one global learning rate
		- same step size for all parameters
		- no awareness of gradient scale differences
		- no adaptation for sparse vs dense features

---

- AdaGrad:
	- Considers all gradient magnitudes per parameter, not just changes. Different learning rates for different weights- different weight vector updates.
		- $$G_i ← G_i + grad_wi^2$$
		- $$w_i ← w_i - lr * grad_wi / (sqrt(G_i) + eps)$$
	- **Frequent large gradients** → step shrinks → prevents overshooting
	- **Rare / small gradients** → step remains large → speeds up learning

	Limitations:
	- Learning rate shrinks too much over time 
	- G_i keeps accumulating squared gradients forever:
	- Effective learning rate → approaches zero
	- Result: parameters stop learning prematurely
	- Works great for sparse features (e.g., rare word embeddings)
	- In dense problems (CNNs, Transformers) → learning slows too quickly
	- AdaGrad only scales learning rates
	- Doesn’t smooth gradients
	- Susceptible to noisy updates or zig-zag motion in narrow valleys
	- Accumulates all past gradients equally, forever
	- There’s no way to “forget” old gradients
	- Modern optimizers (RMSProp, Adam) solve this with exponential moving average

---

RMSProp:
- **Fixes AdaGrad** by preventing learning rates from shrinking to zero (uses exponential decay instead of cumulative sum).
- **Core idea:** EMA of squared gradients → $$E[g^2] = \beta E[g^2] + (1-\beta)g^2$$.
- **Update:** $$w = w - \frac{lr \cdot g}{\sqrt{E[g^2]} + \epsilon}$$.
- **Limitation:** No momentum; can still be noisy/unstable compared to Adam.
- **Strength:** Fast, adaptive, works well for non-stationary gradients (RNNs, deep nets).

---

Adam:
- **Fixes RMSProp** by adding momentum + bias correction; combines Momentum + RMSProp.
- **Core idea:** Two EMAs → m (gradients) and v (squared gradients).
- **Update:** $$w = w - lr \cdot \frac{\hat{m}}{\sqrt{\hat{v}} + \epsilon}$$.
- **Limitation:** Weaker generalization than SGD; needs AdamW for proper weight decay.
- **Strength:** Extremely stable, robust to noise, good default for transformers and deep nets.

## Related
SGD  [Gradient Descent]({% post_url 2025-12-18-gradient-descent %})  [Local Minima]({% post_url 2026-01-11-local-minima %})
