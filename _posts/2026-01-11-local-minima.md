---
layout: post
title: Local Minima
date: '2026-01-11 20:20:53'
obsidian_sync: true
obsidian_source: History/00-Here/Domains/Deep Learning/Optimizers/Local Minima.md
tags:
- deep-learning
- optimization
---

### Model

At the most basic level, a **model** is just a function:
$$\text{input } x \quad \longrightarrow \quad \text{output } y$$

- Linear regression: $$y = wx + b$$    
- Neural network: $$y = f(x; \theta)$$

**Parameters** are the adjustable numbers that define the model.

- Linear regression: slope w, intercept b    
- Neural network: weights and biases

---

Let's say: 

> “There exists some true parameter vector $$\theta^*$$ that generated the data.”

You are given:
- unlimited data    
- perfect optimization
Can you uniquely determine $$\theta^*$$?

If yes → parameters are **recoverable**
If no → parameters are **ambiguous**

  
This leads to the key concept:

A model is **identifiable** if:

> Given enough data, there is only **one possible parameter setting** that could have generated the data.

**Non-identifiable means:**

> Multiple different parameter settings give **exactly the same predictions** for all inputs.

---
## **Simple example: identifiable model**

y = wx

If:
- data shows y = 2x

Then:
- w = 2 is the **only** solution
---
## **Simple example: non-identifiable model**

y = abx

Here parameters are a and b.

If:
ab = 2

Then:
- a = 1, b = 2
- a = 2, b = 1
- a = 0.5, b = 4

All produce **identical outputs**.

❌ Not identifiable

---

**Latent = hidden / unobserved**

A **latent variable** is a variable inside the model that:

- influences the output
- is **never directly observed**
### **Examples**

- Clusters in k-means
- Hidden states in an HMM
- Hidden neurons in a neural network
    
You never see:
- which hidden neuron activated
- what feature it represented

You only see:
- input
- final output

---

## **Why hidden things cause ambiguity**

If something is hidden:

- you can **rename or rearrange it**    
- and nobody observing the output can tell

This is the core reason latent-variable models are often non-identifiable.

---
# **6. Neural networks as latent-variable models**

A neural network computes:

$$x \rightarrow \text{hidden layers} \rightarrow y$$

  The **hidden layers**:

- contain neurons you never observe  
- are latent variables
    
You don’t see:

- neuron 3’s activation
- neuron 7’s “meaning”

Only the final output matters.

---
# **7. Swapping hidden neurons (permutation symmetry)**

Suppose a layer has two hidden neurons:

- Neuron A detects “vertical edges”    
- Neuron B detects “horizontal edges”
    
Now imagine:

- Neuron A becomes Neuron B
- Neuron B becomes Neuron A
- All connections are swapped consistently
    
The network still computes **the same function**.

So:

- Parameters changed    
- Output did not
    
This means **parameters are not uniquely recoverable**

---

# **8. Why this creates many equivalent solutions**

If:
- a layer has n neurons
- any permutation is allowed
    
Number of permutations:
$$n! = n \times (n-1) \times \cdots \times 1$$


If there are m layers:
$$(n!)^m$$

That many **different parameter vectors**
→ same exact model behavior

---

## Related
[Optimizer]({% post_url 2025-11-28-optimizer %})  [Gradient Descent]({% post_url 2025-12-18-gradient-descent %})
