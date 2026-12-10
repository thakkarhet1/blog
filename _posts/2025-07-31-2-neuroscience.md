---
layout: post
title: 'W1D1: Generalization – Neuroscience'
date: '2025-07-31 22:29:24'
obsidian_sync: true
obsidian_source: History/00-Here/Domains/NeuroAI/W1D1- Generalization/2- Neuroscience.md
tags:
- neuroai
- generalization
- neuroscience
---

### CTRNN
#### Definition

A **Continuous-Time Recurrent Neural Network (CTRNN)** is a type of RNN where the **hidden state evolves according to a differential equation over continuous time**, rather than discrete time steps. They're especially useful when modeling **time-dependent phenomena** in physics, biology (like neurons), or control systems.

#### Core Idea

Instead of updating the hidden state at discrete time steps like in a vanilla RNN:
$$h_{t+1} = f(h_t, x_t)$$

A **CTRNN** describes hidden state evolution as:
$$\frac{dh(t)}{dt} = -\frac{1}{\tau} h(t) + f(h(t), x(t))$$

Where:
- $$h(t)$$: hidden state at continuous time t
- $$\tau$$: time constant controlling decay (or "leakiness")
- $$f(h(t), x(t))$$: nonlinear function (often includes weighted inputs and internal activations)

This is a **first-order differential equation** that models how information "flows" or "decays" over time.

#### Biological Analogy

CTRNNs are closely inspired by **biological neurons**. In biology:

$$\frac{dV}{dt} = -\frac{1}{\tau} V + I(t)$$

This models how a neuron's voltage decays over time unless it gets input. The hidden state in a CTRNN behaves similarly—it slowly decays unless driven by input or recurrent feedback.

#### How it's used in practice

In a computer, we can't simulate truly continuous time, so we approximate it using **numerical integration** (like Euler):
$$h_{t+\Delta t} = h_t + \Delta t \cdot \left( -\frac{1}{\tau} h_t + f(h_t, x_t) \right)$$

#### Why use CTRNNs?

1. **Finer Time Modeling**  
    You can model how signals evolve **at sub-time-step precision** (good for physics, biology, robotics).
2. **Memory Through Dynamics**  
    Memory is encoded in the **gradual evolution of hidden states**, not just explicitly stored values.
3. **Better for Irregular Sampling**  
    Works well for inputs that arrive at **non-uniform time intervals** (e.g., sensor data, event streams).
4. **Smooth Latent Space**  
    Continuity gives smoother gradients and internal dynamics.
#### Relation to Neural ODEs

CTRNNs are conceptually a **precursor to Neural ODEs**.

---

#### Example Equation for CTRNN

For a CTRNN with sigmoid nonlinearity:

$$\frac{dh_i(t)}{dt} = -\frac{1}{\tau_i} h_i(t) + \sigma\left(\sum_j W_{ij} h_j(t) + \sum_k U_{ik} x_k(t) + b_i \right)$$

Where:

- $$h_i(t)$$: activation of unit i
- $$W_{ij}$$: recurrent weights
- $$U_{ik}$$: input weights
- $$\sigma$$: nonlinearity (e.g., sigmoid or tanh)

Most CTRNNs include **leaky dynamics** like:

$$\frac{dh}{dt} = -\frac{1}{\tau} h + \dots$$

This causes hidden states to **decay over time**. If no strong input or feedback is present, memory **fades away**—sometimes too quickly.

**Lost:** Long-term memory, unless explicitly engineered (e.g., via gating mechanisms like in LSTMs).

---

### Hidden State Evolution: Vanilla RNN vs CTRNN

To keep it concrete, we'll assume:
- One hidden unit (scalar $$h$$)
- One input value $$x_t$$ at each time point
- A simple activation function (like $$\tanh$$)
#### Part 1: Vanilla RNN — Discrete-Time Evolution

**Update Rule:**
$$h_{t+1} = \tanh(W \cdot h_t + U \cdot x_t + b)$$

**Step-by-Step Evolution:**
At each discrete time step $$t$$, you:
1. Take the **previous hidden state** $$h_t$$
2. Apply a **linear transformation**:  
    $$z_t = W h_t + U x_t + b$$
3. Pass it through a **nonlinearity** (e.g., $$\tanh$$)
4. Assign this as the **new hidden state** $$h_{t+1}$$

**Behavior:**
- At each step, the hidden state **jumps to a new value**
- The hidden state **doesn’t decay or evolve between steps**
- Memory is **stored explicitly** in $$h_t$$

**Example (Vanilla RNN):**

Let’s assume:
- $$W = 0.5$$, $$U = 1.0$$, $$b = 0$$
- Initial state $$h_0 = 0$$
- Inputs: $$x_0 = 1$$, $$x_1 = 0.5$$, $$x_2 = -0.5$$

