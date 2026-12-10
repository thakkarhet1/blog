---
layout: post
title: Forward Euler Integration
date: '2025-07-31 22:29:24'
obsidian_sync: true
obsidian_source: History/00-Here/Domains/Mathematics/Forward Euler Integration.md
section: Mathematics
tags:
- mathematics
- numerical-methods
---

#### Definition

Forward Euler integration defines a **numerical method** to approximate the **solution of a differential equation** (e.g., the evolution of a system over time) by using the **rate of change (derivative)** at the current state to step forward to the next state.

> The **change in the system** over a small time step $$\Delta t$$ is approximately equal to the **rate of change at the current state** times the time step.

In other words:
$$\Delta x \approx f(x_n, t_n) \cdot \Delta t$$

Given a differential equation:
$$\frac{dx}{dt} = f(x, t)$$

Euler’s method approximates the solution by:
$$x_{n+1} = x_n + \Delta t \cdot f(x_n, t_n)$$

This means:
- You take the current state $$x_n$$,
- Compute its derivative $$f(x_n, t_n)$$
- Step forward by $$\Delta t$$ units using that slope.

**Note:** Forward Euler Integrations is dimension agnostic.
#### Instinct:

This is a **local linear approximation** of the system's dynamics. It defines **how a system evolves over time** using its current velocity or rate of change.
#### Assumptions:

1. **Constant Derivative Over Δt**  
    The slope $$f(x_n, t_n)$$ (rate of change) is assumed to **stay the same** over the whole step $$\Delta t$$.
    - Real systems often have changing forces, curvatures, or accelerations.
2. **Linearity Over Short Intervals**  
    It assumes the function behaves **linearly** in small intervals.
    - This only holds when the time step is very small or the function changes slowly.    
3. **Local Approximation is Sufficient**  
    It only looks at the **immediate** slope—no “look-ahead” or feedback is used.
    - No correction is made if the actual trajectory starts curving quickly.
#### Limitations:

1. **Numerical Instability**  
    For fast-changing systems (stiff equations), Euler can "explode" or give wildly wrong answers unless you make $$\Delta t$$ extremely small.
2. **Cumulative Error**  
    Each step has error proportional to $$\Delta t^2$$, and this **accumulates over time**.
3. **Poor Accuracy in Nonlinear Systems**  
    For curved or oscillatory systems (like pendulums, orbits, or population models), Euler can drift away from the true path quickly.
4. **Only First-Order Accuracy**  
    It uses only first derivatives and is "first-order accurate"—errors shrink linearly with $$\Delta t$$. More advanced methods (like Runge-Kutta) shrink errors faster.
#### When use is justified:

- When $$\Delta t$$ is very small.    
- When the system is slowly changing and linear-like.
- When simplicity and speed matter more than precision (e.g., rough simulations or embedded systems).

## Related
[Differential Equation Orders]({% post_url 2025-07-31-differential-equation-orders %})  [Hamiltonian Phase Space]({% post_url 2025-12-09-hamiltonian-phase-space %})
