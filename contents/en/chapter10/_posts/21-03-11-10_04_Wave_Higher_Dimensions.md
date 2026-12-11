---
layout: post
title: "10-04 Wave Equation in Higher Dimensions"
chapter: '10'
order: 4
owner: Course Team
lang: en
categories:
- chapter10
lesson_type: required
---

Clap your hands in an open field (3D) and the sound arrives as a crisp snap followed by dead silence. Now drop a pebble into a still pond (2D) and watch: after the leading circular crest passes a floating leaf, the leaf keeps bobbing up and down in a lingering tail! Why does 3D space transmit crisp, echo-free speech and radio signals, whereas 2D flatland would leave every spoken word smeared in a muddled afterglow?

The answer is **Huygens' Principle**, one of the deepest dimensional surprises in mathematical physics: Kirchhoff's formula in 3D depends *only* on the spherical surface $$ \vert \mathbf{y} - \mathbf{x}\vert  = ct $$, whereas Hadamard's method of descent to 2D integrates over the entire filled disk $$ \vert \mathbf{y} - \mathbf{x}\vert  \le ct $$!

## Key ideas: Higher-Dimensional Waves and Huygens' Principle

1. **Multi-Dimensional Laplacian & Rectangular Degeneracy:** On a 2D rectangular membrane $$ [0, a] \times [0, b] $$, separating $$ u_{tt} = c^2(u_{xx} + u_{yy}) $$ yields modes $$ \sin(m\pi x/a)\sin(n\pi y/b) $$ with frequencies $$ \omega_{mn} = c\pi\sqrt{\frac{m^2}{a^2} + \frac{n^2}{b^2}} $$. On a square ($$ a = b $$), distinct pairs like $$ (1, 2) $$ and $$ (2, 1) $$ share the exact same frequency—creating *degenerate* nodal patterns (Chladni figures)!
2. **Spherical Symmetry Reduction (3D Reduces to 1D!):** For a radially symmetric 3D wave $$ u(r, t) $$, setting $$ w(r, t) = r\,u(r, t) $$ transforms $$ u_{tt} = c^2\left(u_{rr} + \frac{2}{r}u_r\right) $$ identically into the 1D wave equation $$ w_{tt} = c^2 w_{rr} $$, revealing the exact $$ 1/r $$ geometric amplitude decay of spherical waves!
3. **Kirchhoff's Formula (3D — Sharp Huygens' Principle):** In $$ \mathbb{R}^3 $$, $$ u(\mathbf{x}, t) $$ depends *solely* on initial data on the thin spherical shell $$ \partial B(\mathbf{x}, ct) $$. Once the trailing edge of a localized pulse passes, $$ u $$ returns to *exact zero*.
4. **Poisson's Formula via Method of Descent (2D — Lingering Tail):** Viewing a 2D wave as a $$ z $$-independent 3D wave projects the spherical shell onto the *entire interior* of the 2D disk $$ B(\mathbf{x}, ct) $$ with kernel $$ \frac{1}{\sqrt{c^2 t^2 - \vert \mathbf{x} - \mathbf{y}\vert ^2}} $$, creating a permanent decaying wake behind every 2D wavefront!

### Worked example: Degenerate Chladni Modes on a Square Membrane and 3D Radial Decay

**Problem:** (a) On a square membrane $$ [0, \pi] \times [0, \pi] $$ with $$ c = 1 $$ and clamped edges, verify that $$ u_{12}(x,y) = \sin(x)\sin(2y) $$ and $$ u_{21}(x,y) = \sin(2x)\sin(y) $$ share the same frequency $$ \omega $$, and find the nodal line of their superposition $$ v(x, y) = u_{12}(x, y) - u_{21}(x, y) $$. (b) Verify directly that $$ u(r, t) = \frac{f(r - ct)}{r} $$ satisfies the 3D radial wave equation $$ u_{tt} = c^2(u_{rr} + \frac{2}{r}u_r) $$.

