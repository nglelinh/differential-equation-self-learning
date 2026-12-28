---
layout: post
title: "Connections to Quantum Mechanics"
chapter: '15'
order: 7
owner: Lê Minh Hoàng
lang: en
categories:
- chapter15
lesson_type: optional
---

> **Storytelling Hook:** Why doesn't a hydrogen atom's electron spiral into the positively charged nucleus in a billionth of a second, as classical electrodynamics predicts? Because in quantum mechanics, squeezing a wavefunction $$\psi(x)$$ into a tiny ball around the origin forces its Fourier transform $$\hat{\psi}(\xi)$$ to explode outward—raising its kinetic energy $$\int \vert \nabla\psi\vert ^2\,dx$$ faster than the Coulomb potential $$-1/\vert x\vert $$ can drop. Quantum stability is literally a PDE uncertainty inequality.

![The Schrodinger equation and the quantum meaning of spectral ideas]({{ site.imgurl }}/chapter_img/chapter15/07_quantum_mechanics.svg)

## Objectives

This optional lesson connects the ideas of the chapter with quantum mechanics. After the lesson, students should understand the role of the Hamiltonian as a self-adjoint operator, the physical meaning of spectral data, and how semiclassical analysis and spectral theory enter the Schrodinger equation.

## Prerequisites

Students should know Hilbert spaces, eigenvalues, self-adjoint operators, and the basic Schrodinger equation. Background in semiclassical analysis and spectral theory will make the larger picture more unified.

## Key ideas: PDE Foundations of Quantum Mechanics

Four mathematical main parts connect the Schrödinger equation $$i\hbar\partial_t\psi = \hat{H}\psi$$ directly to functional and microlocal analysis:

1. **Self-Adjointness and Stone's Theorem:** Physical observables are self-adjoint operators on $$L^2(\mathbb{R}^n)$$; Stone's Theorem guarantees that the Hamiltonian $$\hat{H} = -\frac{\hbar^2}{2m}\Delta + V(x)$$ generates a unique unitary evolution group $$U(t) = e^{-it\hat{H}/\hbar}$$ conserving total probability $$\|\psi(\cdot,t)\|_{L^2} = 1$$ iff $$\hat{H}$$ is self-adjoint!
2. **Bound States vs. Scattering States (Discrete vs. Essential Spectrum):** Negative eigenvalues of $$\hat{H}$$ correspond to localized bound states (orbitals), while $$[0,\infty)$$ forms the continuous spectrum of escaping scattering waves.
3. **Canonical Commutation Relations and Heisenberg Uncertainty:** The noncommutativity $$[\hat{x}, \hat{p}] = i\hbar$$ is mathematically identical to Chapter 14's symbol commutator; via Cauchy–Schwarz it enforces $$\Delta x\,\Delta p \ge \hbar/2$$, forbidding simultaneous localization in position and momentum.
4. **Hardy and Sobolev Inequalities for Stability of Matter:** The 3D Hardy inequality $$\int_{\mathbb{R}^3} \frac{\vert \psi\vert ^2}{\vert x\vert ^2}\,dx \le 4\int_{\mathbb{R}^3} \vert \nabla\psi\vert ^2\,dx$$ guarantees the Coulomb Hamiltonian $$-\Delta - Z/\vert x\vert $$ is bounded from below—preventing atomic collapse!

## Introduction

Quantum mechanics is one of the rare subjects where operator theory is not just a mathematical language but a directly physical one. The state of the system is a wavefunction, the dynamics is governed by the Schrodinger equation, and the allowed energy levels are encoded in the spectrum of the Hamiltonian. That is why self-adjointness, spectral theory, and semiclassical limits all meet so naturally here.

This lesson is not meant to teach the full physics course. Its purpose is to show students why modern PDE and microlocal ideas are deeply tied to quantum mechanics.

### Short video: Schrödinger's Equation — A Particle Is a Wave, and It Spreads

