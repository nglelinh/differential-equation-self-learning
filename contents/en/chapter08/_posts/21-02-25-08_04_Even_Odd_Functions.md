---
layout: post
title: "08-04 Even and Odd Functions"
chapter: '08'
order: 4
owner: Course Team
lang: en
categories:
- chapter08
lesson_type: required
---

Before you ever touch integration by parts on a Fourier coefficient, pause and look at the mirror symmetry of $$ f(x) $$ across the vertical axis. A symmetric arch ($$ f(-x) = f(x) $$) cannot contain a single sine wave, because every sine wave is antisymmetric; an antisymmetric wave ($$ f(-x) = -f(x) $$) cannot contain a single cosine wave or constant offset. Recognizing parity instantly cuts your integration workload in half—and reveals a deep algebraic decomposition that every function on $$ [-L, L] $$ obeys.

## Key ideas: Parity Symmetry and Orthogonal Subspaces

1. **Direct-Sum Decomposition $$ L^2([-L, L]) = L^2_{\text{even}} \oplus L^2_{\text{odd}} $$:** Every function $$ f(x) $$ splits uniquely into an even part $$ f_e(x) = \frac{f(x) + f(-x)}{2} $$ and an odd part $$ f_o(x) = \frac{f(x) - f(-x)}{2} $$. Because $$ \int_{-L}^L f_e(x) f_o(x)\,dx = 0 $$, the even and odd subspaces are mutually orthogonal!
2. **Even Functions Produce Pure Cosine Series:** If $$ f(-x) = f(x) $$, then $$ b_n = 0 $$ for all $$ n \ge 1 $$, and $$ a_n = \frac{2}{L}\int_0^L f(x)\cos\!\left(\frac{n\pi x}{L}\right)dx $$ for $$ n \ge 0 $$.
3. **Odd Functions Produce Pure Sine Series:** If $$ f(-x) = -f(x) $$, then $$ a_n = 0 $$ for all $$ n \ge 0 $$, and $$ b_n = \frac{2}{L}\int_0^L f(x)\sin\!\left(\frac{n\pi x}{L}\right)dx $$ for $$ n \ge 1 $$.
4. **Continuity Advantage of Even Extensions:** Notice that for $$ f(x) = \vert x\vert  $$ on $$ [-\pi, \pi] $$, even symmetry matches $$ f(-\pi) = f(\pi) = \pi $$, eliminating the boundary jump and upgrading coefficient decay from $$ O(1/n) $$ to $$ O(1/n^2) $$!

### Worked example: Pure Cosine Series of $$ f(x) = \vert x\vert  $$ on $$ [-\pi, \pi] $$ and Basel-Type Identity

**Problem:** Compute the Fourier series of $$ f(x) = \vert x\vert  $$ on $$ [-\pi, \pi] $$, verify its $$ O(1/n^2) $$ decay, and evaluate at $$ x = 0 $$ to prove $$ \sum_{k=0}^\infty \frac{1}{(2k+1)^2} = \frac{\pi^2}{8} $$.

1. **Check parity:** $$ f(-x) = \vert -x\vert  = \vert x\vert  = f(x) $$ is **even**, so $$ b_n = 0 $$ for all $$ n \ge 1 $$.
2. **Compute $$ a_0 $$:**
   $$ a_0 = \frac{2}{\pi}\int_0^\pi x\,dx = \frac{2}{\pi}\left[\frac{x^2}{2}\right]_0^\pi = \pi \implies \frac{a_0}{2} = \frac{\pi}{2}. $$
3. **Compute $$ a_n $$ for $$ n \ge 1 $$ via integration by parts:**
   $$ a_n = \frac{2}{\pi}\int_0^\pi x\cos(nx)\,dx = \frac{2}{\pi}\left\{\left[\frac{x\sin(nx)}{n}\right]_0^\pi - \frac{1}{n}\int_0^\pi \sin(nx)\,dx\right\} = \frac{2}{\pi}\left[\frac{\cos(nx)}{n^2}\right]_0^\pi = \frac{2}{\pi}\cdot\frac{(-1)^n - 1}{n^2}. $$
   - For **even $$ n $$**: $$ (-1)^n - 1 = 0 \implies a_{2k} = 0 $$.
   - For **odd $$ n = 2k + 1 $$**: $$ (-1)^n - 1 = -2 \implies a_{2k+1} = -\frac{4}{\pi(2k+1)^2} $$.
