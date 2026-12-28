---
layout: post
title: "10-01 Derivation of the Wave Equation"
chapter: '10'
order: 1
owner: Course Team
lang: en
categories:
- chapter10
lesson_type: required
---

Snap a taut jump rope sharply with your wrist and watch a crisp pulse race down the line, bounce off the far wall, and return almost completely unchanged. Contrast that with Chapter 09's heat equation, which blurs every sharp pulse into a flat puddle instantly. Why does a single change—replacing the first time derivative $$ u_t $$ by the second time derivative $$ u_{tt} $$—transform irreversible melting into reversible, finite-speed wave propagation?

In 1747, Jean le Rond d'Alembert applied Newton's second law $$ F = ma $$ to an infinitesimal slice of a vibrating string and wrote down the first PDE in history: $$ u_{tt} = c^2 u_{xx} $$, where $$ c = \sqrt{T/\rho} $$ is the exact speed at which information travels along the medium.

## Key ideas: Newton's Law on a Continuum

1. **Force Balance on an Infinitesimal Element ($$ F = ma $$):** On a string segment $$ [x, x + \Delta x] $$ of mass $$ \rho \Delta x $$, vertical acceleration $$ \rho \Delta x\, u_{tt} $$ is driven by the net vertical tension $$ T\sin\theta(x + \Delta x) - T\sin\theta(x) $$.
2. **Small-Slope Linearization ($$ \sin\theta \approx \tan\theta = u_x $$):** Assuming small transverse deflections ($$ \vert u_x\vert  \ll 1 $$), tension stays nearly uniform and $$ \sin\theta \approx u_x $$. Dividing by $$ \Delta x $$ and letting $$ \Delta x \to 0 $$ produces $$ u_{tt} = c^2 u_{xx} $$ with wave speed $$ c = \sqrt{T/\rho} $$.
3. **Hyperbolic vs. Parabolic Physics (Curvature Drives *Acceleration*, Not Velocity):** In the heat equation, concave-down curvature $$ u_{xx} < 0 $$ makes a peak move downward and stop when flat. In the wave equation, $$ u_{xx} < 0 $$ gives downward *acceleration* $$ u_{tt} < 0 $$, so the string shoots past equilibrium with momentum and oscillates!
4. **Universal Wave Structure:** The same derivation—restoring force proportional to spatial strain balanced against inertia—yields acoustic waves in air ($$ c = \sqrt{B/\rho} $$), longitudinal elastic bars ($$ c = \sqrt{E/\rho} $$), and electromagnetic waves in vacuum ($$ c = 1/\sqrt{\mu_0\varepsilon_0} $$).

### Worked example: Wave Speed, Tension Scaling, and Local Acceleration on a Concert Guitar String

**Problem:** A guitar E-string has linear mass density $$ \rho = 6.5 \times 10^{-4}\text{ kg/m} $$, vibrating length $$ L = 0.65\text{ m} $$, and tension $$ T = 72.8\text{ N} $$. (a) Compute the wave speed $$ c = \sqrt{T/\rho} $$ and fundamental frequency $$ f_1 = \frac{c}{2L} $$. (b) If the string's instantaneous shape is $$ u(x, 0) = 0.002\sin(\pi x / L)\text{ m} $$, compute the exact midpoint transverse acceleration $$ u_{tt}(L/2, 0) $$ in units of $$ g = 9.81\text{ m/s}^2 $$.

1. **Compute wave speed $$ c $$:**
   $$ c = \sqrt{\frac{T}{\rho}} = \sqrt{\frac{72.8}{6.5 \times 10^{-4}}} = \sqrt{112{,}000} \approx 334.66\text{ m/s}. $$
2. **Compute fundamental pitch $$ f_1 $$:**
   $$ f_1 = \frac{c}{2L} = \frac{334.66}{2(0.65)} = \frac{334.66}{1.30} \approx 257.4\text{ Hz} $$
   (right near middle C, $$ 261.6\text{ Hz} $$—tightening $$ T $$ by $$ 3.3\% $$ raises $$ c $$ by $$ 1.65\% $$ right onto concert pitch!).
3. **Compute midpoint curvature $$ u_{xx}(L/2, 0) $$ and acceleration $$ u_{tt}(L/2, 0) $$:**
   - $$ u_{xx}(x, 0) = -0.002\left(\frac{\pi}{L}\right)^2 \sin\!\left(\frac{\pi x}{L}\right) $$.
   - At $$ x = L/2 $$: $$ u_{xx}(L/2, 0) = -0.002 \cdot \frac{\pi^2}{(0.65)^2} \approx -0.04672\text{ m}^{-1} $$.
   - Multiply by $$ c^2 = 112{,}000\text{ m}^2/\text{s}^2 $$:
     $$ u_{tt}(L/2, 0) = c^2 u_{xx}(L/2, 0) = (112{,}000)(-0.04672) \approx -5{,}233\text{ m/s}^2 \approx -533\,g! $$
   Even a tiny $$ 2\text{ mm} $$ pluck subjects the center of a guitar string to over **500 g's** of restoring acceleration!

