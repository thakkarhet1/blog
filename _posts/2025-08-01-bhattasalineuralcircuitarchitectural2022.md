---
layout: post
title: Neural Circuit Architectural Priors for Embodied Control
date: '2025-08-01 20:04:00'
obsidian_sync: true
obsidian_source: History/03-Annotations/bhattasaliNeuralCircuitArchitectural2022.md
tags:
- c-elegans
- neuroscience
- deep-learning
- reinforcement-learning
---

### Neural Circuit Architectural Priors for Embodied Control
###### (2022) - Nikhil X. Bhattasali, Anthony M. Zador, Tatiana A. Engel

### Abstract

{% raw %}
```
"Artificial neural networks for motor control usually adopt generic architectures like fully connected MLPs. While general, these tabula rasa architectures rely on large amounts of experience to learn, are not easily transferable to new bodies, and have internal dynamics that are difficult to interpret. In nature, animals are born with highly structured connectivity in their nervous systems shaped by evolution; this innate circuitry acts synergistically with learning mechanisms to provide inductive biases that enable most animals to function well soon after birth and learn efficiently. Convolutional networks inspired by visual circuitry have encoded useful biases for vision. However, it is unknown the extent to which ANN architectures inspired by neural circuitry can yield useful biases for other AI domains. In this work, we ask what advantages biologically inspired ANN architecture can provide in the domain of motor control. Specifically, we translate C. elegans locomotion circuits into an ANN model controlling a simulated Swimmer agent. On a locomotion task, our architecture achieves good initial performance and asymptotic performance comparable with MLPs, while dramatically improving data efficiency and requiring orders of magnitude fewer parameters. Our architecture is interpretable and transfers to new body designs. An ablation analysis shows that constrained excitation/inhibition is crucial for learning, while weight initialization contributes to good initial performance. Our work demonstrates several advantages of biologically inspired ANN architecture and encourages future work in more complex embodied control."

```
{% endraw %}

### Highlights

