---
layout: post
title: Linear Algebra
date: '2025-08-12 06:54:07'
obsidian_sync: true
obsidian_source: History/00-Here/Domains/Mathematics/Linear Algebra.md
section: Mathematics
tags:
- mathematics
- linear-algebra
---

For a 2x3 Matrix A, where the matrix represents a transformation:
- The columns represents the co-ordinates where each basis vector landed in the output space $$R^2$$(two dimensional here).
- And the rows represent the coefficients from the input space ($$R^3$$) that can be used in order to transform said vector(s). Think: dot product.
	- Each **row** of A is a **pattern, direction, or filter** in the input space.
	- Think of each row value as weights on the patterns(i.e. look at this dimension pattern this much.)
	- Rows might have no meaning to humans without the input space getting a dedicated meaning
- The dimensions also tell us that the converted vectors were previously present in a three dimensional system and are now converted to a two dimensional system.

For AB = X, where B is a 3x1 vector, transformed by A (2x3), to X finally (2x1):
- Observation: We took a 3d vector and converted it to a 2d vector.
- It's a linear transformation: Weights x Input = Output.

## Related
Basis  [Eigen Decomposition]({% post_url 2025-08-14-eigen-decomposition %})  [The Four Fundamental Subspaces]({% post_url 2025-08-09-the-four-fundamental-subspaces %})  Singular Value Decomposition  [Transpose of a Matrix]({% post_url 2025-08-12-transpose-of-a-matrix %})