Then:
$$\begin{align*} h_1 &= \tanh(0.5 \cdot 0 + 1 \cdot 1) = \tanh(1) \approx 0.7615 \\ h_2 &= \tanh(0.5 \cdot 0.7615 + 1 \cdot 0.5) = \tanh(0.8808) \approx 0.707 \\ h_3 &= \tanh(0.5 \cdot 0.707 + 1 \cdot (-0.5)) = \tanh(-0.1465) \approx -0.145 \\ \end{align*}$$

So the hidden state jumps from 0 → 0.76 → 0.71 → -0.14.
#### Part 2: CTRNN — Continuous-Time Evolution

**Differential Equation:**

$$\frac{dh}{dt} = -\frac{1}{\tau} h + \tanh(W h + U x(t) + b)$$

This describes **how $$h(t)$$ changes at each moment**, not just at discrete steps.
You simulate this using numerical integration (e.g., Forward Euler):
$$h(t + \Delta t) = h(t) + \Delta t \cdot \left( -\frac{1}{\tau} h(t) + \tanh(W h(t) + U x(t)) \right)$$

---

**Step-by-Step Evolution (Euler Simulation):**

Assume:
- Same weights: $$W = 0.5$$, $$U = 1.0$$, $$b = 0$$
- $$\tau = 1$$, $$\Delta t = 0.1$$
- $$h(0) = 0$$, input $$x(t) = 1$$ (constant)

Euler update rule:
$$h_{n+1} = h_n + 0.1 \cdot \left( - h_n + \tanh(0.5 h_n + 1 \cdot 1) \right)$$

Steps:
1. $$h_0 = 0$$
2. $$h_1 = 0 + 0.1 \cdot (-0 + \tanh(1)) \approx 0.076$$
3. $$h_2 = 0.076 + 0.1 \cdot (-0.076 + \tanh(0.5 \cdot 0.076 + 1)) \approx 0.146$$
4. $$h_3 \approx 0.208$$
5. and so on...

**Notice:**
- The hidden state **smoothly increases** over time
- There's a **tug-of-war** between decay $$-h$$ and input-driven excitation
- It approaches a **steady state** (equilibrium) when:
$$\frac{dh}{dt} = 0 \Rightarrow h = \tanh(W h + U x)$$

#### Summary: Key Differences in Hidden State Evolution

|Feature|Vanilla RNN|CTRNN|
|---|---|---|
|Hidden state update|At discrete steps|Continuously over time|
|Equation type|Algebraic recurrence|Differential equation|
|Dynamics|Jump at each step|Smooth decay + nonlinear drive|
|Time resolution|Step-based (e.g., words, tokens)|Fine-grained (milliseconds, real-time)|
|Can evolve with no input|No — static until next input|Yes — will decay or evolve on its own|
|Memory behavior|Stored directly in $$h_t$$|Maintained through time constants|

#### $$\tau$$ and it's role

In a **Continuous-Time RNN**, tau (τ) is the **time constant** of the system — it controls how quickly the hidden state "reacts" or "forgets".

You usually see it in this form:

 $$\frac{dh}{dt} = -\frac{1}{\tau} h + \text{drive}(h, x)$$

 **Intuition:**
- τ controls the **rate of decay** of the hidden state.
- It's the characteristic **timescale** over which things change.

**In neuron terms:**
- τ models how long a neuron's voltage lingers after stimulation.
- It captures **how sluggish or responsive** the neuron is.

**What τ\tau does:**

| If τ is...              | Then...                                                         |
| ----------------------- | --------------------------------------------------------------- |
| 🔽 **Small** (e.g. 0.1) | Hidden state **decays quickly**. Very reactive. "Short memory." |
| 🔼 **Large** (e.g. 100) | Hidden state **changes slowly**. More "inertia". Long memory.   |
| ∞ (infinite)            | No decay term: behaves like a vanilla RNN without leak.         |

**Tau and Integration Step ($$\Delta t$$)**

Numerically, stability also depends on the ratio:
$$\frac{\Delta t}{\tau}$$

If this is too large, Euler becomes unstable (especially for small τ). For example:
- $$\Delta t = 0.1, \tau = 0.01$$ → bad, unstable
- $$\Delta t = 0.1, \tau = 10$$ → slow evolution
    So you often tune both **τ and Δt** together.

### Something else

## Related
[Catastrophic forgetting]({% post_url 2025-07-31-catastrophic-forgetting %})  [Forward Euler Integration]({% post_url 2025-07-31-forward-euler-integration %})  [Differential Equation Orders]({% post_url 2025-07-31-differential-equation-orders %})
