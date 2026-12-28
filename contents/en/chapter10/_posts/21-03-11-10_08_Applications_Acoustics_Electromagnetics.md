---
layout: post
title: "10-08 Applications: Acoustics and Electromagnetics"
chapter: '10'
order: 8
owner: Course Team
lang: en
categories:
- chapter10
lesson_type: optional
---

In 1865, James Clerk Maxwell took four coupled first-order PDEs describing electric and magnetic fields, took the curl of Faraday's law, substituted Ampère–Maxwell's law, and watched a stunning revelation appear on his desk: both $$ \mathbf{E} $$ and $$ \mathbf{B} $$ satisfy the 3D wave equation with speed $$ c = \frac{1}{\sqrt{\mu_0 \varepsilon_0}} \approx 2.998 \times 10^8\text{ m/s} $$—the measured speed of light! In one stroke of vector calculus, electricity, magnetism, and optics merged into a single science.

This lesson shows how the wave equation of Chapter 10 unifies longitudinal acoustic pressure waves in air, transverse electromagnetic radiation in vacuum, and cutoff modes inside hollow metallic waveguides.

## Key ideas: From Coupled First-Order Systems to Scalar & Vector Waves

1. **Linearized Acoustics (Euler + Continuity $$ \to $$ Wave Equation):** Linearizing fluid mass conservation ($$ \rho_t + \rho_0 \nabla\cdot\mathbf{v} = 0 $$) and momentum balance ($$ \rho_0 \mathbf{v}_t = -\nabla p $$) with equation of state $$ p = c_s^2 \rho $$ eliminates $$ \mathbf{v} $$ to give the 3D acoustic wave equation $$ p_{tt} = c_s^2 \nabla^2 p $$ (longitudinal compression waves).
2. **Maxwell's Equations $$ \to $$ Electromagnetic Wave Equation:** Taking $$ \nabla \times (\nabla \times \mathbf{E}) = \nabla(\nabla\cdot\mathbf{E}) - \nabla^2\mathbf{E} $$ in charge-free vacuum ($$ \nabla\cdot\mathbf{E} = 0 $$) decouples into $$ \mathbf{E}_{tt} = c^2 \nabla^2\mathbf{E} $$ and $$ \mathbf{B}_{tt} = c^2 \nabla^2\mathbf{B} $$, with $$ \mathbf{E} \perp \mathbf{B} \perp \mathbf{k} $$ (transverse waves) and $$ \vert \mathbf{E}\vert  = c\vert \mathbf{B}\vert  $$.
3. **Acoustic Organ Pipes vs. Electromagnetic Waveguides:** Open vs. closed organ pipes impose Dirichlet ($$ p = 0 $$) vs. Neumann ($$ p_x = 0 $$) acoustic BCs, selecting all harmonics vs. odd harmonics only. Metallic waveguides impose $$ E_{\parallel} = 0 $$ on conducting walls, creating a **cutoff frequency** $$ \omega_c $$ below which waves decay evanescently instead of propagating!
4. **Poynting Flux & Acoustic Intensity (Energy Transport):** Both domains carry exact energy-flux vectors—acoustic intensity $$ \mathbf{I} = p\mathbf{v} $$ and electromagnetic Poynting vector $$ \mathbf{S} = \frac{1}{\mu_0}\mathbf{E} \times \mathbf{B} $$—satisfying local conservation $$ \partial_t \mathcal{E} + \nabla\cdot\mathbf{S} = 0 $$.

### Worked example: Cutoff Frequency and Dispersion in a Rectangular Microwave Waveguide

**Problem:** A rectangular metallic waveguide of width $$ a = 2.286\text{ cm} $$ (standard X-band WR-90 radar guide) propagates a $$ \text{TE}_{10} $$ mode of the form $$ E_y(x, z, t) = E_0 \sin\!\left(\frac{\pi x}{a}\right) e^{i(k_z z - \omega t)} $$ satisfying $$ \frac{\partial^2 E_y}{\partial t^2} = c^2\left(\frac{\partial^2 E_y}{\partial x^2} + \frac{\partial^2 E_y}{\partial z^2}\right) $$ with $$ c = 3.00 \times 10^8\text{ m/s} $$. Compute the cutoff frequency $$ f_c $$, and for an operating radar frequency $$ f = 10.0\text{ GHz} $$, compute the guide group velocity $$ v_g $$.

1. **Substitute $$ E_y(x, z, t) = E_0 \sin(\pi x / a) e^{i(k_z z - \omega t)} $$ into the 2D wave equation:**
   $$ -\omega^2 = c^2\left[-\left(\frac{\pi}{a}\right)^2 - k_z^2\right] \implies \omega^2 = c^2 k_z^2 + \omega_c^2, \qquad \omega_c = \frac{\pi c}{a}. $$
   Look closely: a hollow metal pipe literally turns Maxwell's nondispersive wave equation into the **Klein–Gordon dispersive equation** of Lesson 10-07!
