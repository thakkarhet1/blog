---
layout: post
title: 'Deep Simplicity – Ch. 2: The Return of Chaos'
date: '2026-05-04 15:50:21'
obsidian_sync: true
obsidian_source: History/00-Here/Books/Deep Simplicity/Ch2 The Return of Chaos.md
section: Books
tags:
- book-notes
- chaos-theory
- physics
- complexity
- history-of-science
- weather
- solar-system
---

# Deep Simplicity — Ch. 2: The Return of Chaos

<div class="callout callout-quote" markdown="1">
<p class="callout-title">Poincaré, 1908 — *Science et Méthode*</p>

"A very small cause that escapes our notice determines a considerable effect that we cannot fail to see… If that enabled us to predict the succeeding situation with the same approximation, that is all we require… But it is not always so; it may happen that small differences in the initial conditions produce very great ones in the final phenomena. Prediction becomes impossible."

</div>

<div class="callout callout-abstract" markdown="1">
<p class="callout-title">Chapter summary</p>

Chapter 2 picks up where Poincaré's recurrence theorem left off and follows the 70-year gap between his discovery of chaos (1890) and its re-discovery via weather modelling (1960). The chapter runs three parallel threads — orbital mechanics, weather forecasting, and the fundamental mathematics of numbers — that all converge on the same conclusion: **determinism and predictability are not the same thing**.

</div>

---

## Scientist Flow: Contributions in Sequence

{% raw %}
```mermaid
graph TD
    A["William Hamilton 1806–65,<br>Reformulated Newtonian mechanics<br>Key variables: position + momentum<br>Hamiltonian equations<br>Introduced phase space concept"] --> B

    B["Lejeune Dirichlet 1805–59<br>Leading expert on infinite series<br>Claimed (1858) to have proven<br>planetary orbits converge<br>→ died before revealing proof"] --> C

    C["Leopold Kronecker<br>Dirichlet's student<br>Relayed unverified claim to mathematics world<br>Nobody could reproduce it"] --> D

    D["King Oscar II's Prize Competition<br>1889 – 60th birthday<br>Challenge: Is the Solar System stable?<br>(Inspired by Dirichlet's unproven claim)"] --> E

    E["Henri Poincaré 1854–1912<br>Entered the competition<br>Invented topology of phase space<br>Poincaré section technique<br>Won prize — then found his own error<br>Revised 1890 paper: INSTABILITY IS NORMAL<br>Series typically diverge<br>Sensitivity to initial conditions = chaos"] --> F

    F["Vilhelm Bjerknes<br>Norwegian meteorologist<br>First proposed (early 1900s) weather<br>equations are known well enough to forecast<br>if initial conditions accurate enough"] --> G

    G["Lewis Fry Richardson 1881–1953<br>English Quaker / ambulance driver WWI<br>First numerical weather forecast attempt (1917)<br>Manuscript lost, found under coal heap<br>Book: Weather Prediction by Numerical Process (1922)<br>Vision: Forecasting Factory of 64,000 human computers<br>Retired 1940; wrote on psychology of armed conflict"] --> H

    H["First electronic computer weather forecast<br>1950 – machines replace Richardson's 64,000 people<br>(Still slower than real weather at first)"] --> I

    I["Edward Lorenz b. 1917<br>MIT mathematical meteorologist<br>12 non-linear equations, toy atmosphere<br>1959: Restarted simulation with 3-decimal<br>instead of 6-decimal numbers<br>→ Errors doubled every 4 sim-days → complete divergence<br>1960: Announced result in Tokyo<br>1972: Butterfly effect paper Washington DC<br>Discovered Lorenz (Butterfly) attractor"] --> J

    J["Jack Wisdom<br>Caltech PhD student, late 1970s<br>Studied Kirkwood gaps in asteroid belt<br>1982: Published chaos at 3:1 orbital resonance with Jupiter<br>Asteroids ejected into inner planet-crossing orbits<br>→ Probably caused dinosaur extinction<br>→ Probably formed the Moon"] --> K

    K["Daniel Kirkwood<br>American astronomer, 1860s<br>Noticed gaps in asteroid belt (Kirkwood gaps)<br>but couldn't explain them"]

    J --> L

    L["Jacques Laskar<br>Bureau des Longitudes, Paris<br>Numerical integration of Earth's orbit<br>Stable for ≥ 200 million years<br>But: 15-metre initial error → 950 million km<br>uncertainty after 100 million years"]
```
{% endraw %}

