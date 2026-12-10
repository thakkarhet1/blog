---
layout: post
title: Gradient Descent
date: '2025-12-18 16:51:39'
obsidian_sync: true
obsidian_source: History/00-Here/Domains/Deep Learning/Optimizers/Gradient Descent.md
tags:
- deep-learning
- optimization
---

1. Gradient descent implicitly solves a global optimization problem over all past gradients.
2. The quadratic ($$L_2$$) regularization induces an implicit bias toward minimum-norm solutions.

---
#### 1. Standard Gradient Descent Update

Given a loss function $$\mathcal{L}(W; x_t)$$, gradient descent updates parameters as:

$$W_{t+1} = W_t - \eta \, \nabla \mathcal{L}(W_t; x_t)$$

This is usually interpreted as a **local rule**: move downhill according to the current gradient.

---
#### 2. Proximal (Optimization) View of Gradient Descent

The same update can be written as the solution to the following minimization problem:

$$W_{t+1}$$ = $$\arg\min_W \left\{\langle \nabla \mathcal{L}(W_t; x_t), W \rangle + \frac{1}{2\eta} \|W - W_t\|_2^2\right\}$$
##### Interpretation of the terms
- $$\langle \nabla \mathcal{L}(W_t), W \rangle$$: first-order (linear) approximation of the loss
- $$\tfrac{1}{2\eta}\|W - W_t\|^2$$: quadratic penalty discouraging large updates

---
#### 3. Solving the Proximal Problem

Let:
$$g_t = \nabla \mathcal{L}(W_t; x_t)$$

Take the gradient with respect to $$W$$:
$$\nabla_W = g_t + \frac{1}{\eta}(W - W_t)$$

Set it to zero:
$$g_t + \frac{1}{\eta}(W - W_t) = 0$$

Solve for $$W$$:
$$W_{t+1} = W_t - \eta g_t$$

Thus, **gradient descent is the exact minimizer of a regularized linear objective**.

---
#### 4. Accumulating Gradient Descent Updates

Unrolling gradient descent from initialization $$W_1$$:

$$W_2 = W_1 - \eta g_1$$
$$W_3 = W_2 - \eta g_2 = W_1 - \eta(g_1 + g_2)$$
$$\vdots$$
$$W_{t+1} = W_1 - \eta \sum_{s=1}^t g_s$$

---
#### 5. Global Reformulation: Follow-The-Regularized-Leader (FTRL)

The accumulated form above is the solution to a **single global optimization problem**:

$$W_{t+1} =\arg\min_W \left\{\left\langle \sum_{s=1}^t \nabla \mathcal{L}(W_s; x_s), W \right\rangle+ \frac{1}{2\eta} \|W - W_1\|_2^2\right\}$$

This is known as the **Follow-The-Regularized-Leader (FTRL)** objective.

---
#### 6. Solving the Global Objective

Define the cumulative gradient:
$$G_t = \sum_{s=1}^t g_s$$

Objective:
$$f(W) = \langle G_t, W \rangle + \frac{1}{2\eta} \|W - W_1\|^2$$

Gradient:
$$\nabla_W f(W) = G_t + \frac{1}{\eta}(W - W_1)$$

Setting to zero:
$$G_t + \frac{1}{\eta}(W - W_1) = 0$$

Solution:
$$W_{t+1} = W_1 - \eta G_t$$

This exactly matches the unrolled gradient descent updates.

---
## Implicit Global Optimization

Gradient descent implicitly solves:

$$\min_W\left(\left\langle \sum_{s=1}^t \nabla \mathcal{L}(W_s), W \right\rangle+\frac{1}{2\eta}\|W - W_1\|_2^2\right)$$

It therefore:
- aggregates **all past gradients**
- selects a **globally optimal parameter vector** at each step

---

## Implicit Minimum-Norm Bias

If multiple solutions fit the data equally well:
$$\mathcal{L}(W) = 0 \quad \text{for many } W$$

Gradient descent selects:
$$W^\star = \arg\min_{W \in \mathcal{S}} \|W - W_1\|_2$$

If $$W_1 = 0$$, this becomes the **minimum-$$L_2$$-norm solution**.

---

## Final Synthesis

Gradient descent implicitly solves:

$$\min_W\left(\sum_{s=1}^t \langle \nabla \mathcal{L}(W_s), W \rangle\right)\quad \text{subject to minimal } \|W - W_1\|_2$$

**Learning = accumulated evidence + minimal complexity.**

## Related
[Optimizer]({% post_url 2025-11-28-optimizer %})  SGD  [Local Minima]({% post_url 2026-01-11-local-minima %})