<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:10px;background:#050508;" src="{{ site.baseurl }}/public/videos/reels/schrodinger-equation.mp4"></video>

Simulation of about 3 seconds: a free wave packet evolves according to $$i\hbar \partial_t \psi = -\tfrac{\hbar^2}{2m}\nabla^2 \psi$$, and the probability density $$\vert\psi\vert^2$$ spreads over time.

## The Concept in Three Ways

### Intuitive View

In classical mechanics, we follow the position and velocity of a particle over time. In quantum mechanics, we do not track a particle path directly. Instead, we study a wavefunction and ask which energies are allowed, how probabilities are distributed, and what happens in the short-wavelength limit. Operators are the mathematical machinery answering those questions.

### Visual View

A strong classroom image is a potential well together with discrete energy levels inside it. Next to these levels, draw a few corresponding eigenfunctions. Students immediately see that the spectrum is no longer abstract. It corresponds to observable energy values.

### Formal View

The Schrodinger equation has the form

$$
i\hbar \partial_t\psi
=
\left(-\frac{\hbar^2}{2m}\Delta+V(x)\right)\psi.
$$

The Hamiltonian is

$$ H=-\frac{\hbar^2}{2m}\Delta+V(x). $$

If $$ H $$ is self-adjoint, then the propagator $$ e^{-itH/\hbar} $$ is unitary, so the $$ L^2 $$ norm of the wavefunction is preserved. The eigenvalues of $$ H $$ represent energy levels.

## Common Misconceptions

### "A wavefunction is just a physical vibration like a plucked string"

Not exactly. A wavefunction carries probability amplitude and phase, not a direct mechanical displacement.

### "The spectrum is only a computational tool"

False. In quantum mechanics, the spectrum has direct physical meaning as energy.

### "Self-adjointness is merely technical"

No. It guarantees real energy values and unitary time evolution.

### "The semiclassical limit completely turns quantum mechanics into classical mechanics"

No. It provides a strong bridge, but subtle quantum effects remain.

## Learning Progression

### Step 1: Write down the Hamiltonian

Emphasize the basic structure

$$ -\hbar^2\Delta+V(x). $$

### Step 2: Review self-adjointness

This is the key to real energy and conserved probability.

### Step 3: Connect to eigenvalues

Discrete energy levels arise as eigenvalues of the Hamiltonian in confining settings.

### Step 4: Connect to semiclassical analysis

Small $$ \hbar $$ reveals the classical geometric structure behind the quantum dynamics.

### Key Checkpoints

- Can students explain why the Hamiltonian should be self-adjoint?
- Can they explain the physical meaning of the spectrum?
- Can they see why semiclassical analysis links quantum and classical pictures?

## Worked Examples


### Worked example: Verifying $$[\hat{x}, \hat{p}] = i\hbar$$ and Exact Uncertainty Saturation

For the 1D position operator $$(\hat{x}\psi)(x) = x\psi(x)$$ and momentum operator $$(\hat{p}\psi)(x) = -i\hbar\psi'(x)$$, compute their commutator $$[\hat{x}, \hat{p}]$$ and verify that the normalized Gaussian ground state $$\psi(x) = (\pi \sigma^2)^{-1/4} e^{-x^2/(2\sigma^2)}$$ ($$\sigma > 0$$) attains the exact Heisenberg minimum $$\Delta x\,\Delta p = \hbar/2$$.

