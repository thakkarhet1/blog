---
layout: post
title: Eigen Decomposition
date: '2025-08-14 17:00:16'
obsidian_sync: true
obsidian_source: History/00-Here/Domains/Mathematics/Eigen Decomposition.md
section: Mathematics
tags:
- mathematics
- linear-algebra
---

[Linear Algebra]({% post_url 2025-08-12-linear-algebra %})Eigenvectors origin case study
Part 1: https://www.youtube.com/watch?v=mhy-ZKSARxI&t=188s

Mathematically, for a square $$m x m$$ matrix A, if there exists a vector v, such that $$Av = \lambda v$$ :

Where v is a vector that remains on the same line in the output space, after the transformation, as in the input space before, and is merely scaled by a value $$\lambda$$.

Here $$\lambda$$ is the eigenvalue and $$v$$ is the eigenvector.

Then, the matrix $$A$$ can be represented as: $$A = V  \Lambda V^-1$$ 
Where:
- V is the matrix of eigenvectors.
- Λ is the diagonal matrix of eigenvalues.
- V-1 is the inverse of the matrix.

The eigenvectors of symmetric matrix are perpendicular to each other.
If we normalise these eigenvectors and package them onto a matrix, we get an orthogonal matrix.

(An orthogonal matrix represents rotation/reflection,
A diagonal matrix represents scaling or shearing)

### Intuition:

> Finding special directions (eigenvectors) where the system “decouples” — one parameter fully describes behaviour in that direction, independent from the others.

## Related
Eigenvectors: Origin Case Study  Singular Value Decomposition  [Linear Algebra]({% post_url 2025-08-12-linear-algebra %})
