---
layout: post
title: "02-15 Motion Under a Central Force and Kepler's Laws"
chapter: '02'
order: 15
owner: Course Team
lang: en
categories:
- chapter02
lesson_type: required
---

One of the crowning triumphs of second-order differential equations is deriving **all three of Kepler's laws of planetary motion** directly from Newton's inverse-square law of gravitation. In Cartesian coordinates, planar orbital motion looks like a coupled nonlinear system; yet in polar coordinates with Binet's substitution $$u = 1/r$$, the orbit equation collapses into the familiar constant-coefficient harmonic oscillator $$\frac{d^2 u}{d\theta^2} + u = \frac{k}{h^2}$$ (following Trench, Section 6.4).

## Learning Objectives

By the end of this lesson, you will be able to:

1. Express Newton's second law for a **central force** $$\mathbf{F} = f(r)\,\mathbf{e}_1$$ in the moving polar basis $$(\mathbf{e}_1, \mathbf{e}_2)$$.
2. Prove conservation of angular momentum $$r^2 \theta' = h$$ and deduce **Kepler's Second Law** (equal areas in equal times).
3. Derive **Binet's equation** $$\frac{d^2 u}{d\theta^2} + u = -\frac{1}{m h^2 u^2} f(1/u)$$ via $$u = 1/r$$.
4. Solve the inverse-square orbit equation $$f(r) = -\frac{mk}{r^2}$$ to obtain **Kepler's First Law** (conic-section orbits) and **Kepler's Third Law** ($$T^2 \propto a^3$$).

## Newton's Second Law in Polar Coordinates

Consider a particle of mass $$m$$ moving in the $$xy$$-plane under a **central force** directed radially along the line joining the origin and the particle, with magnitude depending only on $$r$$:

$$\mathbf{F}(r, \theta) = f(r)\,\mathbf{e}_1,$$

where the orthonormal polar unit vectors are

$$\mathbf{e}_1 = \cos\theta\,\mathbf{i} + \sin\theta\,\mathbf{j}, \qquad \mathbf{e}_2 = -\sin\theta\,\mathbf{i} + \cos\theta\,\mathbf{j}.$$

Differentiating with respect to time $$t$$ gives $$\mathbf{e}_1' = \theta'\mathbf{e}_2$$ and $$\mathbf{e}_2' = -\theta'\mathbf{e}_1$$. For $$\mathbf{r} = r\mathbf{e}_1$$, velocity and acceleration are:

$$\mathbf{r}' = r'\mathbf{e}_1 + r\theta'\mathbf{e}_2,$$