## Learning Objectives

This lesson derives the wave equation from force balance and elasticity. Students should understand how local restoring forces and inertia produce propagation, why the second derivative in time appears, and how the wave speed is determined by physical parameters.

## Prerequisites

Students should know Newton's second law, partial derivatives, and the basic idea of small-slope approximations. Some physical intuition about a stretched string is especially helpful.

## Introduction

![Derivation of the wave equation]({{ site.imgurl }}/chapter_img/chapter10/01_derivation_wave_equation.svg)

The wave equation is one of the most important PDEs in mathematics and physics. It describes vibrations of strings, sound waves in air, electromagnetic radiation, elastic oscillations, and many other propagation phenomena. What distinguishes it from the heat equation is that it preserves oscillatory behavior rather than smoothing it away.

Its derivation is a beautiful example of mathematical modeling. A stretched string experiences tension, and when displaced, small pieces of the string feel a restoring force due to curvature. Newton's law then turns that force balance into a second-order PDE.

## Concept in Three Ways

### Intuitive View

If a string is plucked, one part moves and pulls on neighboring parts through tension. That disturbance does not simply stay where it began. It propagates. The string's inertia resists immediate acceleration, while tension tries to restore alignment. The balance of these two effects creates wave motion.

### Visual View

A displaced string bends. Where curvature is large, the restoring force is large. Regions of positive curvature accelerate one way, regions of negative curvature accelerate the other. The motion travels along the string rather than merely decaying in place.

### Formal View

For a string displacement $$ u(x,t) $$ under constant tension $$ T $$ and linear density $$ \rho $$, the small-slope derivation leads to
$$ u_{tt}=c^2u_{xx}, $$
where
$$ c^2=\frac{T}{\rho}. $$
The coefficient $$ c $$ is the wave speed.

## Why the Derivation Matters

The wave equation is not just another PDE form to memorize. Its structure directly reflects the physics:

- the second time derivative represents inertia,
- the second space derivative represents curvature and restoring force,
- the constant $$ c $$ encodes propagation speed.

This makes the equation far more interpretable than a formula learned in isolation.

## Common Misconceptions

### "The wave equation is just like the heat equation with one derivative changed"

No. That single change completely alters the qualitative behavior. Heat diffuses; waves propagate.

### "The spatial second derivative is merely a technical artifact"

No. It measures curvature, which is precisely what determines the restoring force on the string.

### "Wave speed is arbitrary"

No. It is determined by material and geometric parameters through $$ c^2=T/\rho $$.

### "The derivation requires large deformations"

Quite the opposite. The classical derivation depends on the small-slope approximation.

## Suggested Learning Path

### Step 1: Isolate a small string segment

Students should identify the forces acting on a tiny piece of string.

### Step 2: Resolve the vertical force balance

The vertical component of the tension is what drives the motion.

### Step 3: Use the small-slope approximation

This simplifies the geometry and turns the force difference into curvature.

### Step 4: Apply Newton's law

Mass times acceleration equals net force, yielding the PDE.

### Checkpoints

- Can students explain why curvature creates restoring force?
- Do they understand why the second derivative in time appears?
- Can they interpret the wave speed physically?

## Worked Examples

### Example 1: Flat String

If $$ u(x,t)=0 $$, then both sides of the wave equation vanish. The equilibrium string is a trivial solution.

### Example 2: Separated Harmonic Motion

Functions of the form
$$ u(x,t)=\sin(kx)\cos(ckt) $$
solve the wave equation. This already shows the connection between spatial modes and temporal oscillation.

### Example 3: Speed Dependence

If the tension increases while the density stays fixed, then $$ c $$ increases. Waves travel faster on a tighter string.

## Conceptual Questions

1. Why does a curved string accelerate while a straight one does not?
2. Why is the second derivative in time natural for a vibration model?
3. How does the physical meaning of the wave equation differ from the heat equation?

## Application Problems

1. How does changing string tension affect the pitch of a musical instrument?
2. Why do lighter strings support faster wave propagation?
3. In what sense are sound and electromagnetic waves modeled by related mathematical structures?

## Interactive Teaching Strategies

