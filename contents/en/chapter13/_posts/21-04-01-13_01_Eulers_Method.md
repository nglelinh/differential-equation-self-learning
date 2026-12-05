---
layout: post
title: "13-01 Euler's Method"
chapter: '13'
order: 1
owner: Course Team
lang: en
categories:
- chapter13
lesson_type: required
---

> **Storytelling Hook:** Imagine navigating a winding mountain trail in dense fog using only a compass that tells you the slope right beneath your boots. Walk straight along that tangent for a short stride $$h$$, check your compass again, and repeat. That humble tangent-line march is **Euler's Method**—the ancestor of every time-stepping algorithm in computational science, and the clearest laboratory for seeing how numerical error behaves.

## Learning Objectives

This lesson introduces Euler's method as the first numerical scheme for ordinary differential equations. Students should understand how tangent-line approximation leads to a step-by-step update rule, how forward and backward Euler differ, and why discretization error must be analyzed carefully.

## Prerequisites

Students should know first-order ODEs, slope fields, and the geometric meaning of a derivative as local linear approximation. These ideas are reviewed in Lesson 13.00.

## Key ideas: Geometry and Error Structure of Euler's Method

Understanding Euler's method deeply prepares you for every modern Runge–Kutta and implicit integrator:

1. **Tangent-Line Approximation from Taylor's Theorem:** Writing $$y(t_n + h) = y(t_n) + h y'(t_n) + \frac{h^2}{2}y''(\xi_n)$$ shows that forward Euler drops the $$O(h^2)$$ curvature term at each step, incurring local truncation error $$\frac{h}{2}y''(\xi_n) = O(h)$$ per unit time.
2. **Global Error Bound via Discrete Grönwall Inequality:** When $$f(t,y)$$ is Lipschitz in $$y$$ with constant $$L$$, global error satisfies $$\vert y(t_N) - y_N\vert  \le \frac{h M}{2L}(e^{L(t_N - t_0)} - 1) = O(h)$$, proving first-order convergence as $$h \to 0$$.
3. **Explicit vs. Implicit (Backward) Euler:** Evaluating the slope at the *new* point, $$y_{n+1} = y_n + h f(t_{n+1}, y_{n+1})$$, still has $$O(h)$$ accuracy but requires solving an equation at each step—rewarding you with unconditional A-stability for decaying modes.
4. **Geometric Bias on Curved Trajectories:** Because forward Euler steps along the tangent, it systematically overshoots outward on convex orbits (such as circular harmonic oscillators, where energy grows by a factor of $$1 + h^2\omega^2$$ every step).

## Introduction

