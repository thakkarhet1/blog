---
layout: post
title: Catastrophic Forgetting
date: '2025-07-31 22:29:24'
obsidian_sync: true
obsidian_source: History/00-Here/Domains/NeuroAI/Catastrophic forgetting.md
tags:
- neuroai
- deep-learning
- continual-learning
- generalization
---

Often a model will take a training dataset and run a learning algorithm over it in a few steps and derive a solution resulting in a trained model. This is what happens in analytical solutions for linear regression, in Support Vector Machine training etc. In other cases, models can learn by being iteratively updated with single data points (or batches). This type of model can support **online learning** and it is specifically these models that have the potential to undergo catastrophic forgetting. Modern deep neural networks are all online learners, as are methods that are trained with variants of gradient descent. The problems of continual learning only exist for models that can be paused and then resumed with new training data, which has the potential to interact with a previous model that was also trained on prior data.

- Catastrophic forgetting occurs when a neural network, or any machine learning model, forgets the information it previously learned upon learning new data. This is particularly problematic in scenarios where a model needs to perform well across multiple types of data or tasks that evolve over time.
    
- Continual learning is an approach in machine learning that aims to mitigate the issues of catastrophic forgetting. The goal is to develop algorithms that can adapt to new data while preserving knowledge about the old data. This is essential for applications where the model must adapt to changes dynamically without losing the ability to perform tasks it was previously trained on.

# The Big Picture

What causes catastrophic forgetting? If we train tasks continually (one after the other) and not in a joint fashion, it implies the overwriting of old knowledge (information) with new knowledge (information). That doesn't seem to happen in biological systems, so is there a lesson we can take from psychology and neuroscience to better handle catastrophic forgetting? Information seems to be distributed across all weights for this overwriting to happen. Large LLM models have developed one solution, the so-called **Mixture-of-Experts Model**. This is where a routing mechanism decides what sections of a neural network become active for each tasks. Is that a viable solution? These models are gigantic and extremely computationally expensive. We think there is scope to be more brain-like without requiring such vast computational giants.

If you're interested in learning more, the topics we covered today are also often referred to as the **Stability-Plasticity Dilemma**. A search for that term will certainly bring you to many recent advances in exploring this idea.

But before you do that, let's first prepare ourselves for the next tutorial on Meta-Learning. See you there!


- [Continual Lifelong Learning with Neural Networks: A Review](https://www.google.com/url?q=https%3A%2F%2Farxiv.org%2Fpdf%2F1802.07569)
- [ContinualAI](https://www.google.com/url?q=https%3A%2F%2Fwww.continualai.org%2F)
- [A Comprehensive Survey of Continual Learning: Theory, Method and Application](https://www.google.com/url?q=https%3A%2F%2Farxiv.org%2Fpdf%2F2302.00487)
- [Brain-inspired replay for continual learning with artificial neural networks](https://www.google.com/url?q=https%3A%2F%2Fwww.nature.com%2Farticles%2Fs41467-020-17866-2)


A summary of what we've learned:

1. Meta-learning aims to create a model that can quickly learn any task from a distribution.
    
2. To achieve this, it uses inner and outer learning loops to find base parameters from which a small number of gradient steps can lead to good performance on any task.
    

Please take some time to reflect on the inner workings of this algorithm and how this aims to solve the problems we've highlighted over the previous tutorials. What is it specifically about the distinction between task-specific and base weights that decouples the effects that previously might have led to catastrophic forgetting? There are numerous ways you can think about this, but we hope you use time in your tutorial groups to exchange ideas and compare your own thoughts. Developing these intuitions is a key skill we would like you to develop as budding NeuroAI researchers!

## Related
[Gradient Descent]({% post_url 2025-12-18-gradient-descent %})  [Optimizer]({% post_url 2025-11-28-optimizer %})  Nested Learning  W1D1- Generalization/1- AI  [Associative Memory Plan]({% post_url 2026-01-18-associative-memory-plan %})
