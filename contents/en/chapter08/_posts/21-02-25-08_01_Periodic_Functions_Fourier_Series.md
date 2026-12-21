---
layout: post
title: "08-01 Periodic Functions and Fourier Series"
chapter: '08'
order: 1
owner: Course Team
lang: en
categories:
- chapter08
lesson_type: required
---

In December 1807, Joseph Fourier stood before the Institut de France and made a claim so outrageous that Lagrange publicly refused to believe it: *any* periodic function—even a jagged sawtooth or a discontinuous square wave with vertical cliffs—can be built entirely by adding together infinitely smooth sines and cosines. How could infinitely differentiable waves possibly add up to a sharp corner?

That single audacious idea revolutionized mathematics, forced nineteenth-century analysts to invent the modern definition of a function and the Riemann/Lebesgue integrals, and today powers everything from MP3 audio compression and MRI scanners to PDE solvers.

## Key ideas: Periodic Geometry and Trigonometric Series

1. **Periodicity and Fundamental Period $$ T = 2L $$:** A function satisfies $$ f(x + T) = f(x) $$ for all $$ x $$. Any integer multiple of $$ T $$ is also a period, and integrating a $$ T $$-periodic function over *any* interval of length $$ T $$ (such as $$ [-L, L] $$ or $$ [0, 2L] $$) yields the exact same value—a translation symmetry we exploit constantly.
2. **Harmonic Basis $$ \{1, \cos(n\pi x/L), \sin(n\pi x/L)\} $$:** Each integer $$ n \ge 1 $$ adds a wave that completes exactly $$ n $$ full cycles on $$ [-L, L] $$. Because every term shares the period $$ 2L $$, any convergent linear combination automatically inherits periodicity $$ 2L $$.
3. **Orthogonality in $$ L^2([-L, L]) $$ (The Engine of Decomposition):** On $$ [-L, L] $$, distinct basis functions have zero inner product: $$ \int_{-L}^L \cos\!\left(\frac{m\pi x}{L}\right)\cos\!\left(\frac{n\pi x}{L}\right) dx = L\delta_{mn} $$, $$ \int_{-L}^L \sin\!\left(\frac{m\pi x}{L}\right)\sin\!\left(\frac{n\pi x}{L}\right) dx = L\delta_{mn} $$, and every cosine is orthogonal to every sine.
4. **DC Offset $$ \frac{a_0}{2} $$ (Average Value):** The constant term $$ \frac{a_0}{2} = \frac{1}{2L}\int_{-L}^L f(x)\,dx $$ captures the vertical mean of the signal, while the oscillating modes sculpt all deviations around that mean.

### Worked example: Verifying Orthogonality and Finding the Fundamental Period of a Composite Signal

**Problem:** (a) Find the fundamental period $$ T $$ of $$ f(x) = 3\cos(2x) - 5\sin(3x) $$. (b) Explicitly verify the orthogonality integral $$ \int_{-\pi}^{\pi} \cos(2x)\cos(3x)\,dx = 0 $$ and compute the squared norm $$ \int_{-\pi}^{\pi} \sin^2(3x)\,dx $$.

1. **Find the fundamental period of $$ f(x) $$:**
   - $$ \cos(2x) $$ has fundamental period $$ T_1 = \frac{2\pi}{2} = \pi $$.
   - $$ \sin(3x) $$ has fundamental period $$ T_2 = \frac{2\pi}{3} $$.
   We need the smallest positive $$ T $$ that is an integer multiple of both $$ \pi $$ and $$ \frac{2\pi}{3} $$. Testing multiples of $$ \pi $$: $$ T = \pi = \frac{3}{2} T_2 $$ (not an integer multiple of $$ T_2 $$); $$ T = 2\pi = 2 T_1 = 3 T_2 $$. Thus the fundamental period is $$ T = 2\pi $$ (so $$ L = \pi $$).