4. **Assemble the series and evaluate at $$ x = 0 $$:**
   $$ |x| = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=0}^{\infty} \frac{\cos((2k+1)x)}{(2k+1)^2}. $$
   Because $$ |x| $$ is continuous everywhere (including $$ f(-\pi) = f(\pi) = \pi $$), convergence is uniform! Plugging in $$ x = 0 $$ gives:
   $$ 0 = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=0}^{\infty} \frac{1}{(2k+1)^2} \implies \sum_{k=0}^{\infty} \frac{1}{(2k+1)^2} = \frac{\pi^2}{8}. $$

### Narrated Explainer Reel (Vietnamese): Dirac Delta $$\delta(x)$$ Contains All Frequencies Equally

<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:10px;background:#050508;" src="{{ site.baseurl }}/public/videos/reels/de-0803-fourier-dirac-delta-vi.mp4"></video>

67-second narrated reel (Vietnamese audio, adapted from Prof. Gilbert Strang's Lecture 8.1): even symmetry kills every $$b_n$$, every cosine coefficient equals $$1/\pi$$, and the partial sums $$S_N(x)$$ interfere constructively at $$x = 0$$ into a towering spike.

## Learning Objectives

This lesson shows how symmetry simplifies Fourier computation. Students should recognize even and odd functions, know why cosine series correspond to even symmetry and sine series to odd symmetry, and use symmetry to reduce coefficient calculations.

## Prerequisites

Students should know the Fourier coefficient formulas and the definitions of even and odd functions.

## Introduction

![Even and odd functions]({{ site.imgurl }}/chapter_img/chapter08/04_even_odd_functions.svg)

One of the most satisfying features of Fourier analysis is that symmetry immediately simplifies the work. Instead of computing every coefficient, one can often determine in advance that half of them must vanish.

This is not merely a computational convenience. It reveals a deep match between the symmetry of the function and the symmetry of the trigonometric basis.

## Concept in Three Ways

### Intuitive View

An even function mirrors perfectly across the vertical axis. Since cosine has the same kind of symmetry, cosine modes fit naturally. An odd function flips sign across the origin, and sine modes match that antisymmetry.

### Visual View

If a graph is symmetric left-right, the odd oscillations cancel when integrated over a symmetric interval. If a graph is antisymmetric, the even oscillations cancel instead.

### Formal View

- If $$ f $$ is even, then all sine coefficients vanish.
- If $$ f $$ is odd, then all cosine coefficients vanish.

This follows from parity and the symmetry of the interval $$ [-L,L] $$.

## Why Symmetry Matters

Symmetry reduces computation, but more importantly it teaches students to look for structural shortcuts before doing algebra. In many PDE settings, the symmetry of the data determines whether sine modes or cosine modes are more natural.

This is especially important in half-range expansions and in boundary-value problems where geometry or boundary conditions impose natural symmetry classes.

## Common Misconceptions

### "Even and odd are minor technical labels"

No. They determine the entire shape of the Fourier expansion.

### "A function must be purely even or purely odd"

No. Many functions contain both parts, and each part has its own harmonic expansion.

### "Symmetry is only about making integrals easier"

Not only. It also reflects the natural compatibility between a function and the basis functions used to represent it.

## Suggested Learning Path

### Step 1: Review parity definitions

Students should quickly recall what it means for a function to be even or odd.

### Step 2: Compare parity of sine and cosine

This makes the Fourier simplification almost inevitable.

### Step 3: Use symmetric integrals

Integrals of odd functions over symmetric intervals vanish.

### Step 4: Interpret the reduced expansion

Students should see why an even function gives a cosine series and an odd function gives a sine series.

### Checkpoints

- Can students classify a given function as even, odd, or neither?
- Do they understand why parity kills half the coefficients?
- Can they connect symmetry to the eventual PDE application?

## Worked Examples

### Example 1: Even Function

If $$ f(x)=x^2 $$ on a symmetric interval, then only cosine terms appear in its Fourier expansion.

### Example 2: Odd Function

If $$ f(x)=x $$ on a symmetric interval, then only sine terms appear.

### Example 3: Neither Even Nor Odd

A shifted function such as $$ f(x)=x+1 $$ contains both even and odd parts, so both sine and cosine coefficients generally appear.

## Conceptual Questions

1. Why do parity arguments eliminate entire families of coefficients?
2. Why does cosine naturally align with even symmetry?
3. Why is this lesson important before half-range expansions?

## Application Problems

1. In a PDE with symmetric initial data, why might only cosine modes appear?
2. In a string problem with antisymmetric displacement, why do sine modes become natural?
3. How can symmetry reveal physical constraints before any calculation is done?

## Interactive Teaching Strategies

- Ask students to classify several sample functions by parity before computing anything.
- Use graph symmetry rather than formulas alone.
- Let students predict which coefficients vanish and then verify by integration.
- Connect parity directly to later boundary-condition choices.

## Differentiation

### Support for Struggling Students

Students needing support should work with visual graph symmetry first, then move to algebraic parity arguments.

### Challenge for Advanced Students

Advanced students can decompose arbitrary functions into even and odd parts and analyze the Fourier implications.

## Summary

Parity is one of the simplest but most useful ideas in Fourier analysis. It turns symmetry into computational efficiency and conceptual clarity, and it prepares the way for half-range expansions and PDE mode selection.

## Extended: Applications, Intuition, and Visualization

### 1. Real-World Applications

#### Symmetric signals
- Problem: Many physical profiles are symmetric or antisymmetric about the origin.
- Model:
$$ f(-x)=f(x)\quad \text{or}\quad f(-x)=-f(x). $$
- Assumptions and limitations: The interval must be symmetric, such as $$ [-L,L] $$.
- Interpretation: Even functions keep only cosine terms, while odd functions keep only sine terms.

#### Symmetric string or rod data
- Problem: Initial shapes or thermal profiles may have symmetry that kills half the Fourier coefficients automatically.
- Model: Fourier expansion using even or odd symmetry.
- Assumptions and limitations: The symmetry must actually match the domain and extension being used.
- Interpretation: Symmetry acts as a natural mode filter.

### 2. Additional Intuition and Connections

Even-odd decomposition is more than a shortcut for integrals. It reflects the symmetry of the problem itself. A common pitfall is to use even-odd rules without checking whether the interval is symmetric. This lesson also prepares the half-range expansion idea, where symmetry is created deliberately by extension.

### 3. Python Visualization

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-np.pi, np.pi, 1000)
even_f = np.abs(x)
odd_f = x

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(x, even_f)
axes[0].set_title("Even function")
axes[1].plot(x, odd_f)
axes[1].set_title("Odd function")
for ax in axes:
    ax.axvline(0, color="gray", lw=1)
    ax.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