2. **Compute the cutoff frequency $$ f_c = \frac{\omega_c}{2\pi} $$:**
   $$ f_c = \frac{c}{2a} = \frac{3.00 \times 10^8}{2(0.02286)} \approx 6.562 \times 10^9\text{ Hz} = 6.56\text{ GHz}. $$
   Any signal below $$ 6.56\text{ GHz} $$ yields $$ k_z^2 < 0 $$ (purely imaginary $$ k_z $$) and dies out exponentially inside the pipe!
3. **Compute the signal (group) velocity $$ v_g $$ at $$ f = 10.0\text{ GHz} $$:**
   From $$ \omega^2 = c^2 k_z^2 + \omega_c^2 $$, we have $$ v_g = \frac{d\omega}{dk_z} = c\sqrt{1 - \left(\frac{f_c}{f}\right)^2} $$:
   $$ v_g = c\sqrt{1 - \left(\frac{6.562}{10.0}\right)^2} = c\sqrt{1 - 0.4306} = c\sqrt{0.5694} \approx 0.755\,c \approx 2.26 \times 10^8\text{ m/s}. $$
   Radar pulses inside WR-90 travel at $$ 75.5\% $$ of the vacuum speed of light!

## Learning Objectives

This lesson connects wave equations to acoustics and electromagnetics. Students should see how the mathematical wave framework appears in very different physical settings.

## Prerequisites

Students should know the basic wave equation, traveling-wave ideas, and the role of propagation speed, reflection, and boundary effects.

## Introduction

![Applications in acoustics and electromagnetics]({{ site.imgurl }}/chapter_img/chapter10/08_applications_acoustics_em.svg)

The wave equation is one of the most universal mathematical models in physics. It describes sound in air, vibrations in solids, and electromagnetic radiation in vacuum and media. This universality is one of the great lessons of PDE theory: the same mathematical structure can organize very different physical phenomena.

By this stage in the chapter, students have learned the core mechanics of wave propagation. This lesson broadens their viewpoint by showing that the same analytic ideas reappear in multiple scientific disciplines.

### Short video: Maxwell's Equations — A Shaking Charge Sheds Light

<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:10px;background:#F7F4EC;" src="{{ site.baseurl }}/public/videos/reels/maxwell-equations.mp4"></video>

Simulation of about 7 seconds: time-varying electric and magnetic fields induce each other and propagate outward as an electromagnetic wave, governed by $$\nabla \times \mathbf{E} = -\partial_t \mathbf{B}$$ and $$\nabla \times \mathbf{B} = \mu_0\varepsilon_0 \partial_t \mathbf{E}$$.

## Concept in Three Ways

### Intuitive View

In acoustics, pressure disturbances move through air as sound waves. In electromagnetics, electric and magnetic fields propagate through space as waves of light or radio signal. The physical quantities differ, but the propagation idea is deeply similar.

### Visual View

Both acoustics and electromagnetics involve signals that travel, reflect, interfere, and sometimes resonate. Many of the same diagrams used for strings and pulses remain conceptually relevant.

### Formal View

Acoustic pressure and electromagnetic field components often satisfy wave equations of the form
$$ u_{tt}=c^2\Delta u, $$
with the precise meaning of $$ u $$ and $$ c $$ depending on the physical model.

## Why the Applications Matter

Applications make clear that the wave equation is not a narrow topic about strings alone. It is a general propagation framework. This helps students appreciate why wave PDEs occupy such an important place in mathematics and physics.

The lesson also reinforces transfer of knowledge: once the underlying PDE structure is understood, many new application areas become accessible.

## Common Misconceptions

### "Acoustics and electromagnetics use totally different mathematics"

They differ physically, but share deep common mathematical structures.

### "The wave equation only applies to mechanical vibrations"

No. Electromagnetic fields also propagate through wave-type systems.

### "Applications are just examples after the real mathematics is done"

No. Applications often reveal why the mathematics was worth learning in the first place.

## Suggested Learning Path

### Step 1: Recall the abstract wave structure

Students should begin from the common PDE form rather than the application-specific details.

### Step 2: Translate the variables

The meaning of the unknown changes from displacement to pressure or field component.

### Step 3: Compare propagation behavior

Reflection, transmission, resonance, and finite speed should be recognized across fields.

### Step 4: Reflect on universality

Students should appreciate the transferability of the mathematical framework.

### Checkpoints

