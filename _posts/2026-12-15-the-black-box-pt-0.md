---
layout: post
title: The Black-box pt.0
date: '2026-12-15 21:56:58'
obsidian_sync: true
obsidian_source: Blogs/The Black-box pt.0.md
section: Blogs
---

---
### An Introduction

I have always romanticised intellect. I grew up loving books, shows and other content with a protagonist who solves everything with wit. Sherlock Holmes, Birbal from Akbar-Birbal, and Frederick from the Five Find-Outers mysteries were all my heroes growing up.

Though I enjoy the genre, I don't consider myself someone with refined logical faculties, and I'd like to take a step towards changing that. This series is an attempt to learn how scientific inquiry unfolds and to develop the right temperament for breaking down a complex problem. I'll do it with the help of authors who have tried to understand perhaps the most popular and certainly a very curious black-box problem: artificial intelligence.

---
### The Problem

Despite creating a whole new digital form of intelligence and making substantial progress—especially over the past decade—we remain **faaaar** from understanding how each cog in the machine works and interacts with the others. 

> "It is so black a black box, that we don't even know if it's a black box"
> 
>- a wise man maybe


![]({{ '/assets/obsidian/img-2828.jpg' | relative_url }})


Contemporary state-of-the-art models have several modules, each with its own set of components. Different types of model architectures, learning strategies, memory modules, etc. These components and their interactions are vast in numbers and diverse in function. Yet it is precisely this-their collective strength and the ways in which they interact-that gives rise to artificial intelligence. 

Even more than a decade ago, we could observe impressive capabilities emerging from a much simpler set of components — the very foundations upon which much of today's machinery is built: Neural Networks, Gradient Descent, and Backpropagation. In order to better understand intelligence, it is necessary to understand these first.

> "Descent deez balls"
> 
>- the wise man, yet again

As a prerequisite, please refer to the works of 3blue1brown to get an intuitive understanding of neural networks and how they work: [Link](https://youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi&si=Xw9Hq_o2Fzurw4Kw)

---
### Saxe et al 2014

I would like to build this series around two questions:

1. How has research shaped our understanding of artificial intelligence?
2. What can foundational papers teach us about the way scientists think?​

With this notion in mind, I decided to start with the following paper from 2014:

"Andrew Saxe Et Al- 2014, 'Exact solutions to the nonlinear dynamics of learning in deep linear neural networks'"

The paper addresses several fundamental questions:
- What sets the timescales of learning? Why does a network learn somethings slowly and others quickly?
- How does depth affect training? Would adding layers make learning slower?
- Does greedy unsupervised pre-training help? If so, when? 
- Do the final representations depend on data or on the model?

Even with the complexities of modern generative models stripped away, understanding how a neural network works remains challenging, largely because of the nonlinearities involved. Saxe et al. recognized this and chose to begin with deep linear neural networks instead.

![]({{ '/assets/obsidian/img-2826.jpg' | relative_url }})


> "My brain too is a complex system. An inferiority complex system."
> 
> - the self aware wise man

This simplification makes the learning dynamics easier to work with, allowing us to move difficult computations from the realm of numerical experimentation to analytical solutions — something we can work through with pen and paper.

---
### Results Overview:

This 2014 paper studied a stripped-down kind of neural network simple enough that the researchers could work out exactly how it learns. 
- They found that it learns the clearest, most common patterns in its data first and the subtler ones later.
- Consequently, learning progresses in sudden bursts, separated by long stretches where the network appears to make little progress.
- They also showed that a network's initial conditions influence how quickly different patterns are learned, providing insights that contributed to improved weight initialization strategies.

---

More on how they reach these foundational conclusions, in the next part

> "And I'll tell you all about it when I see you again"
> 
>- the wiz man

![]({{ '/assets/obsidian/img-2824.jpg' | relative_url }})


---