1. **Compute frequencies and Chladni nodal lines on $$ [0, \pi]^2 $$:**
   - Eigenvalues: $$ \lambda_{12} = 1^2 + 2^2 = 5 $$ and $$ \lambda_{21} = 2^2 + 1^2 = 5 $$, so both vibrate at $$ \omega = \sqrt{5} $$!
   - Factor the superposition $$ v(x, y) = \sin(x)\sin(2y) - \sin(2x)\sin(y) $$ using $$ \sin(2\theta) = 2\sin\theta\cos\theta $$:
     $$ v(x, y) = 2\sin(x)\sin(y)\bigl[\cos(y) - \cos(x)\bigr]. $$
   - Inside $$ (0, \pi)^2 $$, $$ \sin x > 0 $$ and $$ \sin y > 0 $$, so $$ v(x, y) = 0 \iff \cos y = \cos x \iff y = x $$!
   While $$ u_{12} $$ has a horizontal nodal line ($$ y = \pi/2 $$) and $$ u_{21} $$ has a vertical one ($$ x = \pi/2 $$), their equal-frequency combination snaps onto the **diagonal** $$ y = x $$!
2. **Verify the 3D outgoing spherical wave $$ u(r, t) = \frac{f(r - ct)}{r} $$:**
   Let $$ w(r, t) = r u(r, t) = f(r - ct) $$. Compute:
   - $$ w_r = u + r u_r \implies w_{rr} = 2 u_r + r u_{rr} = r\left(u_{rr} + \frac{2}{r}u_r\right) $$.
   - $$ w_{tt} = r u_{tt} $$.
   Since $$ w = f(r - ct) $$ satisfies $$ w_{tt} = c^2 f''(r - ct) = c^2 w_{rr} $$, dividing by $$ r > 0 $$ gives $$ u_{tt} = c^2\left(u_{rr} + \frac{2}{r}u_r\right) $$ identically!

## Learning Objectives

This lesson extends wave analysis to two and three dimensions. Students should understand how geometry affects wave propagation and why radial or domain-specific coordinates become important.

## Prerequisites

Students should know the one-dimensional wave equation, d'Alembert's formula conceptually, and separation of variables on bounded intervals.

## Introduction

![Wave equation in higher dimensions]({{ site.imgurl }}/chapter_img/chapter10/04_wave_higher_dimensions.svg)

Waves in one dimension already show propagation, superposition, and finite speed. In higher dimensions, the same basic PDE ideas remain, but geometry becomes far more important. Disturbances may spread in circles, spheres, or domain-dependent patterns, and symmetry now plays a central role in choosing coordinates and methods.

This lesson is where students begin to see that PDEs are deeply shaped by geometry. The underlying equation may look similar, but the spatial setting changes everything about the natural solution structure.

## Concept in Three Ways

### Intuitive View

A sound pulse emitted from a point in space does not move left and right like a string vibration. It spreads outward in all directions. The shape of that spreading depends on the surrounding geometry.

### Visual View

In two dimensions, a localized wave may expand as a circular front. In three dimensions, it may expand as a spherical shell. Boundaries and obstacles can reshape the wave dramatically.

### Formal View

The higher-dimensional wave equation is
$$ u_{tt}=c^2 \Delta u, $$
where $$ \Delta $$ is the Laplacian in two or three spatial dimensions. The choice of coordinates often depends on domain symmetry, such as Cartesian coordinates for rectangles and radial coordinates for circular or spherical settings.

## Why Higher Dimensions Matter

Real physical waves almost never live in one dimension alone. Sound, light, water waves, and elastic waves all propagate in higher-dimensional spaces. This lesson therefore marks the shift from simplified models to more realistic geometries.

It also shows that PDEs are not just equations but equations on spaces, and the geometry of the domain becomes mathematically decisive.

## Common Misconceptions

### "Higher-dimensional waves are just one-dimensional waves with extra variables"

No. The geometry changes the nature of propagation, symmetry, and solution methods.

### "If the PDE looks similar, the behavior must be essentially identical"

Not true. Geometry strongly shapes what the solutions look like.