---

## Key Points

### 1. The Problem with Iterative Approximations
- Solving the three-body problem requires adding up an **infinite series** of corrections.
- Some series converge reliably (like the series for π); many **diverge** — growing without limit.
- In the mid-19th century, nobody had proved the series used for planetary orbits *must* converge. Astronomers assumed they did; mathematicians worried.
- Dirichlet claimed a proof in 1858 but died (1859) without revealing it — and no one could reconstruct it.

### 2. Phase Space — William Hamilton's Gift
- Hamilton (1806–65) reformulated Newton's laws using **position** and **momentum** as the two fundamental coordinates.
- **Phase space**: a multi-dimensional imaginary space where a single point fully describes the state of an entire system.
  - 1 particle → 6D phase space (3 position + 3 momentum).
  - N particles → 6N dimensional phase space.
- A **trajectory** through phase space = the history of a system changing over time.
- If a trajectory returns to the same point → the system is **perfectly periodic**.
- Phase space as landscape: valleys = attractors, mountain ridges = unstable boundaries.

### 3. Poincaré's Competition Entry and the 1890 Shock
- King Oscar II's 60th birthday prize (1889): *Is the Solar System stable?*
- Poincaré won — then had to retract his winning paper after colleagues found an error.
- The corrected 1890 paper (now a classic) showed:
  - For the **restricted three-body problem**, the series **typically diverge** — instability is the rule, not the exception.
  - There are special periodic orbits where the phase-space trajectory returns exactly to the same point on a **Poincaré section**, but nearby trajectories can wander in infinitely complicated ways, never quite repeating.
  - **Two trajectories that start infinitesimally close can rapidly diverge** into completely different futures.

### 4. Linear vs. Non-Linear Systems
- **Linear**: errors stay proportional — twice the input error → twice the output error.
- **Non-linear**: errors amplify exponentially — a tiny difference at the start can become enormous.
  - Analogy: linear walking covers 11 metres in 11 steps; non-linear (doubling each step) covers **2 km** in 11 steps.
- Poincaré: many real-world systems are non-linear and acutely sensitive to initial conditions.
- Laplace was right in *principle* (determinism), but wrong in *practice* — you can never know starting conditions with enough precision to predict non-linear systems far ahead.

### 5. Weather Forecasting Thread
- **Bjerknes**: first proposed that weather is governed by known physics equations — forecasting is theoretically possible if initial conditions are known.
- **Richardson**: first practical attempt at numerical weather forecasting (1917, WWI). Used a grid of atmospheric data points and applied physics to propagate conditions forward.
  - Forecast was inaccurate (coarse grid), but proved the method works in principle.
  - Vision: "**Forecasting Factory**" of 64,000 human computers in a stadium, directed by a central conductor.
  - Published *Weather Prediction by Numerical Process* (1922).
  - The manuscript was lost in the chaos of a retreat, found under a heap of coal.
- **First electronic forecast**: 1950 — machines achieved what Richardson's factory imagined; still took longer than real weather to compute at first.

### 6. Lorenz's Accidental Discovery (1959)
- Used a **12-equation non-linear toy atmosphere** on a desk-sized computer (4k memory).
- Accidentally restarted a run using 3-decimal-place numbers from printout instead of the 6-decimal-place values stored internally.
- Difference: **0.000127** (one quarter of one tenth of 1%).
- Result: the two runs matched initially, then **diverged completely**, with errors doubling every **4 simulated days**.
- Implication: the real atmosphere has the same sensitivity → **weather is unpredictable beyond ~10–14 days**, no matter how good the computers or how fine the grid.
- Announced quietly in **Tokyo, 1960**; largely ignored for years.

<div class="callout callout-tip" markdown="1">
<p class="callout-title">The Butterfly Effect</p>

Lorenz's 1972 paper title: *"Does the Flap of a Butterfly's Wings in Brazil Set off a Tornado in Texas?"*
- Not literally true (too many competing influences), but a powerful metaphor for sensitive dependence on initial conditions.
- The **Lorenz attractor**: plotting his variables produces a double-lobed, butterfly-shaped figure in phase space — the most iconic image of chaos.
- Modern forecasters run multiple slightly-varied simulations: if they all agree → weather is predictable (deep in an attractor basin); if they diverge → chaotic state, no forecast can be trusted.

