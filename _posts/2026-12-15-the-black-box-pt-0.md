---
layout: post
title: The Black-box pt.0
date: '2026-12-15 21:56:58'
obsidian_sync: true
obsidian_source: Blogs/The Black-box pt.0.md
section: Blogs
---

---
## An Introduction

​	I've always romanticised intellect. I grew up loving books, shows and other content with a protagonist who solves everything with wit. Sherlock Holmes, Birbal from Akbar-Birbal, and Frederick ("Fatty") from the Five Find-Outers mysteries were all my heroes growing up.

​	Though I enjoy the genre, I don't consider myself someone with refined logical faculties, and I'd like to take a step towards changing that. This series is an attempt to learn the scientific process and to develop the right temperament for breaking down a complex problem and digging deep with an investigative lens. I'll do it with the help of authors who have tried to understand perhaps the most popular, and certainly one of the most curious, black-box problems: artificial intelligence.

> We've created AI in our image, as God hath created us in His.

​	Yet despite having created a whole new, digital form of intelligence, and despite all the progress in AI (especially over the past decade), our understanding of how each cog in the machine works, and how it interacts with the others, remains faaaar from giving us a satisfactory picture, let alone a complete one.

​	The cogs and their interactions, though, are vast in number and diverse in function. So I've decided to approach this challenging task with a bit of whimsy: without a rigid structure, and without the overwhelm of having to choose the ideal starting point. 

---
## Foundations

Contemporary state-of-the-art models have several modules, each with its own set of components:

| Modules         | Techniques                                       |
| --------------- | ------------------------------------------------ |
| Architecture    | Transformer, Multi Layer Perceptron              |
| Learning        | Self-supervised learning, Reinforcement Learning |
| Optimization    | SGD, Adam, Backpropagation                       |
| Representations | Embeddings, Latent Spaces                        |
| Memory          | RAG, Associative Memory                          |
| Reasoning       | Planning, Search, Tool Use                       |
| Generation      | Autoregressive Models, Diffusion                 |
| Modality        | Vision, Audio, Text, Video                       |

It is the collective strengths of these components, and the ways in which they interact, that give rise to the contemporary form of intelligence. 

Yet, even more than a decade ago, we could observe impressive capabilities emerging from a much simpler set of components — the very foundations upon which much of today's machinery is built: Neural Networks, Gradient Descent, and Backpropagation. In order to better understand intelligence, it's necessary to understand these first.

---
## Setup

> Andrew Saxe Et Al- 2014, 'Exact solutions to the nonlinear dynamics of learning in deep linear neural networks'

With this notion in mind, I decided to start with Saxe's 2014 paper. The paper addresses several fundamental questions:
- What sets the timescales of learning? Why does a network learn somethings slowly and others quickly?
- How does depth affect training? Would adding layers make learning slower?
- Does greedy unsupervised pre-training help? If so, when? 
- Do the final representations depend on data?

Even with the complexities of modern generative models stripped away, understanding how a neural network works remains challenging, largely because of the nonlinearities involved. Saxe et al. recognized this and chose to begin with deep linear neural networks instead.

This simplification makes the learning dynamics easier to work with, allowing us to move difficult computations from the realm of numerical experimentation to analytical solutions — something we can work through with pen and paper.

​	"This 2014 paper studied a stripped-down kind of neural network simple enough that the researchers could work out exactly, how it learns. They found that it learns the clearest, most common patterns in its data first and the subtler ones later. Consequently, learning progresses in sudden bursts, separated by long stretches where the network appears to make little progress. They also showed that a network's initial conditions influence how quickly different patterns are learned, providing insights that contributed to improved weight initialization strategies."
​	​	​	​	​	​	​	​	​	​	​	​	​	​	​	​	- Claude

---