### "Coordinate changes are just technical conveniences"

No. They often reveal the natural symmetry of the physical problem.

## Suggested Learning Path

### Step 1: Recall one-dimensional propagation

Students should begin by contrasting the line with the plane or space.

### Step 2: Interpret the Laplacian geometrically

The multidimensional spatial operator should be understood as the core generalization.

### Step 3: Match coordinates to symmetry

This shows why circles and spheres naturally suggest polar or spherical coordinates.

### Step 4: Interpret propagation fronts

Students should see how the disturbance shape depends on dimension and geometry.

### Checkpoints

- Can students explain why geometry matters more in higher dimensions?
- Do they understand why radial symmetry suggests adapted coordinates?
- Can they compare propagation on the line with propagation in the plane or space?

## Worked Examples

### Example 1: Radial Disturbance

A localized pulse in a symmetric medium may produce circular or spherical wave fronts, showing how symmetry simplifies the analysis.

### Example 2: Rectangular Domain

In a rectangular membrane, separation of variables in Cartesian coordinates leads to mode families indexed by more than one integer.

### Example 3: Circular Domain

In a disk, polar coordinates reveal radial and angular structure much more naturally than Cartesian coordinates.

## The Nonhomogeneous 3D Wave Equation: Kirchhoff Combined with Duhamel

Kirchhoff's formula solves the **homogeneous** problem. When an external source $$F(\mathbf{x},t)$$ is present (a driving force, an acoustic source, a current), we add **Duhamel's principle** — the same idea used for the heat equation in Lesson 9.6: regard the source as a sequence of velocity "kicks" at each time $$s$$ and superpose the homogeneous waves they generate.

### Spherical means and the solution formula

For a function $$f$$ on $$\mathbb{R}^3$$, define the **spherical mean**

$$
M_f(\mathbf{x}, r) = \frac{1}{4\pi r^2}\iint_{\lvert \mathbf{y}-\mathbf{x}\rvert = r} f(\mathbf{y})\,dS_{\mathbf{y}} = \frac{1}{4\pi}\iint_{\lvert \boldsymbol{\omega}\rvert = 1} f(\mathbf{x} + r\boldsymbol{\omega})\,dS_{\boldsymbol{\omega}}.
$$

<div class="textbook-theorem" markdown="1">
**Theorem (Kirchhoff–Duhamel).** Let $$g \in C^3(\mathbb{R}^3)$$, $$h \in C^2(\mathbb{R}^3)$$, $$F \in C^2(\mathbb{R}^3\times[0,\infty))$$. The unique classical solution of the Cauchy problem

$$
\begin{cases}
u_{tt} - c^2\Delta u = F(\mathbf{x},t), & \mathbf{x}\in\mathbb{R}^3,\ t > 0,\\
u(\mathbf{x},0) = g(\mathbf{x}), \quad u_t(\mathbf{x},0) = h(\mathbf{x}), & \mathbf{x}\in\mathbb{R}^3
\end{cases}
$$

is

$$
u(\mathbf{x},t) = \underbrace{\frac{\partial}{\partial t}\Big(t\,M_g(\mathbf{x},ct)\Big) + t\,M_h(\mathbf{x},ct)}_{\text{Kirchhoff (initial data)}} \; + \; \underbrace{\int_0^t (t-s)\,M_{F(\cdot,s)}\big(\mathbf{x}, c(t-s)\big)\,ds}_{\text{Duhamel (source)}}.
$$

The Duhamel term can be written compactly as the **retarded potential**:

$$
\int_0^t (t-s)\,M_{F(\cdot,s)}\big(\mathbf{x}, c(t-s)\big)\,ds = \frac{1}{4\pi c^2}\iiint_{\lvert \mathbf{y}-\mathbf{x}\rvert \le ct} \frac{F\big(\mathbf{y},\, t - \lvert \mathbf{y}-\mathbf{x}\rvert/c\big)}{\lvert \mathbf{y}-\mathbf{x}\rvert}\,d\mathbf{y}
$$