### 4. Suggested Searches

- search: even odd Fourier series visualization
- search: symmetry Fourier coefficients
- search: cosine sine series interpretation

### 5. Worked Example

For
$$ f(x)=\lvert x\rvert,\qquad -\pi<x<\pi, $$
the function is even, so
$$ b_n=0. $$
Only the cosine coefficients remain:
$$ a_n=\frac{2}{\pi}\int_0^{\pi}x\cos(nx)\,dx. $$
Symmetry removes half the coefficient work immediately.

### 6. Difficulty Layering

**Undergraduate level.** Identify even and odd functions and use symmetry to simplify coefficient calculations.

**Graduate level.** Connect symmetry to group actions and mode selection in PDE problems.

## Video tham khảo

- xem trước: [Fourier sine and cosine series &#124; Lecture 50 &#124; Differential Equations for Engineers](https://www.youtube.com/watch?v=v5aithNXpE0) — Jeffrey Chasnov, English. Jeffrey Chasnov on sine and cosine series, the even-odd simplification.
- [Manipulating Fourier Series &#124; MIT 18.03SC Differential Equations, Fall 2011](https://www.youtube.com/watch?v=v4YcejwdQC0) — MIT OpenCourseWare, English. MIT on manipulating series, including the parity that kills half the coefficients.
- [But what is a Fourier series?  From heat flow to drawing with circles &#124; DE4](https://www.youtube.com/watch?v=r6sGWTCMz2k) — 3Blue1Brown, English. See even and odd pieces inside a general series.

## References

- Haberman, Chapter 3: symmetry arguments in Fourier computation.
