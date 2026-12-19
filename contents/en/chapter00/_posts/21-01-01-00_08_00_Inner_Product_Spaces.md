---
layout: post
title: "00-08 Inner Product Spaces"
chapter: '00'
order: 8
owner: Course Team
lang: en
categories:
- chapter00
lesson_type: optional
---

Why do Fourier series, Legendre polynomials, and Sturm–Liouville eigenfunctions let us decompose complicated solutions of PDEs into effortless sums of simple modes? Because they live in an **inner product space**, where a generalized dot product brings **angles, orthogonality, and orthogonal projection** into infinite-dimensional function spaces.

## Key Ideas: Four Pillars of Inner Product & Hilbert Spaces

1. **Inner Product Axioms $$\langle \cdot, \cdot \rangle$$:**
   An inner product generalizes the dot product in $$\mathbb{R}^n$$ via linearity (conjugate-linear in the second slot over $$\mathbb{C}$$), conjugate symmetry, and positive definiteness.
2. **Cauchy–Schwarz Inequality & Induced Norm:**
   Every inner product satisfies $$\lvert \langle x, y \rangle \rvert \le \lVert x \rVert\,\lVert y \rVert$$ with $$\lVert x \rVert = \sqrt{\langle x, x \rangle}$$, and obeys the parallelogram law $$\lVert x + y \rVert^2 + \lVert x - y \rVert^2 = 2(\lVert x \rVert^2 + \lVert y \rVert^2)$$.
3. **Orthogonality & Best Approximation:**
   Two vectors are **orthogonal** when $$\langle x, y \rangle = 0$$. For any orthonormal set $$\{e_k\}$$, the best $$L^2$$ approximation of $$f$$ in $$\operatorname{span}\{e_1, \dots, e_N\}$$ is the orthogonal projection $$\sum_{k=1}^N \langle f, e_k \rangle e_k$$.
4. **Hilbert Spaces:**
   A complete inner product space is a **Hilbert space**. The canonical example in PDEs is $$L^2([a, b])$$ with $$\langle f, g \rangle = \int_a^b f(x)\overline{g(x)}\,dx$$ (or weighted $$L^2_w$$ in Sturm–Liouville theory).

## Objectives
- Check whether a bilinear/sesquilinear pairing defines an inner product.
- Use orthogonality to compute generalized Fourier coefficients directly without solving coupled linear systems.
- Apply Bessel's inequality and Parseval's identity to assess energy and convergence of eigenfunction expansions.

## Formal Definitions

On a real vector space $$V$$, an **inner product** $$\langle \cdot, \cdot \rangle: V \times V \to \mathbb{R}$$ satisfies for all $$x, y, z \in V$$ and $$\alpha, \beta \in \mathbb{R}$$:

$$
\begin{aligned}
&\text{(I1) } \langle x, x \rangle \ge 0,\quad \langle x, x \rangle = 0 \iff x = 0,\\
&\text{(I2) } \langle x, y \rangle = \langle y, x \rangle,\\
&\text{(I3) } \langle \alpha x + \beta y, z \rangle = \alpha \langle x, z \rangle + \beta \langle y, z \rangle.
\end{aligned}
$$

(Over $$\mathbb{C}$$, (I2) becomes $$\langle x, y \rangle = \overline{\langle y, x \rangle}$$.)

For an orthonormal family $$\{e_k\}_{k=1}^\infty$$ in a Hilbert space $$H$$:
- **Bessel's inequality:** $$\sum_{k=1}^\infty \lvert \langle f, e_k \rangle \rvert^2 \le \lVert f \rVert^2$$.
- **Parseval's identity** (when $$\{e_k\}$$ is a complete orthonormal basis): $$\sum_{k=1}^\infty \lvert \langle f, e_k \rangle \rvert^2 = \lVert f \rVert^2$$.

## Worked Examples

### Example 1: Orthogonality of Sine Modes on $$[0, \pi]$$
In $$L^2([0, \pi])$$ with $$\langle f, g \rangle = \int_0^\pi f(x) g(x)\,dx$$, let $$e_n(x) = \sqrt{\frac{2}{\pi}}\sin(nx)$$ for $$n = 1, 2, \dots$$. Using the product-to-sum identity,

$$
\langle e_m, e_n \rangle = \frac{1}{\pi}\int_0^\pi \bigl[\cos((m-n)x) - \cos((m+n)x)\bigr]\,dx = \delta_{mn}.
$$

Thus $$\{e_n\}$$ is orthonormal, and the Fourier sine coefficient of any $$f \in L^2([0,\pi])$$ is simply $$b_n = \langle f, e_n \rangle = \sqrt{\frac{2}{\pi}}\int_0^\pi f(x)\sin(nx)\,dx$$.

### Example 2: Weighted Inner Product for Bessel Functions
In Sturm–Liouville problems with weight function $$w(x) > 0$$, the appropriate inner product is

$$
\langle f, g \rangle_w = \int_a^b f(x) g(x)\,w(x)\,dx.
$$

For Bessel's equation on $$[0, 1]$$, $$w(x) = x$$, so eigenfunctions $$J_\nu(\alpha_m x)$$ and $$J_\nu(\alpha_n x)$$ (with $$J_\nu(\alpha_k)=0$$) are orthogonal with respect to $$\int_0^1 f(x)g(x)x\,dx$$.

## Common Misconceptions
- **Every norm comes from an inner product:** False. Norms like $$\lVert \cdot \rVert_1$$ and $$\lVert \cdot \rVert_\infty$$ violate the parallelogram law and therefore have no inner product.
- **Orthogonal functions are always orthogonal under unweighted integration:** In Sturm–Liouville theory, always include the weight function $$w(x)$$.

## Applications
Inner product and Hilbert spaces are the backbone of **Fourier series**, **Sturm–Liouville theory**, **separation of variables** for heat/wave/Laplace equations, and **weak formulations** of elliptic PDEs (Lax–Milgram theorem).

## Summary
- Inner products equip vector spaces with angles, orthogonality, and projection.
- A complete inner product space is a **Hilbert space** (e.g., $$L^2$$ and $$L^2_w$$).
- Orthogonality turns series expansion into decoupled one-dimensional coefficient integrals.