$$\mathbf{r}'' = \bigl(r'' - r(\theta')^2\bigr)\mathbf{e}_1 + \bigl(r\theta'' + 2 r'\theta'\bigr)\mathbf{e}_2.$$

Matching components in $$m\mathbf{r}'' = f(r)\mathbf{e}_1$$ yields (Trench, (6.4.6)–(6.4.7)):

$$m\bigl(r'' - r(\theta')^2\bigr) = f(r) \tag{1}$$

$$r\theta'' + 2 r'\theta' = 0. \tag{2}$$

## Angular Momentum Conservation and Kepler's Second Law

Multiplying (2) by $$r$$ reveals an exact time derivative:

$$r^2 \theta'' + 2 r r'\theta' = \frac{d}{dt}\bigl(r^2 \theta'\bigr) = 0 \implies r^2 \theta' = h \quad (\text{constant}). \tag{3}$$

Assuming initial position and velocity are non-parallel, $$h = r(0)^2\theta'(0) \ne 0$$, so $$\theta(t)$$ varies monotonically.

> **Theorem 6.4.1 (Kepler's Second Law — Equal Areas, Trench).**
> The position vector of an object moving under any central force sweeps out equal areas in equal times:
>
> $$A(t_1, t_2) = \frac{1}{2}\int_{\theta(t_1)}^{\theta(t_2)} r^2\,d\theta = \frac{1}{2}\int_{t_1}^{t_2} r^2 \theta'\,dt = \frac{h(t_2 - t_1)}{2}.$$

## Binet's Substitution and Kepler's First and Third Laws

Let $$u(\theta) = \frac{1}{r(\theta)}$$. From (3), $$\theta' = h u^2$$. Applying the chain rule:

$$r' = -\frac{u'}{u^2} = -h\frac{du}{d\theta}, \qquad r'' = -h\frac{d^2 u}{d\theta^2}\theta' = -h^2 u^2 \frac{d^2 u}{d\theta^2}.$$

Substituting into (1) and dividing by $$-m h^2 u^2$$ yields **Binet's equation**:

$$\frac{d^2 u}{d\theta^2} + u = -\frac{1}{m h^2 u^2} f\!\left(\frac{1}{u}\right). \tag{4}$$

### Inverse-Square Gravity $$f(r) = -\frac{mk}{r^2}$$ (with $$k = GM > 0$$)

Substituting $$f(1/u) = -mku^2$$ into (4) cancels $$u^2$$ completely, leaving a **linear constant-coefficient second-order ODE**:

$$\frac{d^2 u}{d\theta^2} + u = \frac{k}{h^2}. \tag{5}$$

Its general solution is $$u(\theta) = A\cos(\theta - \phi) + \frac{k}{h^2}$$ ($$A \ge 0$$). Setting $$\rho = \frac{h^2}{k}$$ (semi-latus rectum) and $$e = \frac{A h^2}{k} \ge 0$$ (eccentricity) gives the polar conic equation:

$$r(\theta) = \frac{\rho}{1 + e\cos(\theta - \phi)}. \tag{6}$$

| Eccentricity $$e$$ | Orbit Shape | Energy Regime |
|---|---|---|
| $$e = 0$$ | Circle of radius $$\rho$$ | Circular bound orbit |
| $$0 < e < 1$$ | **Ellipse** with focus at the origin (**Kepler's First Law**) | Bound ($$E < 0$$) |
| $$e = 1$$ | Parabola (critical escape trajectory) | Escape velocity ($$E = 0$$) |
| $$e > 1$$ | Hyperbola (flyby trajectory) | Unbound ($$E > 0$$) |

### Kepler's Third Law (Orbital Period)

For an ellipse ($$0 \le e < 1$$), the semi-major and semi-minor axes satisfy $$a = \frac{\rho}{1 - e^2}$$ and $$b = \sqrt{a\rho}$$. By Kepler's Second Law, one full period $$T$$ sweeps area $$\pi ab = \frac{\lvert h \rvert T}{2}$$. Squaring and substituting $$\rho = \frac{h^2}{k}$$ yields:

$$T^2 = \frac{4\pi^2 a^2 b^2}{h^2} = \frac{4\pi^2}{GM}\,a^3.$$

## Worked Examples

### Example 1: Classifying a Satellite Orbit from Perigee Launch Speed

A satellite is injected tangentially ($$r'(0) = 0$$) at distance $$r(0) = r_0$$ from Earth's center with speed $$v_0$$. Find $$r(\theta)$$ and classify the orbit in terms of $$v_0$$.

**Solution:** Choose $$\theta(0) = 0$$. Then $$h = r_0 v_0$$, $$u(0) = \frac{1}{r_0}$$, and $$u'(0) = 0$$. Solving (5) gives $$u(\theta) = \left(\frac{1}{r_0} - \frac{k}{r_0^2 v_0^2}\right)\cos\theta + \frac{k}{r_0^2 v_0^2}$$, so

$$r(\theta) = \frac{r_0^2 v_0^2 / k}{1 + \left(\frac{r_0 v_0^2}{k} - 1\right)\cos\theta}.$$

With circular speed $$v_c = \sqrt{k/r_0}$$:
- $$v_0 = v_c$$: $$e = 0$$ (circle).
- $$v_c < v_0 < \sqrt{2}\,v_c$$: $$0 < e < 1$$ (ellipse with perigee $$r_0$$).
- $$v_0 = \sqrt{2}\,v_c$$: $$e = 1$$ (parabolic escape).
- $$v_0 > \sqrt{2}\,v_c$$: $$e > 1$$ (hyperbolic escape).

### Example 2: Inverse Problem — Force Law for a Reciprocal Spiral

A particle of mass $$m$$ follows the spiral $$r(\theta) = \frac{1}{a\theta}$$ ($$a > 0$$) under a central force. Find $$f(r)$$.

**Solution:** Here $$u(\theta) = a\theta$$, so $$u'' = 0$$. Binet's equation (4) gives

$$u = -\frac{1}{m h^2 u^2} f(1/u) \implies f(r) = -\frac{m h^2}{r^3},$$

an **inverse-cube attractive force**.

## Real-World Applications

- **Astrodynamics:** Hohmann transfer orbits use a half-ellipse tangent to two coplanar circular orbits to move satellites with minimal fuel.
- **Rutherford Scattering:** Repulsive inverse-square Coulomb force $$f(r) = +\frac{mk}{r^2}$$ produces hyperbolic alpha-particle deflection trajectories, revealing the atomic nucleus.

## Practice Exercises (5 Tiers)

### Tier 1 (Recall)
Why does Kepler's Second Law hold for *every* central force $$f(r)$$, whereas Kepler's First Law (closed ellipses with focus at the center) requires an inverse-square force?

<details markdown="1">
<summary>Show Solution</summary>

Kepler's Second Law follows solely from the vanishing tangential force component ($$r^2\theta' = h$$), independent of $$f(r)$$. By contrast, Binet's equation reduces to $$u'' + u = \text{const}$$ only when $$f(1/u) \propto u^2$$, i.e., $$f(r) \propto 1/r^2$$.

</details>

### Tier 2 (Comprehension)
A planet orbits the Sun with perihelion $$r_{\min} = 0.8\text{ AU}$$ and aphelion $$r_{\max} = 1.2\text{ AU}$$. Find its semi-major axis $$a$$, eccentricity $$e$$, and orbital period $$T$$ in Earth years.

<details markdown="1">
<summary>Show Solution</summary>

$$a = \frac{0.8 + 1.2}{2} = 1.0\text{ AU}$$, $$e = \frac{1.2 - 0.8}{2.0} = 0.2$$, and by Kepler's Third Law $$T = a^{3/2} = 1.0\text{ year}$$.

</details>

### Tier 3 (Application)
Use Binet's equation to find the central force $$f(r)$$ that sustains the circular orbit passing through the origin $$r(\theta) = 2R\cos\theta$$ ($$-\frac{\pi}{2} < \theta < \frac{\pi}{2}$$).

<details markdown="1">
<summary>Show Solution</summary>

With $$u = \frac{1}{2R}\sec\theta$$, we find $$u'' + u = \frac{1}{R}\sec^3\theta = 8 R^2 u^3$$. Substituting into Binet's equation gives $$f(r) = -\frac{8 m h^2 R^2}{r^5}$$.

</details>

### Tier 4 (Analysis)
Suppose a small inverse-cube perturbation is added to gravity: $$f(r) = -\frac{mk}{r^2} - \frac{m\epsilon}{r^3}$$ ($$0 < \epsilon < h^2$$). Solve Binet's equation and explain why the perihelion of the ellipse **precesses**.

<details markdown="1">
<summary>Show Solution</summary>

Binet's equation becomes $$u'' + \omega^2 u = \frac{k}{h^2}$$ with $$\omega = \sqrt{1 - \epsilon/h^2} < 1$$. Its solution $$u(\theta) = A\cos(\omega\theta - \phi) + \frac{k}{h^2\omega^2}$$ repeats its minimum radius every $$\Delta\theta = \frac{2\pi}{\omega} > 2\pi$$, causing the major axis to advance each revolution.

</details>

### Tier 5 (Open Challenge)
For a Hohmann transfer from a circular orbit of radius $$r_1$$ to a coplanar circular orbit of radius $$r_2 > r_1$$, derive the total velocity impulse $$\Delta v_1 + \Delta v_2$$ in terms of $$GM, r_1, r_2$$ and the transfer time along the connecting half-ellipse.

## Key Takeaways

- **Polar equations:** $$m(r'' - r(\theta')^2) = f(r)$$ and $$r^2\theta' = h$$ (**Kepler's Second Law**).
- **Binet's equation ($$u = 1/r$$):** $$\frac{d^2 u}{d\theta^2} + u = -\frac{1}{m h^2 u^2} f(1/u)$$.
- **Inverse-square gravity:** $$u'' + u = \frac{k}{h^2} \implies r = \frac{\rho}{1 + e\cos(\theta - \phi)}$$ (**Kepler's First Law**) and $$T^2 = \frac{4\pi^2}{GM}a^3$$ (**Kepler's Third Law**).

## References

- Trench, W. F. (2013). *Elementary Differential Equations with Boundary Value Problems*, Section 6.4: Motion Under a Central Force, pp. 296–304. [Open PDF](https://facultyweb.kennesaw.edu/lritter/ElementaryDiffEq_Trench.pdf).
