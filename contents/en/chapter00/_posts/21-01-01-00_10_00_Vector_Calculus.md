---
layout: post
title: "00-10 Vector Calculus"
chapter: '00'
order: 10
owner: Course Team
lang: en
categories:
- chapter00
lesson_type: required
---

Conservation of heat, fluid flow, electrostatics, and wave propagation are all written in the language of **vector calculus**. Operators such as **gradient, divergence, curl, and the Laplacian** connect local differential laws directly to global balance equations via the **Divergence Theorem** and **Green's identities**.

## Key Ideas: Four Pillars of Vector Calculus for PDEs

1. **Gradient, Divergence, and Curl:**
   For scalar $$u$$ and vector field $$\mathbf{F} = (F_1, F_2, F_3)$$:
   $$\nabla u = (u_x, u_y, u_z)$$, $$\nabla \cdot \mathbf{F} = F_{1,x} + F_{2,y} + F_{3,z}$$, and $$\nabla \times \mathbf{F}$$ measures local rotation.
2. **The Laplacian $$\Delta u = \nabla \cdot (\nabla u)$$:**
   In Cartesian coordinates, $$\Delta u = u_{xx} + u_{yy} + u_{zz}$$, governing diffusion ($$u_t = \alpha \Delta u$$), waves ($$u_{tt} = c^2 \Delta u$$), and equilibrium ($$\Delta u = 0$$).
3. **Divergence Theorem (Gauss):**
   On a bounded region $$\Omega$$ with smooth boundary $$\partial\Omega$$ and outward unit normal $$\mathbf{n}$$,
   $$\iiint_\Omega (\nabla \cdot \mathbf{F})\,dV = \iint_{\partial\Omega} \mathbf{F} \cdot \mathbf{n}\,dS.$$
4. **Green's Identities (Integration by Parts in Higher Dimensions):**
   Applying the Divergence Theorem to $$v\nabla u$$ gives Green's first and second identities—the single most important algebraic tool for deriving weak formulations, uniqueness proofs, and Green's functions.

## Objectives
- Derive the heat equation from Fourier's law and the Divergence Theorem.
- Apply Green's first identity to prove uniqueness of solutions to Poisson's equation with Dirichlet boundary conditions.
- Transform the Laplacian cleanly into polar/spherical coordinates when domain symmetry allows.

## Formal Identities

**Green's First Identity:** For $$u \in C^2(\overline{\Omega})$$ and $$v \in C^1(\overline{\Omega})$$,

$$
\iiint_\Omega v\,\Delta u\,dV = \iint_{\partial\Omega} v\,\frac{\partial u}{\partial n}\,dS - \iiint_\Omega \nabla v \cdot \nabla u\,dV.
$$

**Green's Second Identity:** Swapping $$u$$ and $$v$$ and subtracting gives

$$
\iiint_\Omega (v\,\Delta u - u\,\Delta v)\,dV = \iint_{\partial\Omega} \left(v\,\frac{\partial u}{\partial n} - u\,\frac{\partial v}{\partial n}\right)dS.
$$

**Laplacian in Polar Coordinates $$(r, \theta)$$:**

$$
\Delta u = u_{rr} + \frac{1}{r} u_r + \frac{1}{r^2} u_{\theta\theta}.
$$

## Worked Examples

### Example 1: Deriving the 3D Heat Equation
By Fourier's law, heat flux is $$\mathbf{q} = -k \nabla u$$ (heat flows from hot to cold). Conservation of thermal energy over any fixed volume $$\Omega$$ states:

$$
\frac{d}{dt}\iiint_\Omega c\rho\,u\,dV = -\iint_{\partial\Omega} \mathbf{q} \cdot \mathbf{n}\,dS = -\iiint_\Omega \nabla \cdot \mathbf{q}\,dV = \iiint_\Omega k\,\Delta u\,dV.
$$

Since $$\Omega$$ is arbitrary, the integrands match pointwise: $$u_t = \alpha\,\Delta u$$ where $$\alpha = k/(c\rho)$$.

### Example 2: Uniqueness for Poisson's Equation
Suppose $$-\Delta u_1 = f$$ and $$-\Delta u_2 = f$$ in $$\Omega$$ with $$u_1 = u_2 = g$$ on $$\partial\Omega$$. Set $$w = u_1 - u_2$$. Then $$-\Delta w = 0$$ in $$\Omega$$ and $$w = 0$$ on $$\partial\Omega$$. By Green's first identity with $$u = v = w$$:

$$
\iiint_\Omega \lvert \nabla w \rvert^2\,dV = \iint_{\partial\Omega} w\frac{\partial w}{\partial n}\,dS - \iiint_\Omega w\,\Delta w\,dV = 0.
$$

Therefore $$\nabla w \equiv 0$$ in $$\Omega$$; combined with $$w = 0$$ on $$\partial\Omega$$, this forces $$w \equiv 0$$, so $$u_1 \equiv u_2$$.

## Common Misconceptions
- **Forgetting the outward sign in the Divergence Theorem:** Outward flux is $$\mathbf{F} \cdot \mathbf{n}$$; for energy conservation, inward heat flow carries a minus sign ($$-\mathbf{q} \cdot \mathbf{n}$$).
- **Applying $$\Delta u = u_{rr} + u_{\theta\theta}$$ in polar coordinates:** Missing the geometric terms $$\frac{1}{r}u_r$$ and $$\frac{1}{r^2}$$ breaks rotational invariance.

## Applications
Vector calculus directly underpins **heat/wave/Laplace PDE derivations**, **energy uniqueness proofs**, **finite element weak formulations**, and **boundary integral / Green's function methods**.

## Summary
- Gradient, divergence, curl, and the Laplacian translate physical laws into PDEs.
- The Divergence Theorem turns surface fluxes into volume divergences.
- Green's identities act as multidimensional integration by parts, powering uniqueness proofs and weak formulations.