![Euler's method]({{ site.imgurl }}/chapter_img/chapter13/01_eulers_method.svg)

Exact ODE solutions are elegant, but in applications they are often unavailable or impractical. Numerical methods begin with a simple idea: if we know the derivative at the current point, then for a short time we can approximate the true solution by its tangent line.

Euler's method is the most basic realization of that idea. It is simple enough to derive in minutes and deep enough to launch the whole study of numerical differential equations.

## Concept in Three Ways

### Intuitive View

We move along the solution curve by taking short linear steps in the direction indicated by the ODE. Each step uses the current slope to predict the next value.

### Visual View

On a graph, Euler's method replaces the smooth solution curve by a polygonal path made from tangent-line segments. The smaller the time step, the better this polygon tracks the true solution.

### Formal View

For an initial value problem
$$ y' = f(t,y), \qquad y(t_0)=y_0, $$
with step size $$ h $$, forward Euler gives
$$ y_{n+1}=y_n+h f(t_n,y_n). $$
Backward Euler instead uses
$$ y_{n+1}=y_n+h f(t_{n+1},y_{n+1}), $$
which is implicit.

## Why the Method Matters

Euler's method is the first bridge from differential equations to algorithms. It teaches the central ideas of discretization, local truncation error, global error, and the tradeoff between simplicity and accuracy.

It also introduces a foundational insight: a good continuous model does not automatically produce a good numerical method. Stability and error behavior must be studied on their own terms.

## Common Misconceptions

### "Euler's method is too simple to matter"

No. It is the prototype from which many numerical ideas grow.

### "Smaller step size always solves every problem"

Not completely. It helps, but stiffness and stability can still create major issues.

### "Forward and backward Euler are basically the same"

No. One is explicit and simple, the other implicit and often more stable.

## Suggested Learning Path

### Step 1: Start from tangent-line approximation

Students should understand the geometric origin of the update rule.

### Step 2: Derive forward Euler

The derivation should feel natural from linearization.

### Step 3: Compare with backward Euler

This introduces the idea of implicit versus explicit schemes.

### Step 4: Discuss error and stability

Students should see immediately that computation is not only about producing numbers.

### Checkpoints

- Can students explain why the Euler update is a tangent-line step?
- Do they understand the difference between explicit and implicit forms?
- Can they say why repeated small local errors accumulate into global error?

## Worked Examples


### Worked example: Halving the Step Size to Verify $$O(h)$$ Convergence

Approximate $$y(1) = e \approx 2.71828$$ for the IVP $$y' = y$$, $$y(0) = 1$$ using forward Euler with $$h = 0.25$$ ($$N = 4$$) and then with $$h = 0.125$$ ($$N = 8$$), and check the error ratio.

1. **Write the closed-form Euler recurrence:** Since $$f(t,y) = y$$, $$y_{n+1} = y_n + h y_n = (1 + h)y_n$$, so $$y_N = (1 + h)^N$$.
2. **Run with $$h = 0.25$$ ($$N = 4$$):**
   $$y_1 = 1.25, \quad y_2 = 1.5625, \quad y_3 = 1.953125, \quad y_4 = (1.25)^4 = \frac{625}{256} \approx 2.44141.$$
   Global error at $$t = 1$$: $$E(0.25) = |e - y_4| \approx |2.71828 - 2.44141| = 0.27687$$.
3. **Halve the step size to $$h = 0.125$$ ($$N = 8$$):**
   $$y_8 = (1.125)^8 = \left(\frac{9}{8}\right)^8 \approx 2.56578.$$
   Global error at $$t = 1$$: $$E(0.125) = |e - y_8| \approx |2.71828 - 2.56578| = 0.15250$$.
4. **Compute the empirical convergence order $$p \approx \log_2\big(E(h)/E(h/2)\big)$$:**
   $$\frac{E(0.25)}{E(0.125)} \approx \frac{0.27687}{0.15250} \approx 1.816 \implies p \approx \log_2(1.816) \approx 0.86 \to 1.$$
   Halving $$h$$ roughly halves the global error—precisely the signature of a first-order method (and note that as $$N \to \infty$$, $$(1 + 1/N)^N \to e$$ with asymptotic error $$\frac{e}{2}h \approx 1.359 h$$).

### Example 1: Exponential Growth

For $$ y'=y $$, Euler's method approximates the exponential solution with repeated multiplicative updates.

### Example 2: Decay Equation

For $$ y'=-ky $$, Euler's method shows how numerical decay depends on the step size and can even misbehave if the step is poorly chosen.

### Example 3: Backward Euler Stability

For a rapidly decaying problem, backward Euler often remains stable when forward Euler struggles.

## Conceptual Questions

1. Why is Euler's method naturally connected to local linearization?
2. Why do local errors accumulate globally?
3. Why does implicitness matter for stability?

## Application Problems

1. Why is Euler's method often the first method implemented in simulation software?
2. In population modeling, why might a large time step produce misleading behavior?
3. Why are stiff problems a challenge for explicit methods?

## Interactive Teaching Strategies

- Plot one exact solution and one Euler polygon on the same graph.
- Have students compute several steps by hand for a simple ODE.
- Compare forward and backward Euler qualitatively before formal stability analysis.
- Reinforce the phrase "continuous model, discrete update rule."

## Differentiation

### Support for Struggling Students

Students needing support should work visually with tangent-line steps and simple test equations.

### Challenge for Advanced Students

Advanced students can explore consistency, convergence, and the stability region of Euler methods.

## Summary

Euler's method is the first numerical stepping scheme for ODEs and the conceptual foundation of numerical differential equations. It introduces approximation, stability, and error in their most accessible form.

> See the full gallery of chapter interactives here: [Chapter 13 Interactive Gallery]({{ site.baseurl }}/contents/en/chapter13/13_09_Interactive_Gallery/)

## Extended: Applications, Intuition, and Visualization

### 1. Real-World Applications

#### Orbital mechanics and celestial motion
- Problem: When closed-form solutions are inconvenient, we update position and velocity step by step.
- Model: Write
$$ \mathbf{y}' = f(t,\mathbf{y}), $$
then apply forward Euler:
$$
\mathbf{y}_{n+1}=\mathbf{y}_n+h f(t_n,\mathbf{y}_n).
$$
- Assumptions and limitations: The time step must be small enough; forward Euler can drift in phase and energy.
- Interpretation: The method turns an ODE into a step-by-step computational rule.

#### Population or capital growth
- Problem: We want a quick discrete approximation for
$$ y'=ky. $$
- Model:
$$ y_{n+1}=y_n+hky_n=(1+hk)y_n. $$
- Assumptions and limitations: Constant growth rate; large steps produce significant global error.
- Interpretation: Euler makes the link between continuous growth and discrete compounding explicit.

### 2. Additional Intuition and Connections

Forward Euler follows the tangent line at the beginning of each step, so it is the most natural first-order discretization. The deeper lesson is not just the formula, but the perspective: every numerical method replaces a smooth evolution law with a discrete update rule. A common pitfall is to think smaller steps always solve every problem; for stiff systems, stability matters just as much as local accuracy.

### 3. Python Visualization

```python
import numpy as np
import matplotlib.pyplot as plt

f = lambda t, y: y
t0, y0, h = 0.0, 1.0, 0.25
N = 12
t = np.linspace(t0, t0 + N * h, N + 1)
y = np.zeros(N + 1)
y[0] = y0

for n in range(N):
    y[n + 1] = y[n] + h * f(t[n], y[n])

tt = np.linspace(t0, t[-1], 400)
plt.plot(tt, np.exp(tt), label="exact solution")
plt.plot(t, y, "o-", label="forward Euler")
plt.legend()
plt.title("Forward Euler for y' = y")
plt.grid(alpha=0.3)
plt.show()
```

### 4. Suggested Searches

- search: Euler method slope field animation
- search: forward vs backward Euler stability visualization
- search: tangent line numerical ODE intuition

### 4a. Interactive Web Illustration

{% include interactive-frame.html title="Forward Euler: exact versus numerical solution" description="Adjust lambda, step size, and the initial value to see directly how global error behaves in the forward Euler method." path="interactives/chapter13/euler-method-en.html" height="620px" %}

### 5. Worked Example

For
$$ y'=y, \qquad y(0)=1, $$
with step $$ h=0.5 $$, forward Euler gives
$$ y_1=1+0.5(1)=1.5, \qquad y_2=1.5+0.5(1.5)=2.25. $$
Meanwhile the exact value at $$ t=1 $$ is $$ e \approx 2.718 $$. This clearly shows how short linear steps approximate exponential growth only gradually.

### 6. Difficulty Layering

**Undergraduate level.** Derive Euler from tangent-line approximation and estimate error on simple ODEs.

**Graduate level.** Connect to consistency, absolute stability, and modified equations.

## Video tham khảo

- xem trước: [Deriving Forward Euler and Backward/Implicit Euler Integration Schemes for Differential Equations](https://www.youtube.com/watch?v=MstPeOTCVzQ) — Steve Brunton, English. Brunton derives forward Euler and implicit Euler.
- [Numerical Integration of ODEs with Forward Euler and Backward Euler in Python and Matlab](https://www.youtube.com/watch?v=ITFolyl_66U) — Steve Brunton, English. The same two schemes coded and compared.
- [Euler's Method &#124; MIT 18.03SC Differential Equations, Fall 2011](https://www.youtube.com/watch?v=X5-ucBtneVM) — MIT OpenCourseWare, English. MIT's short lecture on Euler's method for y'=f(x,y).

## References

- Ascher & Petzold: introductory discussion of one-step ODE methods.