- Have students sketch the force components on a tiny string segment.
- Compare the derivation structure with the heat equation derivation: both begin from balance laws, but the constitutive story is different.
- Use musical examples to make wave speed and frequency physically vivid.
- Ask students to explain in words why waves travel rather than merely spread out.

## Differentiation

### Support for Struggling Students

Students needing support should focus first on the geometry of the string segment and the meaning of curvature before handling the full algebra.

### Challenge for Advanced Students

Advanced students can explore higher-dimensional membranes, nonlinear corrections, or the role of characteristics.

## Summary

The wave equation is the basic model for oscillatory propagation. Its derivation reveals the balance between inertia and restoring force, and its coefficient $$ c $$ gives a direct physical interpretation of wave speed. It is one of the great model equations of mathematical physics.

## Extended: Applications, Intuition, and Visualization

### 1. Real-World Applications

#### Vibrating guitar string
- Problem: After a guitar string is plucked, the disturbance travels along the string at finite speed.
- Model:
$$ u_{tt}=c^2u_{xx}, \qquad c=\sqrt{\frac{T}{\rho}}. $$
- Assumptions and limitations: Thin string, constant tension, small slopes, no damping.
- Interpretation: Curvature produces restoring force, while inertia produces propagation rather than immediate smoothing.

#### Longitudinal elastic wave in a bar
- Problem: A mechanical pulse travels through a metal rod or a one-dimensional seismic approximation.
- Model: The same wave equation, with $$ u(x,t) $$ interpreted as longitudinal displacement.
- Assumptions and limitations: Linear elasticity, homogeneous material, small strain.
- Interpretation: The same PDE structure appears across many elastic media.

### Short video: Cauchy's Elasticity Equation — Bend It, and It Pulls Itself Back

<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:10px;background:#050508;" src="{{ site.baseurl }}/public/videos/reels/cauchy-elasticity.mp4"></video>

Simulation of about 3 seconds: a cantilever beam is bent, then oscillates and returns toward equilibrium, governed by the elasticity equation $$\rho \partial_t^2 \mathbf{u} = \nabla\cdot\boldsymbol{\sigma}$$, where $$\boldsymbol{\sigma}$$ is the stress tensor.

### 2. Additional Intuition and Connections

The wave equation differs from the heat equation because it preserves oscillatory behavior. The second time derivative encodes inertia, while the second space derivative encodes curvature and therefore restoring force. A common misconception is that waves and diffusion differ only cosmetically; in fact they belong to very different dynamical classes.

### 3. Python Visualization

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 1, 400)
u = np.exp(-120 * (x - 0.5) ** 2)
uxx = np.gradient(np.gradient(u, x), x)

plt.plot(x, u, label="initial displacement")
plt.plot(x, -uxx / np.max(np.abs(uxx)), label="acceleration proportional to -u_xx")
plt.xlabel("x")
plt.title("Curvature generates acceleration in the wave equation")
plt.legend()
plt.grid(alpha=0.3)
plt.show()
```

### 4. Suggested Searches

- search: vibrating string wave equation animation
- search: derivation wave equation small angle approximation
- search: elastic wave equation string force balance

### 5. Worked Example

Consider a string element of length $$ \Delta x $$. The difference of the vertical tension components gives
$$
T u_x(x+\Delta x,t)-T u_x(x,t)\approx T u_{xx}\Delta x.
$$
Newton's second law then gives
$$ \rho \Delta x\, u_{tt}=T u_{xx}\Delta x, $$
so
$$ u_{tt}=c^2u_{xx}, \qquad c^2=\frac{T}{\rho}. $$
Physically, greater tension makes waves faster, while greater density makes them slower.

### 6. Difficulty Layering

**Undergraduate level.** Understand how restoring force plus inertia leads to the wave equation.

**Graduate level.** Connect to multidimensional elasticity, hyperbolicity, and finite speed of propagation.

## Video tham khảo

- xem trước: [Deriving the Wave Equation](https://www.youtube.com/watch?v=UXqUXYaRyGU) — Steve Brunton, English. Brunton derives the wave equation from a string.
- [Partial Differential Equations Overview](https://www.youtube.com/watch?v=pvrIagjEk4c) — Steve Brunton, English. The three canonical linear PDEs, so the wave equation sits next to heat and Laplace.
- [Solving the Wave Equation with Separation of Variables... and Guitar String Physics](https://www.youtube.com/watch?v=ywrgWRSQ3PY) — Steve Brunton, English. The guitar-string reading of the equation just derived.

## References

- Evans, Chapter 2.
- Haberman, Chapter 4.
