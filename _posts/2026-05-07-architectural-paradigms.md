---
layout: post
title: Architectural Paradigms
date: '2026-05-07 14:25:51'
obsidian_sync: true
obsidian_source: History/01-Global/Architectural Paradigms.md
section: Deep Learning
---

| **#** | **Paradigm**                             | **Core Idea**                                 | **Typical Architectures / Methods**     | **Strengths**                      | **Weaknesses**               | **Common Applications**            |
| ----- | ---------------------------------------- | --------------------------------------------- | --------------------------------------- | ---------------------------------- | ---------------------------- | ---------------------------------- |
| 1     | Symbolic AI (GOFAI)                      | Intelligence via explicit symbols and rules   | Expert systems, logic engines, planners | Interpretable, logical reasoning   | Brittle, poor scalability    | Planning, theorem proving          |
| 2     | Classical Machine Learning               | Statistical learning from engineered features | SVMs, random forests, HMMs              | Strong on tabular data             | Requires feature engineering | Finance, forecasting               |
| 3     | Deep Neural Networks                     | Hierarchical representation learning          | MLPs, CNNs, RNNs, Transformers          | Powerful generalization            | Data and compute hungry      | Vision, NLP, multimodal AI         |
| 4     | Bayesian / Probabilistic AI              | Model uncertainty probabilistically           | Bayesian NNs, graphical models          | Uncertainty estimation             | Expensive inference          | Medical AI, robotics               |
| 5     | Energy-Based Models                      | Learn energy landscapes of valid states       | Boltzmann machines, Hopfield nets       | Flexible generative modeling       | Difficult training           | Representation learning            |
| 6     | Generative Modeling                      | Learn data distributions to generate samples  | GANs, VAEs, Diffusion, AR models        | Creative synthesis                 | Instability / cost           | Image, video, audio generation     |
| 7     | Reinforcement Learning                   | Learn actions via rewards                     | Q-learning, PPO, actor-critic           | Sequential decision-making         | Sparse rewards, instability  | Robotics, games                    |
| 8     | World Models                             | Learn latent simulations of environments      | Dreamer, MuZero, PlaNet                 | Planning and imagination           | Complex training             | Autonomous agents                  |
| 9     | Physics-Informed Neural Networks (PINNs) | Embed physics equations into learning         | PDE-constrained neural nets             | Data-efficient scientific modeling | Hard optimization            | Fluid dynamics, engineering        |
| 10    | Reservoir Computing                      | Fixed dynamical reservoir + trained readout   | Echo State Networks, LSMs               | Efficient temporal processing      | Limited adaptability         | Time-series, edge AI               |
| 11    | Neuromorphic Computing                   | Brain-inspired spike-based computing          | SNNs, Loihi systems                     | Ultra-low power                    | Hard training ecosystem      | Embedded AI, robotics              |
| 12    | Evolutionary / Genetic AI                | Optimization via mutation and selection       | Genetic algorithms, neuroevolution      | Gradient-free search               | Inefficient scaling          | NAS, optimization                  |
| 13    | Swarm Intelligence                       | Collective decentralized intelligence         | PSO, ant colony optimization            | Robust distributed behavior        | Limited abstraction          | Routing, optimization              |
| 14    | Graph-Based Intelligence                 | Learn over relational structures              | GNNs, message passing                   | Relational reasoning               | Scaling large graphs         | Molecules, recommendations         |
| 15    | Memory-Augmented Systems                 | External/differentiable memory access         | NTMs, DNCs, RAG                         | Long-term memory                   | Complex retrieval dynamics   | LLM retrieval, reasoning           |
| 16    | Neuro-Symbolic AI                        | Combine neural learning + symbolic logic      | Tool-using LLMs, differentiable logic   | Better reasoning                   | Integration difficulty       | AGI research, formal reasoning     |
| 17    | Self-Supervised Learning                 | Learn from unlabeled structure in data        | Contrastive learning, masked prediction | Massive scalability                | Emergent biases              | Foundation models                  |
| 18    | Active Inference / Free Energy           | Minimize surprise/prediction error            | Predictive coding architectures         | Unified cognitive theory           | Difficult implementation     | Cognitive modeling                 |
| 19    | Cellular Automata / Emergent Systems     | Complexity from local rules                   | Neural cellular automata                | Emergent self-organization         | Hard control                 | Morphogenesis, simulations         |
| 20    | Cognitive Architectures                  | Model integrated cognition                    | SOAR, ACT-R, OpenCog                    | Structured reasoning               | Limited scalability          | Cognitive science                  |
| 21    | Embodied Intelligence                    | Intelligence through physical interaction     | Robotics learning systems               | Real-world adaptability            | Expensive data collection    | Robotics, autonomous systems       |
| 22    | Multi-Agent Intelligence                 | Intelligence distributed across agents        | MARL, agent societies                   | Emergent coordination              | Instability, alignment       | Simulations, autonomous ecosystems |
| 23    | Differentiable Programming               | Programs optimized end-to-end                 | JAX, neural simulators                  | Flexible optimization              | Debugging complexity         | Scientific computing               |
| 24    | Quantum Machine Learning                 | Use quantum computation for learning          | Quantum circuits, QNNs                  | Theoretical speedups               | Immature hardware            | Quantum chemistry, optimization    |