2. **Verify $$ \int_{-\pi}^{\pi} \cos(2x)\cos(3x)\,dx = 0 $$ via product-to-sum:**
   Use $$ \cos A \cos B = \frac{1}{2}\bigl[\cos(A - B) + \cos(A + B)\bigr] $$:
   $$ \int_{-\pi}^{\pi} \cos(2x)\cos(3x)\,dx = \frac{1}{2}\int_{-\pi}^{\pi} \bigl[\cos(x) + \cos(5x)\bigr]\,dx = \frac{1}{2}\left[\sin x + \frac{\sin(5x)}{5}\right]_{-\pi}^{\pi} = 0. $$
3. **Compute the squared norm of $$ \sin(3x) $$:**
   Use $$ \sin^2\theta = \frac{1 - \cos(2\theta)}{2} $$:
   $$ \int_{-\pi}^{\pi} \sin^2(3x)\,dx = \frac{1}{2}\int_{-\pi}^{\pi} \bigl[1 - \cos(6x)\bigr]\,dx = \frac{1}{2}\left[x - \frac{\sin(6x)}{6}\right]_{-\pi}^{\pi} = \frac{1}{2}(2\pi) = \pi. $$
   Notice this equals $$ L = \pi $$, independent of the harmonic index $$ n = 3 $$—that uniform normalization is what makes the Euler–Fourier formulas so clean!

### Narrated Explainer Reel (Vietnamese): Orthogonality of Sine & Cosine via Inner Product

<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:10px;background:#050508;" src="{{ site.baseurl }}/public/videos/reels/de-0801-fourier-orthogonality-vi.mp4"></video>