</div>

### 7. Chaos in the Asteroid Belt — Jack Wisdom (1982)
- **Kirkwood gaps**: empty orbital zones in the asteroid belt (noticed 1860s by Kirkwood) at **resonances** with Jupiter's orbit (e.g., 3:1 — asteroid orbits Sun 3× per Jupiter year).
- Resonance = Jupiter nudges the asteroid at the *same point* every orbit → energy accumulates, like pumping a swing at the right moment.
- Wisdom showed these resonant orbits are chaotic: the asteroid's orbit switches from near-circular to **highly elliptical** and inner-planet-crossing.
- Once on Earth-crossing trajectories, asteroids collide with inner planets → removed permanently → gaps stay empty.
- Consequence 1: the **K-Pg extinction** (~65 Mya, end of dinosaurs) was probably a chaotically-ejected asteroid.
- Consequence 2: the **Moon** was probably formed by a Mars-sized asteroid diverted by chaos to collide with early Earth.

### 8. Planetary Orbital Stability (Laskar)
- Earth's orbit is **technically chaotic** but in a strongly bounded way ("green socks" chaos): always stays in essentially the same orbit on any human timescale.
- Laskar's integration: Earth stable for ≥ 200 million years, but a **15-metre positional error** grows to the full circumference of Earth's orbit (~950 million km) after 100 million years.
- Running a chaotic integration **backwards** doesn't return to the same starting point — trajectories are non-reversible in practice.

### 9. Chaotic Obliquity — Mars vs. Earth
- Planets wobble as they spin; **resonances** between spin rate and wobble can produce sudden chaotic jumps in **axial tilt (obliquity)**.
- Earth's tilt is stabilised at ~23° by the **large Moon** → stable seasons → life could evolve under consistent climate.
- Mars (tiny captured-asteroid moons) has no stabiliser → obliquity varies chaotically ±20° → extreme climate swings → probably explains dried riverbeds on Mars.
- In the far future, as tidal forces push the Moon away, Earth's tilt will also become chaotic — potentially reaching 90°.

### 10. Irrational Numbers and the Death of Reversibility
- Most positions in phase space can only be specified by **irrational numbers** — infinite, non-repeating decimals that cannot be algorithmically compressed.
- Rational numbers (fractions) are the *exception*; irrationals are overwhelmingly more common.
- Consequence: to perfectly specify a particle's position requires an **infinite number of decimal places**.
- No finite computer — not even one the size of the Universe — can store this.
- Therefore: **the only system that can perfectly simulate the Universe is the Universe itself**.
- And **time reversal is impossible in principle**, not just in practice: to reverse a particle's motion you would first need to specify its state to infinite precision.

<div class="callout callout-important" markdown="1">
<p class="callout-title">The Deepest Insight of Chapter 2</p>

Laplace's determinism is true *in principle* but **completely useless in practice** — and not just for engineering reasons. The mathematics of irrational numbers makes exact specification impossible, chaotic sensitivity makes tiny errors catastrophic, and therefore:

**The Universe is ignorant of its own future. It is its own fastest simulator.**

This also finally puts the **arrow of time** on solid ground: time cannot be reversed because positions cannot be exactly specified — irrational numbers ensure it.

</div>

---

## Chapter Summary: Four Routes to the Same Conclusion

| Thread | Finding |
|---|---|
| Poincaré's orbital maths (1890) | Instability is the norm; nearby trajectories diverge |
| Richardson / Bjerknes (1917–1950) | Weather equations known, but sensitivity limits forecasting |
| Lorenz's weather model (1959) | 0.000127 difference → complete divergence; butterfly effect |
| Irrational numbers | Perfect specification requires ∞ digits → reversal and prediction impossible in principle |

---

## Connections

- Deep Simplicity – Ch1 Order out of Chaos — Poincaré's recurrence theorem and the three-body problem introduced there
- Deep Simplicity – Ch3 Chaos out of Order *(to be created)* — the mathematics of chaos: period-doubling, fractals, strange attractors
- Complex Systems & Dissipative Self-Organization — Prigogine's work on order emerging from chaos connects directly