- Can students identify the shared mathematical structure across these applications?
- Do they understand what changes physically when moving from acoustics to electromagnetics?
- Can they explain why a universal PDE model is so useful?

## Worked Examples

### Example 1: Sound Wave

A pressure disturbance in a fluid satisfies a wave-type model and propagates at the speed of sound.

### Example 2: Electromagnetic Wave

Electric and magnetic field components propagate according to coupled equations that imply wave behavior.

### Example 3: Reflection and Resonance

Both acoustics and electromagnetics display resonance and reflection, showing the reuse of the same mathematical ideas in different domains.

## Conceptual Questions

1. Why is the same PDE form useful in very different physical theories?
2. What is gained by recognizing wave propagation as a structural rather than application-specific idea?
3. Why do boundary effects matter in both acoustics and electromagnetics?

## Application Problems

1. Why do room acoustics depend strongly on reflection and resonance?
2. Why are electromagnetic cavities and waveguides mathematically related to bounded wave problems?
3. How does PDE theory help unify mechanical, acoustic, and electromagnetic intuition?

## Interactive Teaching Strategies

- Ask students to identify which previously learned wave ideas reappear in acoustics and electromagnetics.
- Compare propagation speed, reflection, and resonance across applications.
- Emphasize that mathematical abstraction enables transfer across disciplines.
- Use application examples to close the chapter with a broader scientific perspective.

## Differentiation

### Support for Struggling Students

Students needing support should focus on the shared propagation ideas and avoid getting lost in application-specific physical details.

### Challenge for Advanced Students

Advanced students can explore the derivation of acoustic wave equations from fluid mechanics or the emergence of wave equations from Maxwell's system.

## Summary

Wave equations are universal models of signal propagation. Acoustics and electromagnetics are two of their most important application domains, and together they show how one PDE framework can unify a wide range of physical phenomena.

## Extended: Applications, Intuition, and Visualization

### 1. Real-World Applications

#### Linear acoustics
- Problem: Sound pressure in air propagates as a wave.
- Model:
$$ p_{tt}=c^2\Delta p. $$
- Assumptions and limitations: Small amplitude, homogeneous medium, weak absorption.
- Interpretation: The wave equation explains sound reflection, resonance, and room modes.

#### Electromagnetic waves
- Problem: In a homogeneous source-free medium, electric and magnetic field components satisfy wave equations.
- Model: In simplified form,
$$ E_{tt}=c^2\Delta E. $$
- Assumptions and limitations: Linear isotropic medium, no sources.
- Interpretation: Acoustics and electromagnetics share the same mathematical backbone.

### 2. Additional Intuition and Connections

One of the great strengths of PDEs is that the same equation appears in different sciences. Once students recognize the wave equation in acoustics and electromagnetics, they can transfer solution methods across domains instead of relearning everything from scratch.

### 3. Python Visualization

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 4 * np.pi, 600)
t = 0.8
p = np.cos(x - t)
E = np.cos(x - t + np.pi / 3)

plt.plot(x, p, label="acoustic wave p(x,t)")
plt.plot(x, E, label="electromagnetic wave E(x,t)")
plt.xlabel("x")
plt.ylabel("amplitude")
plt.title("Two examples of plane waves")
plt.legend()
plt.grid(alpha=0.3)
plt.show()
```

### 4. Suggested Searches

- search: acoustic standing wave room simulation
- search: electromagnetic wave animation maxwell
- search: plane wave solution wave equation physics

### 5. Worked Example

A one-dimensional plane wave has the form
$$ u(x,t)=A\cos(kx-\omega t), $$
with
$$ \omega=ck. $$
This gives phase speed $$ c $$ and wavelength $$ \lambda=2\pi/k $$. The same structure appears in linear acoustics and electromagnetics.

### 6. Difficulty Layering

**Undergraduate level.** Recognize the wave equation across different physical settings.

**Graduate level.** Connect to the full Maxwell system, acoustic stress relations, and wave propagation in heterogeneous media.

## Video tham khảo

- xem trước: [Divergence and curl:  The language of Maxwell's equations, fluid flow, and more](https://www.youtube.com/watch?v=rB83DpBJQsE) — 3Blue1Brown, English. Divergence and curl as the language of Maxwell's equations.
- [Deriving the Wave Equation](https://www.youtube.com/watch?v=UXqUXYaRyGU) — Steve Brunton, English. The wave equation those acoustic and electromagnetic models reduce to.
- [8.03 - Lect 12 - Dispersion, Phase Velocity, Group Velocity](https://www.youtube.com/watch?v=YEDUCl9t1m0) — Lectures by Walter Lewin. They will make you ♥ Physics., English. Dispersion in a real wave, the correction to an ideal electromagnetic or acoustic signal.

## References

- Haberman, Chapter 4.