1. **Compute the commutator $$[\hat{x}, \hat{p}]\psi$$:**
   $$[\hat{x}, \hat{p}]\psi = x(-i\hbar\psi') - (-i\hbar)\frac{d}{dx}(x\psi) = -i\hbar x\psi' + i\hbar(\psi + x\psi') = i\hbar\psi.$$
2. **Compute the position variance $$(\Delta x)^2 = \langle x^2 \rangle$$** (by even symmetry $$\langle x \rangle = 0$$):
   $$(\Delta x)^2 = \frac{1}{\sqrt{\pi}\sigma}\int_{-\infty}^{\infty} x^2 e^{-x^2/\sigma^2}\,dx = \frac{\sigma^2}{\sqrt{\pi}}\int_{-\infty}^{\infty} u^2 e^{-u^2}\,du = \frac{\sigma^2}{\sqrt{\pi}}\cdot\frac{\sqrt{\pi}}{2} = \frac{\sigma^2}{2} \implies \Delta x = \frac{\sigma}{\sqrt{2}}.$$
3. **Compute the momentum variance $$(\Delta p)^2 = \langle \hat{p}^2 \rangle = \hbar^2 \int \vert \psi'(x)\vert ^2\,dx$$** (with $$\langle \hat{p}\rangle = 0$$):
   Since $$\psi'(x) = -\frac{x}{\sigma^2}\psi(x)$$, we have $$|\psi'(x)|^2 = \frac{x^2}{\sigma^4}|\psi(x)|^2$$, so:
   $$(\Delta p)^2 = \frac{\hbar^2}{\sigma^4}\int_{-\infty}^{\infty} x^2 |\psi(x)|^2\,dx = \frac{\hbar^2}{\sigma^4}\cdot\frac{\sigma^2}{2} = \frac{\hbar^2}{2\sigma^2} \implies \Delta p = \frac{\hbar}{\sqrt{2}\sigma}.$$
4. **Multiply $$\Delta x$$ and $$\Delta p$$:**
   $$\Delta x \cdot \Delta p = \left(\frac{\sigma}{\sqrt{2}}\right)\left(\frac{\hbar}{\sqrt{2}\sigma}\right) = \frac{\hbar}{2}.$$
   Notice $$\sigma$$ cancels completely—squeezing the Gaussian narrower in space ($$\sigma \to 0$$) automatically inflates its momentum spread inversely, locking the product at the exact quantum floor $$\hbar/2$$!

### Example 1: The free particle

If $$ V(x)=0 $$, then the Hamiltonian is

$$ H=-\frac{\hbar^2}{2m}\Delta. $$

Its behavior is governed by frequency, and the Fourier transform becomes the natural tool for solving the equation. This is the cleanest case linking quantum evolution to oscillatory analysis.

### Example 2: A confining potential well

If the potential traps the particle, the Hamiltonian may have a discrete set of eigenvalues. These correspond to quantized energy levels. This is the spectral point of view in its clearest physical form.

### Example 3: Why unitary evolution matters

Because $$ e^{-itH/\hbar} $$ is unitary for self-adjoint $$ H $$, the total probability norm $$ \lVert \psi(t)\rVert_{L^2} $$ is preserved in time. This is a direct example of how operator theory encodes physical law.

### Example 4: Semiclassical intuition

When $$ \hbar $$ is small, highly localized packets often move approximately along classical trajectories determined by the Hamiltonian symbol. This is the point where the semiclassical lesson meets the quantum lesson.

## Conceptual Questions

1. Why is self-adjointness the right operator condition in quantum mechanics?
2. Why is spectral theory physically meaningful rather than purely mathematical here?
3. Why does the small-parameter regime naturally bring classical mechanics back into view?

## Application Problems

1. In a potential well, how do eigenvalues correspond to physically allowed energies?
2. Why does Fourier analysis naturally appear for a free quantum particle?
3. In high-energy quantum systems, why is semiclassical analysis such an effective viewpoint?

## Interactive Teaching Strategies

### Questions to Ask in Class

- What physical quantity would fail if the Hamiltonian were not self-adjoint?
- Why do discrete eigenvalues feel more physical in a bounded or trapping setting?
- How does the notion of a wave packet help bridge intuition between classical and quantum mechanics?

### Suggested Activities

- Draw a potential well and let students sketch possible energy levels.
- Compare the matrix viewpoint of quantum observables with the differential-operator viewpoint.
- Ask groups to explain why unitary evolution is mathematically and physically necessary.

### Participation Moves

- Start from familiar quantum images such as bound states in a well.
- Ask students to phrase the Hamiltonian in both mathematical and physical language.
- Reconnect the lesson repeatedly to the earlier chapters on spectral theory and semiclassical analysis.

## Differentiation

### Support for Struggling Students

- Keep the focus on three anchors: Hamiltonian, spectrum, and unitary evolution.
- Use pictures of wells and energy levels often.
- Avoid overloading the lesson with full physical formalism.

### Challenge for Advanced Students

- Explore self-adjoint extensions and boundary conditions.
- Connect the chapter to quantum scattering or resonances.
- Study how microlocal concentration appears in high-energy eigenfunctions.

## Quick Summary

Quantum mechanics gives physical meaning to many operator-theoretic ideas from PDE. The Hamiltonian is a self-adjoint operator, its spectrum gives energy levels, and the semiclassical regime links quantum evolution to classical phase-space geometry.

---

## Real-World Applications

### 1. Quantum wells and semiconductor devices

A one-dimensional confinement model is

$$
i h \partial_t \psi = \left(-\frac{h^2}{2m}\partial_x^2 + V(x)\right)\psi.
$$

If $$ V(x) $$ creates a well, the stationary problem has discrete bound states. The model assumes a single effective particle and an idealized potential profile. In real devices, many-body interactions and material imperfections matter. The interpretation is that eigenvalues represent allowed energy levels that govern electron transport and optical transitions.

### 2. Harmonic trapping in atomic physics

Cold atoms in magnetic or optical traps are often approximated by

$$
H=-\frac{h^2}{2m}\Delta + \frac{1}{2}m\omega^2\lvert x\rvert^2.
$$

This leads to regularly spaced spectral levels and localized eigenfunctions. The model neglects atom-atom interaction in its simplest form. The main interpretation is that operator structure predicts directly observable resonant frequencies and cloud localization.

### 3. Scattering and tunneling in nanoscale systems

When a particle encounters a barrier, stationary states satisfy the Schrodinger equation with a piecewise or smooth potential. The model assumes coherent wave transport and negligible decoherence. The interpretation is that the solution amplitude on the far side of the barrier measures tunneling probability, an effect with no classical analogue but central practical importance in nanoscale electronics.

## Conceptual Insight

The Hamiltonian is not just a differential operator chosen for convenience. It packages the conservation laws and observables of the physical system. A common misconception is to think that the wavefunction itself is directly observable. Physically measurable quantities come from norms, expectation values, and spectral data built from the wavefunction.

## Visualizations and Computation

### Python

This script computes the first few energy levels for a particle in an infinite well using a finite-difference matrix.

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigh_tridiagonal

L = 1.0
n = 300
x = np.linspace(0, L, n + 2)[1:-1]
dx = x[1] - x[0]

diag = 2.0 * np.ones(n) / dx**2
off = -1.0 * np.ones(n - 1) / dx**2
vals, vecs = eigh_tridiagonal(diag, off, select='i', select_range=(0, 3))

plt.figure(figsize=(8, 5))
for k in range(4):
    psi = vecs[:, k]
    psi = psi / np.max(np.abs(psi))
    plt.plot(x, psi + vals[k], label=f'n={k+1}, E={vals[k]:.2f}')
plt.title('Approximate bound states in a 1D quantum well')
plt.xlabel('x')
plt.ylabel('energy-shifted eigenfunctions')
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

### JavaScript

```html
<div id="quantum-well"></div>
<script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
<script>
const x = Array.from({length: 300}, (_, i) => i / 299);
const e1 = x.map(v => Math.sin(Math.PI * v) + 1);
const e2 = x.map(v => Math.sin(2 * Math.PI * v) + 4);
const e3 = x.map(v => Math.sin(3 * Math.PI * v) + 9);
Plotly.newPlot('quantum-well', [
  {x, y: e1, mode: 'lines', name: 'n=1'},
  {x, y: e2, mode: 'lines', name: 'n=2'},
  {x, y: e3, mode: 'lines', name: 'n=3'}
], {title: 'Infinite well: energy levels and eigenfunctions', xaxis: {title: 'x'}});
</script>
```

### External References

Search for `particle in a box energy levels animation`, `harmonic oscillator eigenfunctions`, or `quantum tunneling WKB visualization`.

## Difficulty Layering

### Undergraduate Level

Keep the focus on bound states, discrete energy levels, and probability conservation. Students should connect simple wells and oscillators to eigenvalue problems they already know.

### Graduate Level

Develop self-adjointness, domains of unbounded operators, spectral measures, semiclassical concentration, and scattering or resonance theory.

> See the full gallery of chapter interactives here: [Chapter 15 Interactive Gallery]({{ site.baseurl }}/contents/en/chapter15/15_10_Interactive_Gallery/)

## Extended: Applications, Intuition, and Visualization

### 1. Real-World Applications

#### Quantum wells
- Problem: A particle confined to a bounded region has discrete energy levels.
- Model: Solve the eigenvalue problem
$$ -\psi'' = E\psi $$
with suitable boundary conditions.
- Assumptions and limitations: This is an idealized 1D model with no many-body interactions.
- Interpretation: Quantum mechanics becomes spectral theory of a self-adjoint operator.

#### Tunneling and semiclassical states
- Problem: Quantum states may concentrate near classical trajectories while still leaking into classically forbidden regions.
- Model: Analyze the Schrodinger operator using semiclassical tools.
- Assumptions and limitations: The approximation depends on energy scale and the smallness of $$ h $$.
- Interpretation: This is where microlocal analysis and quantum mechanics meet directly.

### 2. Additional Intuition and Connections

The Schrodinger operator is simultaneously a PDE, a spectral problem, and a semiclassical dynamical system. That makes quantum mechanics a natural meeting point for the whole course. A common pitfall is to identify quantum mechanics only with eigenvalues; scattering, resonances, and wave packet propagation are equally important.

### 3. Python Visualization

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 1, 500)
for n in [1, 2, 3]:
    psi = np.sin(n * np.pi * x)
    plt.plot(x, psi, label=f"n={n}")

plt.legend()
plt.title("First three eigenstates of the infinite square well")
plt.grid(alpha=0.3)
plt.show()
```

### 4. Suggested Searches

- search: infinite square well eigenstates visualization
- search: semiclassical quantum wave packet animation
- search: Schrodinger operator microlocal analysis intuition

### 5. Worked Example

In the infinite square well on $$ [0,1] $$,
$$ \psi_n(x)=\sin(n\pi x), \qquad E_n=n^2\pi^2. $$
These states are the most concrete example of discrete energy levels appearing as the spectrum of a self-adjoint operator.

### 6. Difficulty Layering

**Undergraduate level.** Relate one-dimensional quantum mechanics to familiar eigenvalue problems.

**Graduate level.** Connect to self-adjointness, scattering, resonances, and semiclassical concentration.

## Video tham khảo

- xem trước: [Math of QM: 5.7. Spectral Theorem for Unbounded Selfadjoint Operators](https://www.youtube.com/watch?v=cdOkiNIONSc) — Roland Speicher, English. Roland Speicher on the spectral theorem for unbounded self-adjoint operators.
- [Maciej Zworski - Microlocal methods for operators with analytic coefficients III](https://www.youtube.com/watch?v=9MbKr2z9fxs) — Erwin Schrödinger International Institute for Mathematics and Physics (ESI), English. The microlocal analysis used to study those quantum operators.
- [Spectral Theorem For Dummies - 3Blue1Brown Summer of Math Exposition #SoME1](https://www.youtube.com/watch?v=4zD8Kd3HgJA) — Jacqueline Doan, English. A geometric spectral theorem as the finite-dimensional analogy.
