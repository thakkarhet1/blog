---
layout: post
title: Transpose of a Matrix
date: '2025-08-12 21:30:15'
obsidian_sync: true
obsidian_source: History/00-Here/Domains/Mathematics/Transpose of a Matrix.md
section: Mathematics
tags:
- mathematics
- linear-algebra
---

Basis The Four Fundamental Subspaces- Dual space POV [The Four Fundamental Subspaces]({% post_url 2025-08-09-the-four-fundamental-subspaces %})

*(embedded: Screenshot 2025-08-12 at 10.02.28 PM)*

- $$\alpha$$ here is the measurement device in a different basis space(output space).
- $$\alpha ^ *$$ is the measurement device moved to the input basis space.

All spaces have a dual space.
For Euclidean spaces: 

By the Riesz Representation Theorem (in Euclidean space), every functional can be written as a **dot product** with some vector in $$\mathbb{R}^m$$, so in finite dimensions:
    $$(\mathbb{R}^m)^* \cong \mathbb{R}^m$$
    This means the dual of the column space is basically the **space of all row vectors** that can “measure” vectors in the column space.

So, the pseudo-inverse of A = transpose of A.

Which is why, we can just use the transpose as a "topple the matrix" function with little consequence.
I.e., There's an underlying assumption that in a euclidean space, the co-vectors(the change of space/grid lines) from the input space domain(row space), is roughly the same as the vectors(change in vectors) from the output space domain(column space) 

## Related
Dual Space POV  [The Four Fundamental Subspaces]({% post_url 2025-08-09-the-four-fundamental-subspaces %})  [Eigen Decomposition]({% post_url 2025-08-14-eigen-decomposition %})