67-second narrated reel (Vietnamese audio, adapted from Prof. Gilbert Strang's Lecture 8.1): from perpendicular vectors to the function inner product, sweeping $$\cos(7x)\cos(12x)$$ to $$0$$ versus $$\cos^2(7x)$$ accumulating to $$\pi$$.

## Learning Objectives

This lesson introduces Fourier series as the central method for representing periodic functions by trigonometric modes. Students should understand why periodic structure naturally leads to sine and cosine bases, how orthogonality makes the expansion possible, and why Fourier series become one of the main analytic tools for PDEs.

## Prerequisites

Students should know basic trigonometric identities, definite integrals, and the idea of approximating a complicated function by simpler ones. Some familiarity with orthogonality from linear algebra or Sturm-Liouville theory is helpful, but the first encounter with Fourier series can remain strongly intuitive.

## Introduction

![Periodic functions and Fourier series]({{ site.imgurl }}/chapter_img/chapter08/01_periodic_functions_fourier_series.svg)

One of the deepest themes in applied mathematics is that complicated behavior can often be decomposed into simple modes. For periodic phenomena, the simplest modes are the sine and cosine waves. Fourier's insight was that these waves are not merely convenient examples. They form a natural language for periodic structure.

This idea is powerful because periodic phenomena appear everywhere: acoustics, heat flow, wave motion, signal processing, and quantum models. When we pass from the original function to its Fourier series, we stop viewing the function only as a graph and begin viewing it as a superposition of frequencies.

## Concept in Three Ways

### Intuitive View

Imagine listening to a musical tone. What seems like a single sound may actually be a mixture of a fundamental frequency and several harmonics. Fourier series do the same thing mathematically: they break a periodic function into its harmonic ingredients.

### Visual View

If we begin with one cosine wave, we get a smooth, simple oscillation. Adding a second harmonic changes the shape slightly. Adding more harmonics allows sharper corners, flatter plateaus, or steeper transitions. The partial sums become progressively better approximations to the original periodic graph.

### Formal View

For a function $$ f(x) $$ of period $$ 2L $$, the Fourier series is written as
$$
f(x) \sim \frac{a_0}{2} + \sum_{n=1}^{\infty} \left(a_n \cos \frac{n\pi x}{L} + b_n \sin \frac{n\pi x}{L}\right).
$$
The coefficients are chosen so that the trigonometric modes capture the contribution of each harmonic frequency.

## Why the Idea Matters

Fourier series are far more than a clever approximation trick. They are one of the main bridges between ODE ideas and PDE ideas. In earlier chapters, eigenfunctions arose from boundary value problems. Here, trigonometric modes play a similar role, but now for periodic functions. Later, these same expansions will solve the heat equation, wave equation, and Laplace equation in classical domains.

The deeper lesson is that functions can be analyzed structurally rather than only pointwise. Instead of asking only what value $$ f(x) $$ takes at each point, we ask which frequencies are present and how strongly they contribute.

## Common Misconceptions

### "A Fourier series is just a polynomial approximation with trig functions"

Not really. A polynomial approximation is local and often tied to behavior near one point, while a Fourier series is global and organized by periodic harmonics.

### "Any periodic function is automatically equal to its Fourier series everywhere"

No. Convergence is subtle. In many important cases the series converges pointwise or in mean square, but not always in the strongest possible sense.

### "The coefficients are arbitrary fitting constants"

No. They are determined by orthogonality and encode the true harmonic content of the function.

### "Fourier series matter only in pure mathematics"

False. They are foundational in acoustics, signal analysis, heat conduction, vibrations, and spectral theory.

## Suggested Learning Path

### Step 1: Start with periodicity

Students should first be convinced that periodic functions deserve special treatment because repeating structure suggests repeating basis functions.

### Step 2: Introduce the sine and cosine modes

These are the simplest periodic building blocks and already carry the language of frequency.

### Step 3: Build the idea of superposition

A complicated periodic function can be approximated by combining many simple modes.

### Step 4: Prepare for coefficient formulas

Once the representation is believable, the natural next question is how to determine the amplitudes of the modes.

### Checkpoints

- Can students explain why periodic functions suggest trigonometric building blocks?
- Do they understand the meaning of harmonics and frequency?
- Can they interpret a Fourier series as a mode decomposition rather than just a formula?

## Worked Examples

### Example 1: A Pure Harmonic

If
$$ f(x)=\cos x, $$
then the Fourier series is trivial: only one cosine mode is present. This is the simplest possible example of harmonic decomposition.

### Example 2: A Combination of Modes

If
$$ f(x)=2\cos x+3\sin 2x, $$
then the Fourier series already shows its structure directly. The function is built from two distinct harmonics, one at the fundamental frequency and one at the second harmonic.

### Example 3: A Nonsinusoidal Periodic Function

A square wave or sawtooth wave looks nothing like a sine curve, yet it can still be built from infinitely many harmonics. This example is often the first moment students feel the real power of Fourier's idea.

## Conceptual Questions

1. Why are sine and cosine functions natural for periodic problems?
2. Why should one expect more complicated periodic functions to require more harmonics?
3. Why is harmonic decomposition useful even before discussing convergence details?

## Application Problems

1. In acoustics, how does a Fourier series help distinguish a pure tone from a rich musical sound?
2. In heat conduction on a finite rod, why do periodic expansions naturally arise in time-dependent solutions?
3. In signal processing, why is a frequency-based description often more useful than a raw time-domain graph?

## Interactive Teaching Strategies

- Let students compare a simple sine wave with a square-wave approximation built from several harmonics.
- Ask them to identify the fundamental period and sketch the first few trigonometric modes on the same interval.
- Use sound or signal examples to connect mathematics with physical intuition.
- Emphasize the phrase "frequency content" repeatedly until the idea becomes natural.

## Differentiation

### Support for Struggling Students

Students needing support should work first with concrete periodic examples and low-order partial sums before worrying about general formulas.

### Challenge for Advanced Students

Advanced students can begin asking why orthogonality works so well, how convergence should be measured, and why Fourier series resemble eigenfunction expansions from previous chapters.

## Summary

Fourier series translate periodic structure into harmonic building blocks. They mark a major conceptual shift: instead of viewing a function only by its graph, we begin viewing it through its frequencies. This spectral point of view will power much of the remaining course.

## Extended: Applications, Intuition, and Visualization

### 1. Real-World Applications

#### Alternating-current signals
- Problem: Periodic current or voltage signals are rarely pure sines, but they can still be decomposed into harmonics.
- Model:
$$
f(x)\sim \frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos(nx)+b_n\sin(nx)\right).
$$
- Assumptions and limitations: The signal is modeled as periodic and integrable over one period.
- Interpretation: Fourier series convert a complicated periodic waveform into simpler frequency components.