(the integral is over the solid ball of radius $$ct$$ centered at $$\mathbf{x}$$).
</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** By linearity write $$u = u_1 + u_2$$, where $$u_1$$ solves the homogeneous problem with data $$(g,h)$$ (Kirchhoff's formula) and $$u_2$$ solves the forced problem with zero data. For each $$s \ge 0$$ let $$w(\mathbf{x},t;s)$$ solve the homogeneous problem $$w_{tt} = c^2\Delta w$$ ($$t > s$$), $$w = 0$$, $$w_t = F(\cdot,s)$$ at $$t = s$$; by Kirchhoff, $$w = (t-s)\,M_{F(\cdot,s)}\big(\mathbf{x},c(t-s)\big)$$. Set $$u_2(\mathbf{x},t) = \int_0^t w(\mathbf{x},t;s)\,ds$$. Differentiating under the integral sign:

$$
\partial_t u_2 = w(\mathbf{x},t;t) + \int_0^t \partial_t w\,ds = \int_0^t \partial_t w\,ds, \qquad \partial_t^2 u_2 = \partial_t w(\mathbf{x},t;t) + \int_0^t \partial_t^2 w\,ds = F(\mathbf{x},t) + c^2\Delta u_2.
$$

Clearly $$u_2(\cdot,0) = \partial_t u_2(\cdot,0) = 0$$. The substitution $$r = c(t-s)$$ and spherical coordinates about $$\mathbf{x}$$ give the retarded-potential form. Uniqueness follows from the energy method (Lesson 10.5).
</div>

<div class="textbook-statement" markdown="1">
**Physical meaning.** The value $$u(\mathbf{x},t)$$ only "hears" the source at $$\mathbf{y}$$ at the **retarded time** $$t - \lvert\mathbf{y}-\mathbf{x}\rvert/c$$ — the time the wave needs to travel from $$\mathbf{y}$$ to $$\mathbf{x}$$ — with strength decaying like $$1/\lvert\mathbf{y}-\mathbf{x}\rvert$$.
</div>

### Example: A Source Odd in $$x$$ and Initial Velocity Equal to the Indicator of a Ball

Consider ($$c = 1$$)

$$
\begin{cases}
u_{tt} - \Delta u = F(x,y,z,t), & (x,y,z)\in\mathbb{R}^3,\ t > 0,\\
u(x,y,z,0) = 0, \quad u_t(x,y,z,0) = \chi_B(x,y,z),
\end{cases}
$$

where $$F$$ is **odd in $$x$$**: $$F(-x,y,z,t) = -F(x,y,z,t)$$ (for instance $$F = x\,t\,e^{-(y^2+z^2)}$$), and $$\chi_B$$ is the indicator of the ball $$B$$ with center $$C = (0,0,z_0)$$ and radius $$R$$ (exams usually take $$R = 1$$). Find $$u(0,y,0,t)$$.

**Step 1: The Duhamel term vanishes on the plane $$x = 0$$.** Take any $$P = (0,y,z)$$ on the plane $$x = 0$$ and the mirror map $$\sigma(x,y,z) = (-x,y,z)$$. Since $$\sigma(P) = P$$ and $$\sigma$$ is an isometry, $$\sigma$$ maps the sphere $$S(P,r)$$ onto itself and preserves the area element $$dS$$. Hence, substituting $$\mathbf{y} \mapsto \sigma(\mathbf{y})$$,

$$
M_{F(\cdot,s)}(P,r) = \frac{1}{4\pi r^2}\iint_{S(P,r)} F(\sigma(\mathbf{y}),s)\,dS_{\mathbf{y}} = -\frac{1}{4\pi r^2}\iint_{S(P,r)} F(\mathbf{y},s)\,dS_{\mathbf{y}} = -M_{F(\cdot,s)}(P,r),
$$

so $$M_{F(\cdot,s)}(P,r) = 0$$ for all $$r$$, $$s$$: contributions from the hemispheres $$x > 0$$ and $$x < 0$$ cancel in pairs. Thus the Duhamel integral vanishes at every point of the plane $$x = 0$$, at every time. The term involving $$g$$ is also zero since $$g = 0$$. We are left with

$$
u(P,t) = t\,M_{\chi_B}(P,t) = t\cdot\frac{\operatorname{area}\big(S(P,t)\cap B\big)}{4\pi t^2} = \frac{\operatorname{area}\big(S(P,t)\cap B\big)}{4\pi t}.
$$

**Step 2: Area of the spherical cap.** For $$P = (0,y,0)$$ the distance from $$P$$ to the center $$C$$ is $$d = \lvert P - C\rvert = \sqrt{y^2 + z_0^2}$$. A point $$\mathbf{y}\in S(P,t)$$ makes an angle $$\theta$$ with the ray $$PC$$; the law of cosines in the triangle $$P\,C\,\mathbf{y}$$ gives

$$
\lvert \mathbf{y} - C\rvert^2 = t^2 + d^2 - 2td\cos\theta.
$$

Hence $$\mathbf{y}\in B \iff \cos\theta > \cos\theta_0$$ with

$$
\cos\theta_0 = \frac{t^2 + d^2 - R^2}{2td}.
$$

The set $$S(P,t)\cap B$$ is a **spherical cap** of angular radius $$\theta_0$$, with area $$\int_0^{2\pi}\int_0^{\theta_0} t^2\sin\theta\,d\theta\,d\varphi = 2\pi t^2(1-\cos\theta_0)$$. Substituting $$\cos\theta_0$$:

$$
2\pi t^2(1-\cos\theta_0) = 2\pi t^2\cdot\frac{R^2 - (t-d)^2}{2td} = \frac{\pi t}{d}\Big(R^2 - (t-d)^2\Big).
$$

The cap is a genuine cap (neither empty nor the whole sphere) when $$-1 < \cos\theta_0 < 1$$, i.e. $$\lvert t - d\rvert < R$$ and $$t + d > R$$.

**Step 3: Result.** When $$P$$ lies outside the ball ($$d \ge R$$, so $$t + d > R$$ always holds):

$$
u(0,y,0,t) = \begin{cases} \dfrac{R^2 - (t-d)^2}{4d}, & \lvert t - d\rvert < R,\\[2mm] 0, & \text{otherwise}, \end{cases} \qquad d = \sqrt{y^2 + z_0^2}.
$$

For $$R = 1$$: $$u(0,y,0,t) = \dfrac{1 - (t-d)^2}{4d}$$ for $$d - 1 < t < d + 1$$ and $$0$$ outside that interval. If $$P$$ lies inside the ball ($$d < R$$) there is an extra initial phase $$0 < t \le R - d$$ during which the whole sphere $$S(P,t)$$ lies in $$B$$: the area is $$4\pi t^2$$ and $$u = t$$. The two formulas match at $$t = R - d$$ because $$\dfrac{R^2 - (R-2d)^2}{4d} = R - d$$.

<div class="textbook-statement" markdown="1">
**Reading the result.** For $$d > R$$, the wave reaches $$P$$ at $$t = d - R$$ (the front touches the nearest point of $$B$$), peaks at $$\dfrac{R^2}{4d}$$ at $$t = d$$, and **switches off completely** from $$t = d + R$$ on (the back edge leaves the farthest point of $$B$$) — exactly the **strong Huygens principle** in 3D. The source $$F$$, odd in $$x$$, is completely "invisible" on the symmetry plane $$x = 0$$. Since $$\chi_B$$ is discontinuous, $$u$$ is a generalized solution here; the formula is still the limit of classical solutions with smooth data approximating $$\chi_B$$. For a general speed $$c$$, replace $$t$$ by $$ct$$ in the area formula to obtain $$u = \dfrac{R^2 - (ct-d)^2}{4cd}$$.
</div>

## Conceptual Questions

1. Why do wave fronts in higher dimensions depend strongly on geometry?
2. Why is the Laplacian the natural spatial operator in multidimensional wave equations?
3. Why do adapted coordinates often simplify PDE analysis so dramatically?

## Application Problems

1. Why does sound spread outward from a source rather than only in one direction?
2. How does a drum membrane differ mathematically from a vibrating string?
3. Why are circular and spherical geometries common in wave applications?

## Interactive Teaching Strategies

- Compare string vibrations with drum or acoustic wave examples.
- Ask students to sketch propagation fronts in one, two, and three dimensions.
- Use symmetry arguments before writing formulas.
- Reinforce the phrase "geometry shapes propagation."

## Differentiation

### Support for Struggling Students

Students needing support should focus on visual propagation patterns and symmetry before confronting multidimensional formulas.

### Challenge for Advanced Students

Advanced students can examine radial reductions or modal structures in circular and spherical domains.

## Summary

Higher-dimensional wave equations reveal how geometry shapes propagation. Domains, coordinates, and symmetry become central analytic features, and the study of waves begins to merge naturally with geometry and spectral theory.

## Extended: Applications, Intuition, and Visualization

### 1. Real-World Applications

#### Vibrating drumhead
- Problem: The oscillation of a two-dimensional membrane determines the sound of a drum.
- Model:
$$ u_{tt}=c^2\Delta u. $$
- Assumptions and limitations: Thin membrane, uniform tension, small displacement.
- Interpretation: In higher dimensions, total spatial curvature is measured by the Laplacian.

#### Acoustic waves in a room
- Problem: Sound pressure in a room reflects and forms spatial resonance patterns.
- Model: A multidimensional wave equation with boundary conditions determined by wall behavior.
- Assumptions and limitations: Linear acoustics, homogeneous medium, idealized geometry.
- Interpretation: The geometry of the domain shapes the resonant frequencies.

### 2. Additional Intuition and Connections

In higher dimensions, disturbances do not merely move left and right; they spread through many directions. Geometry therefore becomes essential. This is a natural bridge to spectral theory of domains and eigenvalue problems for the Laplacian.

### 3. Python Visualization

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 1, 120)
y = np.linspace(0, 1, 120)
X, Y = np.meshgrid(x, y)
Z = np.sin(np.pi * X) * np.sin(2 * np.pi * Y)

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")
ax.plot_surface(X, Y, Z, cmap="viridis")
ax.set_title("A membrane mode on a rectangular domain")
plt.show()
```

### 4. Suggested Searches

- search: drumhead mode animation wave equation
- search: 2D wave equation membrane simulation
- search: room acoustics standing modes visualization

### 5. Worked Example

On the rectangle $$ 0<x<a $$, $$ 0<y<b $$, a normal mode has the form
$$
u(x,y,t)=\sin\!\left(\frac{m\pi x}{a}\right)\sin\!\left(\frac{n\pi y}{b}\right)\cos(\omega_{mn} t),
$$
where
$$
\omega_{mn}=c\pi\sqrt{\frac{m^2}{a^2}+\frac{n^2}{b^2}}.
$$
The mode numbers and the geometry together determine the frequency.

### 6. Difficulty Layering

**Undergraduate level.** Recognize the Laplacian as the spatial curvature operator in higher dimensions.

**Graduate level.** Connect to spectral geometry, Laplacian eigenfunctions, and domain-dependent spectra.

## Video tham khảo

- xem trước: [Vibrating Circular Membranes - Partial Differential Equations &#124; Lecture 31](https://www.youtube.com/watch?v=DeG6dq4vlO4) — Jason Bramburger, English. A circular membrane: Bessel functions in the radial wave eigenvalue problem.
- [Deriving the Wave Equation](https://www.youtube.com/watch?v=UXqUXYaRyGU) — Steve Brunton, English. The one-dimensional derivation this higher-dimensional equation extends.
- [Deriving the Heat Equation in 2D & 3D (& in N Dimensions!) with Control Volumes and Vector Calculus](https://www.youtube.com/watch?v=lBZIxv1bZDo) — Steve Brunton, English. Brunton's control-volume derivation in 2D and 3D, the same balance in higher dimension.

## References

- Evans, Chapter 2.
