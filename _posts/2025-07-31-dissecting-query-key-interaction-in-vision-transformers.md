---
layout: post
title: Dissecting Query-Key Interaction in Vision Transformers
date: '2025-07-31 22:30:52'
obsidian_sync: true
obsidian_source: History/00-Here/Projects/Kempner/Dissecting Query-Key Interaction
  in Vision Transformers.md
tags:
- deep-learning
- attention
- transformers
- interpretability
---

#### Abstract

- Self attention works usually on the principle of attending to similar embeddings, however, dissimilar token attending could be nice too.
- Paper used SVD to investigate what's going on in the keys and values of a ViT.
- Findings: Early layers attend more to similar tokens, late layers to dissimilar ones.
- Details of the heads and what's going on in terms of "where is attention concentrated", i.e., attention between objects, between parts of an object, etc., are interpretable.

*(embedded: Screenshot 2025-08-02 at 1.24.13 PM)*

ViT layer x head y mode z
red channel = left SV = query
blue channel = right SV = key
#### Introduction

- 

## Related
Attention  Singular Value Decomposition  Attention Maps  [BERT]({% post_url 2025-11-13-bert %})