#### Mechanical or acoustic oscillations
- Problem: A measured periodic vibration may be distorted, nonsmooth, or far from sinusoidal.
- Model: Represent the periodic profile by its Fourier series.
- Assumptions and limitations: The representation is global over a whole period; pointwise convergence near jumps can be subtle.
- Interpretation: Each sine or cosine term is one harmonic mode contributing to the full oscillation.

### 2. Additional Intuition and Connections

Fourier series are a special case of the eigenfunction-expansion viewpoint from Chapter 7, but now the sine-cosine basis is selected by periodic geometry. A common pitfall is to view Fourier series as merely an approximation trick. In reality they are a full mode language for boundary value problems, PDEs, and signal analysis.

### 3. Python Visualization

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-np.pi, np.pi, 1000)
f = np.sign(x)

S = np.zeros_like(x)
for k in range(1, 10, 2):
    S += (4 / (np.pi * k)) * np.sin(k * x)

plt.plot(x, f, label="square wave", color="black")
plt.plot(x, S, "--", label="5 odd Fourier modes")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Fourier series of a square wave")
plt.legend()
plt.grid(alpha=0.3)
plt.show()
```

### 4. Suggested Searches

- search: Fourier series square wave animation
- search: harmonic decomposition periodic signal
- search: Gibbs phenomenon introductory visualization

### 5. Worked Example

For the odd square wave
$$
f(x)=
\begin{cases}
1, & 0<x<\pi,\\
-1, & -\pi<x<0,
\end{cases}
$$
only sine coefficients remain:
$$
b_n=\frac{2}{\pi}\int_0^{\pi}\sin(nx)\,dx
=
\begin{cases}
\frac{4}{n\pi}, & n\ \text{odd},\\
0, & n\ \text{even}.
\end{cases}
$$
Thus
$$
f(x)\sim \frac{4}{\pi}\left(\sin x+\frac{1}{3}\sin 3x+\frac{1}{5}\sin 5x+\cdots\right).
$$

### 6. Difficulty Layering

**Undergraduate level.** Understand how periodic functions are represented by sine and cosine modes and compute basic examples.

**Graduate level.** Emphasize the $$ L^2 $$ Hilbert-space picture and the spectral viewpoint on periodic operators.

## Video tham khảo

- xem trước: [But what is a Fourier series?  From heat flow to drawing with circles &#124; DE4](https://www.youtube.com/watch?v=r6sGWTCMz2k) — 3Blue1Brown, English. From heat flow to drawing with circles: what a Fourier series is doing.
- [Intro to FOURIER SERIES: The Big Idea](https://www.youtube.com/watch?v=wmCIrpLBFds) — Dr. Trefor Bazett, English. Trefor Bazett on the big idea before the coefficient formulas.
- [TTV: Chuỗi Fourier - Chuỗi có thể vẽ bất kỳ hình dạng gì mà bạn muốn](https://www.youtube.com/watch?v=Ya-feoX0Qkk) — Toán Thú Vị, Vietnamese. Toán Thú Vị shows, in Vietnamese, that a Fourier series can draw a shape.

## References

- Haberman, Chapter 3: standard introduction to Fourier series and periodic expansions.
- Evans, Appendix: concise perspective connecting Fourier analysis to PDEs.