<span class="customZot-Yellow-Highlight">In nature, animals are born with highly structured connectivity in their nervous systems shaped by evolution; this innate circuitry acts synergistically with learning mechanisms to provide inductive biases that enable most animals to function well soon after birth and learn efficiently.</span> 
[Page ](zotero://open-pdf/library/items/SU4VE3TV?page=&annotation=IBWWEN72)
<span class="customZot-Green-Highlight">ur architecture is interpretable and transfers to new body designs.</span> 
[Page ](zotero://open-pdf/library/items/SU4VE3TV?page=&annotation=WGITH8T6)
<span class="customZot-Yellow-Highlight">n ablation analysis shows that constrained excitation/inhibition is crucial for learning, while weight initialization contributes to good initial performance.</span> 
[Page ](zotero://open-pdf/library/items/SU4VE3TV?page=&annotation=6ZID567A)
<span class="customZot-Magenta-Highlight">1 Introduction</span> 
[Page ](zotero://open-pdf/library/items/SU4VE3TV?page=&annotation=VWE7HQ3H)
<span class="customZot-Yellow-Highlight">n some cases, this innate circuitry confers abilities with little or no learning; in others, it guides the learning process by providing strong inductive biases</span> 
[Page ](zotero://open-pdf/library/items/SU4VE3TV?page=&annotation=JR9JLPQ2)
<span class="customZot-Purple-Highlight">The connectivity of neural circuits is often highly structured and sparse [Luo, 2021], in sharp contrast to the all-to-all connectivity of MLPs.</span> 
[Page 2](zotero://open-pdf/library/items/SU4VE3TV?page=2&annotation=W972Y5Z2)
<span class="customZot-Purple-Highlight">Moreover, evolution has progressively built more advanced abilities on lower-level circuits, leveraging modular structure to transfer existing working designs to new animal bodies [Cisek, 2019, Merel et al., 2019b].</span> 
[Page 2](zotero://open-pdf/library/items/SU4VE3TV?page=2&annotation=UALRL5VV)
<span class="customZot-Magenta-Highlight">2 Related Work</span> 
[Page 2](zotero://open-pdf/library/items/SU4VE3TV?page=2&annotation=JKWWYI4A)
*(embedded: image-4-x95-y506)* [View on page 4](zotero://open-pdf/library/items/SU4VE3TV?page=4)
<span class="customZot-Yellow-Highlight">Nematode Body The nematode body is a 1 mm long, 50 μm diameter tapered cylinder (Figure 1A). It is made up of 959 somatic cells, of which 302 are neurons comprising the nervous system, of which 75 are motor neurons that innervate the 95 body wall muscles distributed along the body. Forward and backward thrust is produced via alternating dorsal-ventral muscle contraction waves propagating down the body in the direction opposite to the direction of motion. Steering is produced by differential activation of the 20 anterior muscles in the head and neck [Gjorgjieva et al., 2014].</span> 
[Page 4](zotero://open-pdf/library/items/SU4VE3TV?page=4&annotation=N6S6HLLZ)
<span class="customZot-Yellow-Highlight">Muscle wave propagation, oscillation, steering, and speed control are coordinated by a highly stereotyped, modular, and repeated microcircuit. B neurons sense bending in the previous module and excite ipsilateral muscles, while inhibiting contralateral muscles via D neurons. Intrinsic oscillations in B neurons initiate waves. SMB neurons bias head/neck muscles for steering. AVB attenuates all B neurons via gap junctions for speed control.</span> 
[Page 4](zotero://open-pdf/library/items/SU4VE3TV?page=4&annotation=7SQTGAFX)
<span class="customZot-Magenta-Highlight">inhibitory weigh</span> 
[Page 4](zotero://open-pdf/library/items/SU4VE3TV?page=4&annotation=M96AL6LF)
<span class="customZot-Green-Highlight">While proprioception-only circuits (with oscillators ablated) are capable of producing small waves on its own, oscillators are used initiate and entrain larger waves [Gjorgjieva et al., 2014].</span> 
[Page 4](zotero://open-pdf/library/items/SU4VE3TV?page=4&annotation=35G2SGNR)
<span class="customZot-Yellow-Highlight">Moreover, it is unique in that its connectome, i.e. wiring diagram, has been completely mapped [Hall and Altun, 2008].</span> 
[Page 4](zotero://open-pdf/library/items/SU4VE3TV?page=4&annotation=B4K2RAJ5)
<span class="customZot-Purple-Highlight">ow (Figure 1B). For an in-depth treatment, refer to Gjorgjieva et al. [2014] and Wen et al. [2018].</span> 
[Page 4](zotero://open-pdf/library/items/SU4VE3TV?page=4&annotation=89XFJN2S)
<span class="customZot-Green-Highlight">These oscillators were long believed to only reside in the head and neck, but recently work has shown them to in fact also be present in the body as there is intrinsic oscillatory activity within the B neurons themselves [Wen et al., 2018].</span> 
[Page 4](zotero://open-pdf/library/items/SU4VE3TV?page=4&annotation=4FR67SKU)
![]({{ '/assets/obsidian/image-5-x95-y542.png' | relative_url }}) [View on page 5](zotero://open-pdf/library/items/SU4VE3TV?page=5)
<span class="customZot-Yellow-Highlight">Steering is generated by the differential activation of SMB neurons biasing the head and neck muscles to bend dorsally or ventrally [Izquierdo and Beer, 2015].  Speed control is coordinated by the AVB command neuron, which is connected through gap junctions with all B neurons. When AVB is low, the resting membrane potentials of B neurons are hyperpolarized to prevent activation; when AVB is high, B neurons are free to activate.</span> 
[Page 5](zotero://open-pdf/library/items/SU4VE3TV?page=5&annotation=FVV4D5RS)
<span class="customZot-Yellow-Highlight">The components are fully differentiable and therefore compatible with backpropagation-based learning algorithms, though not restricted to them.</span> 
[Page 5](zotero://open-pdf/library/items/SU4VE3TV?page=5&annotation=N4UZWIX6)
<span class="customZot-Green-Highlight">Oscillators serve as internal drivers of activity, exemplifying the fact (less appreciated within the ML community) that neural circuits are not exclusively driven by external inputs from the environment</span> 
[Page 5](zotero://open-pdf/library/items/SU4VE3TV?page=5&annotation=XH2CHHJG)
<span class="customZot-Green-Highlight">Unlike the standard ANN model, however, we constrain synaptic weights by a sign constraint function c(w). This is done to reflect that in biological circuits a primary characteristic of a synapse is whether it is excitatory or inhibitory. In the standard model, synapses are initialized with random signs and are free to change during learning. We argue that constrained excitation/inhibition is fundamental for interpreting and modeling the logic of neural circuits, and we show in the ablation analysis that they are critical for learning in our architecture (Section 4.5).</span> 
[Page 5](zotero://open-pdf/library/items/SU4VE3TV?page=5&annotation=8WRFUXCV)
![]({{ '/assets/obsidian/image-6-x87-y443.png' | relative_url }}) [View on page 6](zotero://open-pdf/library/items/SU4VE3TV?page=6)
<span class="customZot-Purple-Highlight">We use square wave generators acting in anti-phase.</span> 
[Page 6](zotero://open-pdf/library/items/SU4VE3TV?page=6&annotation=8WJXNBR8)
<span class="customZot-Purple-Highlight">For steering, SMB outputs are modeled as a right turn signal r ∈ [0, 1] and a left turn signal l ∈ [0, 1], which serve as additional excitatory inputs to first module B neurons bd1 and bv1, respectively.</span> 
[Page 6](zotero://open-pdf/library/items/SU4VE3TV?page=6&annotation=EAB66T5M)
<span class="customZot-Green-Highlight">Swimmer Body The Swimmer agent has an articulated body with N joints connecting N + 1 links (Figure 3A). Its movement is entirely within the xy-plane. Thrust is generated by the links pushing against the surrounding fluid, e.g. simulated via a high-Reynolds fluid drag model [Todorov et al., 2012]. The observation space consists of normalized joint positions q ∈ [−1, 1]N between joint limits. The action space consists of normalized joint accelerations q ̈ ∈ [−1, 1]N between maximum acceleration counterclockwise and clockwise, respectively.</span> 
[Page 6](zotero://open-pdf/library/items/SU4VE3TV?page=6&annotation=DPHI66CH)
<span class="customZot-Green-Highlight">Swimmer Network Architecture Our NCAP architecture is best explained visually (Figure 3B).  For muscle wave propagation, signals are integrated in B neurons and muscles; D neurons mainly serve to convert opposite-side B neuron signals from excitatory to inhibitory, and their role can be replicated directly in the muscle integrator units. We model N modules to control each of the N joints. For a particular module 1 ≤ i ≤ N , the previous module joint position qi−1 is split into dorsal  qd  i−1 ∈ [0, 1] and ventral qv  i−1 ∈ [0, 1] components, in order to mirror signals from proprioceptive stretch receptors that are sensitive to bending on one side. B neurons are modeled as integrator units with outputs bd  i and bv  i , which receive same-side excitatory proprioceptive inputs. Muscles are  modeled as integrator units with outputs md  i and mv  i , which receive same-side (ipsilateral) excitatory B neuron input as well as opposite-side (contralateral) inhibitory B neuron input. Finally, the joint acceleration q ̈i is calculated from dorsal and ventral muscle outputs, which act antagonistically.</span> 
[Page 6](zotero://open-pdf/library/items/SU4VE3TV?page=6&annotation=J245J9WU)
<span class="customZot-Purple-Highlight">For speed control, AVB outputs are modeled as a speed signal s ∈ [0, 1]. To approximate the effect of gap junctions, such that s = 0 represents stopping and s = 1 represents maximum speed, 1 − s serves as an additional inhibitory input to all B neurons.</span> 
[Page 6](zotero://open-pdf/library/items/SU4VE3TV?page=6&annotation=T9Z8X5YC)
<span class="customZot-Green-Highlight">Learning Formalization We consider an agent formalized as a policy function πθ(at|st) that maps states st to actions at, and which is represented by an ANN parameterized by weights θ with our architecture described in Section 3.3. We consider the standard agent-environment interaction model formalized as a Markov Decision Process (MDP). At every timestep t, the agent in state st takes an action according to its policy at ∼ πθ(at|st), receives a reward rt, and transitions to a new state st+1. Policy parameters θ are optimized to maximize the discounted return ∑T  t=0 γtrt, where  T is the horizon of the episode, and 0  γ ≤ 1 is the discount factor</span> 
[Page 7](zotero://open-pdf/library/items/SU4VE3TV?page=7&annotation=JNR8BTSU)
<span class="customZot-Purple-Highlight">We train the agent to swim using shaped rewards proportional to swimming speed (Appendix A.1).</span> 
[Page 7](zotero://open-pdf/library/items/SU4VE3TV?page=7&annotation=RUWASE8R)
<span class="customZot-Purple-Highlight">Learning Algorithms We compare backpropagation-based RL algorithms (PPO, DDPG) and a derivative-free ES algorithm (OpenAI-ES) for tuning parameters in the architecture (Appendix A.2).</span> 
[Page 7](zotero://open-pdf/library/items/SU4VE3TV?page=7&annotation=PYEQF2J6)
<span class="customZot-Green-Highlight">The swim task aims to test the agent’s ability to swim forwards at a desired speed. It returns a smooth reward that is 0 when stopped or moving backwards, and rises linearly to and saturates at 1 when swimming at the desired speed.</span> 
[Page 15](zotero://open-pdf/library/items/SU4VE3TV?page=15&annotation=6PCVR2RT)

## Related
C. elegans  [Forward Euler Integration]({% post_url 2025-07-31-forward-euler-integration %})
