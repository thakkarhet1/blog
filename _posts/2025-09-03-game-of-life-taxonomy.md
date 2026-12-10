---
layout: post
title: 'Game of Life: Taxonomy'
date: '2025-09-03 21:49:54'
obsidian_sync: true
obsidian_source: History/00-Here/Domains/CellularAutomata/Game of Life- Taxonomy.md
section: Cellular Automata
tags:
- cellular-automata
- emergence
---

--- 
## *Summary*

- **Universe** (dimensions, topology, time).
- **Cell** (identity, neighbors, states).
- **Rules** (forms, types, dynamics).
- **Patterns** (stable, periodic, mobile, productive, chaotic).
- **Meta** (population, entropy, computation).

---
#### *Universe*

- **Space (Grid / Lattice)**
	- 1D (line) → e.g. Rule 30, Rule 110.    
    - 2D (plane) → Conway’s Life (standard).
    - 3D (cubic lattice).
    - nD (hypercube, 3^n - 1 neighbors).
    - Non-Euclidean topologies:
        - Toroidal (wrap edges).
        - Spherical tilings.
        - Hyperbolic tilings.
        - Arbitrary graphs.
	
- **Time**
    - Discrete steps (generations)

---
#### *Cell*

- **Identity**
    - Self (the reference cell).
    - Neighbors (cells in defined neighborhood).

- **Neighborhood Types**
    - Moore (all surrounding, diagonals included).
    - von Neumann (orthogonal only).
    - Weighted / custom neighborhoods.
    - Self-including (rare variants).
    
- **States**
    - Binary (alive / dead).
    - Multi-state:
        - Wireworld (4 states).
        - Brian’s Brain (3 states).
        - Generations (cyclic states).
    - Continuous (real-valued states, fuzzy CA).
    - Probabilistic (transitions with probability).

---
#### *Rules*

- **Form**
    - Birth/Survival (B/S notation).
        - Conway’s Life: B3/S23.
    - Totalistic (depends only on number of neighbors).
    - Non-totalistic (depends on _which_ neighbors).
	
- **Types**
    - Deterministic (standard).
    - Probabilistic (random births/deaths).
    - Weighted (neighbors contribute differently).
    - Stochastic decay (cells fade before dying).
    
- **Dynamics Produced**
    - Death (population → 0).
    - Stability (still lifes).
    - Periodicity (oscillators).
    - Translation (spaceships).
    - Growth (guns, breeders).
    - Chaos (pseudo-random behavior).
    - Universality (Turing completeness).

---
#### *Patterns*

- **Stable**
    - Still lifes (block, beehive, loaf, boat).
    
- **Periodic**
    - Oscillators (blinker, toad, pulsar, beacon).
    
- **Mobile**
    - Spaceships (glider, LWSS, MWSS, HWSS).
    
- **Productive**
    - Guns (Gosper Glider Gun).
    - Puffers (leave debris).
    - Breeders (emit guns/puffers).
    
- **Chaotic**
    - Methuselahs (long-lived, e.g., R-pentomino).
    - Random soups (chaotic initial configs).

---
#### *Meta-Concepts*

- **Population** = number of alive cells at time t.
- **Entropy / Complexity** = disorder measure of evolving patterns.
- **Information carriers** = gliders/spaceships as “signals.”
- **Computation**
    - Logical gates via collisions.
    - Memory via oscillators/still lifes.
    - Turing completeness.

---

## Related
Cellular Automata Notes  [Chaos and Reductionism]({% post_url 2025-07-31-chaos-and-reductionism %})  Duality: Logic vs Emergence
