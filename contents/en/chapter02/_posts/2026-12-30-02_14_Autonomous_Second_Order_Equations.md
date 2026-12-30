---
layout: post
title: "02-14 Autonomous Second-Order Equations and Conservative Systems"
chapter: '02'
order: 14
owner: Course Team
lang: en
categories:
- chapter02
lesson_type: required
---

A large-amplitude simple pendulum obeys the nonlinear ODE $$y'' + \frac{g}{L}\sin y = 0$$. Although its solution $$y(t)$$ cannot be expressed in elementary functions of time, the equation has a remarkable symmetry: the independent variable $$t$$ never appears explicitly! Substituting $$v = y'$$ reduces the second-order ODE to a first-order equation in the **Poincaré phase plane $$(y, v)$$**, revealing periodic oscillations, separatrices, saddle points, and energy conservation without ever solving for $$y(t)$$ explicitly (following Trench, Section 4.4).

## Learning Objectives

By the end of this lesson, you will be able to:

1. Recognize autonomous second-order ODEs $$y'' = F(y, y')$$ and convert them into the first-order phase-plane equation $$v\frac{dv}{dy} = F(y, v)$$.
2. Derive the **conservation of mechanical energy** $$\frac{1}{2}v^2 + P(y) = E$$ for conservative systems $$y'' + p(y) = 0$$.
3. Sketch and interpret phase portraits of the undamped and damped nonlinear pendulum (libration, separatrix, continuous rotation).
4. Classify equilibria $$(y_0, 0)$$ from the potential energy landscape $$P(y)$$ (local minimum $$\to$$ stable center; local maximum $$\to$$ unstable saddle).

## The Poincaré Phase Plane

> **Definition (Autonomous Second-Order ODE).**
> A second-order differential equation of the form
>
> $$y'' = F(y, y') \tag{1}$$
>
> where $$F$$ is independent of $$t$$, is called **autonomous**.

Letting velocity be $$v = y' = \frac{dy}{dt}$$, the chain rule gives

$$y'' = \frac{dv}{dt} = \frac{dv}{dy}\frac{dy}{dt} = v\frac{dv}{dy}.$$

Substituting into (1) yields the **phase-plane equivalent**:

$$v\frac{dv}{dy} = F(y, v). \tag{2}$$

The $$(y, v)$$-plane is the **Poincaré phase plane**. Each solution $$y(t)$$ traces a parametric **trajectory** $$(y(t), y'(t))$$ moving to the right in the upper half-plane ($$v > 0$$) and to the left in the lower half-plane ($$v < 0$$).

## Conservative Systems and Potential Energy

In classical mechanics, a particle of mass $$m$$ subjected to a position-dependent restoring force $$-m\,p(y)$$ and a velocity-dependent damping force $$-m\,q(y, y')y'$$ obeys:

$$y'' + q(y, y')y' + p(y) = 0. \tag{3}$$

When damping vanishes ($$q \equiv 0$$), the system is **conservative** (undamped):

$$y'' + p(y) = 0 \iff v\frac{dv}{dy} + p(y) = 0. \tag{4}$$

> **Theorem (Conservation of Energy — Trench, Section 4.4).**
> Let $$P(y) = \int p(y)\,dy$$ be an antiderivative of $$p(y)$$ (potential energy per unit mass). Along every trajectory of $$y'' + p(y) = 0$$, total mechanical energy is conserved:
>
> $$E(y, v) = \frac{1}{2}v^2 + P(y) = c.$$
>
> Phase trajectories are the level curves $$v = \pm\sqrt{2(c - P(y))}$$, symmetric across the $$y$$-axis ($$v = 0$$).

### Reading the Phase Portrait from $$P(y)$$

- **Equilibria:** Roots $$y_0$$ of $$p(y_0) = 0$$ correspond to critical points $$(y_0, 0)$$.
- **Potential Well ($$P'(y_0) = 0, P''(y_0) > 0$$):** Nearby level curves are nested closed ovals $$\to$$ **center** (stable periodic oscillations).
- **Potential Hilltop ($$P'(y_0) = 0, P''(y_0) < 0$$):** Trajectories approach and veer away along crossing branches $$\to$$ **saddle point** (unstable). The critical level curve passing through the saddle is the **separatrix**, dividing trapped oscillations from unbounded or rotational motion.

### Effect of Positive Damping ($$q(y, v) > 0$$)

Differentiating $$E(t) = \frac{1}{2}v^2 + P(y)$$ along solutions of (3) gives

$$\frac{dE}{dt} = v y'' + p(y)v = -q(y, v)\,v^2 \le 0.$$

Energy decreases monotonically, so trajectories cannot close—instead they **spiral inward** toward the bottom of a potential well (asymptotically stable equilibrium).

## Common Misconceptions

- **Reversing flow direction in the phase plane:** Because $$v = dy/dt$$, trajectories **always** move left-to-right when $$v > 0$$ and right-to-left when $$v < 0$$, regardless of $$p(y)$$.
- **Confusing $$v = 0$$ with an equilibrium:** At any point on the $$y$$-axis where $$p(y) \ne 0$$, the trajectory crosses the $$y$$-axis **vertically** ($$\frac{dv}{dy} = -\frac{p(y)}{v} \to \infty$$) and reverses direction.

## Worked Examples

### Example 1: The Undamped Nonlinear Pendulum (Trench, Example 4.4.2)

Analyze $$y'' + \sin y = 0$$ (with $$\frac{g}{L} = 1$$).

**Step 1 — Energy equation:**
Choose $$P(y) = \int_0^y \sin s\,ds = 1 - \cos y \ge 0$$. Conservation of energy yields:

$$\frac{1}{2}v^2 + (1 - \cos y) = E \implies v = \pm\sqrt{2(E - 1 + \cos y)}.$$

**Step 2 — Equilibria:**
$$\sin y = 0 \implies y = k\pi$$ ($$k \in \mathbb{Z}$$).
- $$y = 2n\pi$$ (hanging down): $$P''(2n\pi) = 1 > 0$$ $$\to$$ **centers** (stable).
- $$y = (2n+1)\pi$$ (inverted upright): $$P''((2n+1)\pi) = -1 < 0$$ $$\to$$ **saddles** (unstable), at critical energy $$E_{\text{crit}} = 2$$.

**Step 3 — Three dynamical regimes:**
1. **$$0 < E < 2$$ (Periodic oscillation):** Closed orbits around $$(2n\pi, 0)$$ with amplitude $$\lvert y \rvert \le \arccos(1 - E) < \pi$$.
2. **$$E = 2$$ (Separatrix):** $$v = \pm 2\cos\frac{y}{2}$$. The pendulum approaches the upright position $$y = \pm\pi$$ asymptotically as $$t \to \infty$$.
3. **$$E > 2$$ (Whirling / rotation):** $$v$$ never changes sign; the pendulum spins continuously over the top.

### Example 2: Double-Well Potential (Undamped Duffing Equation)

Analyze the conservative system $$y'' - y + y^3 = 0$$.

**Step 1 — Energy integral:**
With $$p(y) = y^3 - y$$, we have $$P(y) = \frac{y^4}{4} - \frac{y^2}{2}$$ and

$$\frac{1}{2}v^2 + \frac{y^4}{4} - \frac{y^2}{2} = E.$$

**Step 2 — Equilibria:**
Solving $$y(y^2 - 1) = 0$$ gives $$y = 0$$ ($$P''(0) = -1 < 0$$, **saddle** at $$E = 0$$) and $$y = \pm 1$$ ($$P''(\pm 1) = 2 > 0$$, two symmetric **centers** at $$E = -\frac{1}{4}$$).

**Step 3 — Figure-Eight Separatrix:**
Setting $$E = 0$$ gives

$$v^2 = y^2\!\left(1 - \frac{y^2}{2}\right),$$

a **figure-eight homoclinic orbit** enclosing both wells. For $$-\frac{1}{4} < E < 0$$, motion is trapped in one well; for $$E > 0$$, the particle oscillates back and forth across both wells.

### Example 3: Explicit Solution via Phase-Plane Reduction

Solve the initial value problem $$y'' = \frac{(y')^2}{y}$$, $$y(0) = 1$$, $$y'(0) = 2$$.

**Solution:** Setting $$v = y'$$ gives $$v\frac{dv}{dy} = \frac{v^2}{y}$$. Since $$v(0) = 2 \ne 0$$, dividing by $$v$$ yields $$\frac{dv}{v} = \frac{dy}{y} \implies v = ky$$. From $$y(0) = 1, v(0) = 2$$ we get $$k = 2$$, so $$y' = 2y$$ and therefore

$$y(t) = e^{2t}.$$

## Real-World Applications

- **Structural Buckling:** The double-well Duffing oscillator models a compressed elastic beam with two symmetric buckled equilibria.
- **Superconducting Qubits:** The nonlinear pendulum equation governs the phase difference across a Josephson junction.
- **Escape Velocity & Orbital Fall:** Variable-gravity free fall $$y'' = -\frac{GM}{(R+y)^2}$$ integrates directly via $$v\frac{dv}{dy}$$ (Trench, Sections 4.3–4.4).

## Practice Exercises (5 Tiers)

### Tier 1 (Recall)
Convert $$y'' + 4y^3 = 0$$ to a first-order phase-plane ODE and write its conserved energy $$E(y, v)$$.

<details markdown="1">
<summary>Show Solution</summary>

With $$v = y'$$, $$v\frac{dv}{dy} + 4y^3 = 0$$, which integrates to $$\frac{1}{2}v^2 + y^4 = E$$.

</details>

### Tier 2 (Comprehension)
Find and classify all equilibria of $$y'' + y(y - 2) = 0$$.

<details markdown="1">
<summary>Show Solution</summary>

$$p(y) = y^2 - 2y = 0 \implies y = 0, 2$$. Since $$p'(y) = 2y - 2$$, $$y = 0$$ has $$p'(0) = -2 < 0$$ (**saddle**) and $$y = 2$$ has $$p'(2) = 2 > 0$$ (**center**).

</details>

### Tier 3 (Application)
Solve the autonomous IVP $$y'' = 2yy'$$, $$y(0) = 1$$, $$y'(0) = 1$$.

<details markdown="1">
<summary>Show Solution</summary>

$$v\frac{dv}{dy} = 2yv \implies v = y^2 + C$$. Using $$y(0) = 1, v(0) = 1$$ gives $$C = 0$$, so $$y' = y^2 \implies y(t) = \frac{1}{1 - t}$$ for $$t < 1$$.

</details>

### Tier 4 (Analysis)
For $$y'' + y - y^2 = 0$$, find the separatrix through the saddle point $$(1, 0)$$ and determine the minimum position $$y_{\min}$$ reached along this homoclinic loop.

<details markdown="1">
<summary>Show Solution</summary>

Here $$P(y) = \frac{y^2}{2} - \frac{y^3}{3}$$ and $$P(1) = \frac{1}{6}$$. Setting $$E = \frac{1}{6}$$ gives

$$v^2 = \frac{1}{3}(2y^3 - 3y^2 + 1) = \frac{1}{3}(y - 1)^2(2y + 1).$$

Setting $$v = 0$$ yields the simple root $$y_{\min} = -\frac{1}{2}$$.

</details>

### Tier 5 (Open Challenge)
For the damped pendulum $$y'' + cy' + \sin y = 0$$ ($$c > 0$$), show that $$\frac{dE}{dt} = -c(y')^2 \le 0$$. Explain why an additional argument (LaSalle's invariance principle) is needed to guarantee that the pendulum cannot stall permanently at some $$y \notin \pi\mathbb{Z}$$ even though $$\frac{dE}{dt} = 0$$ whenever $$y' = 0$$.

## Key Takeaways

- **Reduction of order:** $$y'' = F(y, y') \xrightarrow{v = y'} v\frac{dv}{dy} = F(y, v)$$.
- **Conservative systems $$y'' + p(y) = 0$$:** Energy $$\frac{1}{2}v^2 + P(y) = E$$ is constant.
- **Stability from $$P(y)$$:** Local minima are centers; local maxima are saddles connected by separatrices.
- **Positive damping:** $$\frac{dE}{dt} = -q(y,v)v^2 \le 0$$ drives trajectories into potential wells.

## References

- Trench, W. F. (2013). *Elementary Differential Equations with Boundary Value Problems*, Section 4.4: Autonomous Second Order Equations, pp. 162–178. [Open PDF](https://facultyweb.kennesaw.edu/lritter/ElementaryDiffEq_Trench.pdf).
