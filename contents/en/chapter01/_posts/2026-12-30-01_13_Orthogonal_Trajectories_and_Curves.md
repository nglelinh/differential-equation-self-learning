---
layout: post
title: "01-13 Orthogonal Trajectories and Geometric Applications to Curves"
chapter: '01'
order: 13
owner: Course Team
lang: en
categories:
- chapter01
lesson_type: required
---

On a topographic map, contour lines trace paths of constant elevation, while rainwater running downhill always crosses every contour line at a right angle. In electrostatics, electric field lines intersect equipotential curves orthogonally. **First-order differential equations** allow us to reverse-engineer the defining ODE of a geometric family of curves and then construct its **orthogonal trajectories**—the dual family intersecting every member at $$90^\circ$$ (following Trench, Section 4.5).

## Learning Objectives

By the end of this lesson, you will be able to:

1. Derive a first-order differential equation characterizing a one-parameter family of curves $$H(x, y, c) = 0$$ via implicit differentiation and parameter elimination.
2. Formulate and solve the differential equation for **orthogonal trajectories** using the slope replacement $$y' \mapsto -\frac{1}{y'}$$.
3. Model and solve classical geometric problems involving tangent intercepts, parabolic reflectors, and isogonal trajectories.
4. Recognize degenerate curves and envelopes (singular solutions) that arise when tangent lines join smoothly.

## From Curve Families to Differential Equations

Earlier lessons started from a differential equation $$F(x, y, y') = 0$$ and produced a **one-parameter family of integral curves** $$H(x, y, c) = 0$$. The converse question is equally fundamental in differential geometry and physics:

> **Definition (One-Parameter Family and Its Differential Equation).**
> An equation $$H(x, y, c) = 0$$ defines a *one-parameter family of curves* if, for each value of $$c$$ in some nonempty set of real numbers, the solution set $$(x, y)$$ forms a curve in the $$xy$$-plane. A first-order ODE $$F(x, y, y') = 0$$ is a *differential equation for the family* if every member of the family is an integral curve of the ODE.

**Two-Step Procedure for $$H(x, y, c) = 0$$:**

1. Differentiate implicitly with respect to $$x$$:
   $$H_x(x, y, c) + H_y(x, y, c)\,y' = 0.$$
2. Eliminate the parameter $$c$$ between $$H(x, y, c) = 0$$ and $$H_x + H_y y' = 0$$ to obtain $$F(x, y, y') = 0$$.

## Orthogonal and Isogonal Trajectories

Two curves intersecting at $$(x_0, y_0)$$ are **orthogonal** if their tangent lines at $$(x_0, y_0)$$ are perpendicular—meaning the product of their slopes is $$-1$$ (or one tangent is horizontal while the other is vertical).

> **Theorem (Orthogonal Trajectory Rule).**
> If a one-parameter family $$\mathcal{F}$$ satisfies the first-order ODE
>
> $$y' = f(x, y),$$
>
> then its **orthogonal trajectories** $$\mathcal{F}^\perp$$ satisfy
>
> $$y' = -\frac{1}{f(x, y)}.$$
>
> More generally, curves intersecting $$\mathcal{F}$$ at a constant angle $$\alpha$$ (with $$k = \tan\alpha$$) are called **isogonal trajectories** and satisfy
>
> $$y' = \frac{f(x, y) + k}{1 - k\,f(x, y)}.$$

### Geometric Intuition

At every point $$(x, y)$$, the ODE $$y' = f(x, y)$$ assigns a tangent direction vector $$(1, f(x, y))$$. Rotating that vector by $$90^\circ$$ produces $$(-f(x, y), 1)$$, whose slope is $$\frac{1}{-f(x, y)} = -\frac{1}{f(x, y)}$$. The direction field of the orthogonal family is simply the original direction field rotated by a quarter turn everywhere.

## Common Misconceptions

- **Forgetting to eliminate $$c$$ before replacing $$y' \mapsto -1/y'$$:** Leaving $$c$$ in the slope expression computes normals to a single fixed curve rather than the entire family. Always eliminate $$c$$ first.
- **Dropping vertical or degenerate curves:** When dividing by $$f(x, y)$$ or separating variables, check whether $$f(x, y) = 0$$ (horizontal tangents orthogonal to vertical lines $$x = \text{const}$$) or zero-denominator solutions were lost.

## Worked Examples

### Example 1: Orthogonal Trajectories of the Parabolas $$y = c x^2$$ (Trench, Example 4.5.5)

Find the differential equation of the family $$y = c x^2$$ and determine its orthogonal trajectories.

**Step 1 — Find the family's ODE:**
Differentiating with respect to $$x$$ gives

$$y' = 2 c x \implies c = \frac{y'}{2x} \quad (x \ne 0).$$

Substituting back into $$y = c x^2$$ eliminates $$c$$:

$$y = \frac{y'}{2x} \cdot x^2 = \frac{x y'}{2} \implies y' = \frac{2y}{x}.$$

**Step 2 — Write the orthogonal ODE:**
Replace $$y'$$ with $$-\frac{1}{y'}$$:

$$-\frac{1}{y'} = \frac{2y}{x} \implies y' = -\frac{x}{2y}.$$

**Step 3 — Separate variables and integrate:**

$$2y\,dy = -x\,dx \implies y^2 = -\frac{x^2}{2} + K \implies \frac{x^2}{2} + y^2 = K \quad (K > 0).$$

**Conclusion:** The orthogonal trajectories of $$y = c x^2$$ form a **family of concentric ellipses** centered at the origin with semi-axis ratio $$\sqrt{2} : 1$$.

### Example 2: Midpoint of the Tangent Segment (Trench, Example 4.5.7)

Find all curves $$y = y(x)$$ in the first quadrant such that every point $$P(x_0, y(x_0))$$ on the curve is the midpoint of the tangent segment cut off by the coordinate axes.

**Step 1 — Find the axis intercepts of the tangent line:**
The tangent line at $$P(x_0, y_0)$$ is $$y = y_0 + y'(x_0)(x - x_0)$$.
- $$x$$-intercept ($$y = 0$$): $$x_I = x_0 - \frac{y_0}{y'(x_0)}$$.
- $$y$$-intercept ($$x = 0$$): $$y_I = y_0 - x_0 y'(x_0)$$.

**Step 2 — Impose the midpoint condition:**
Requiring $$(x_0, y_0)$$ to be the midpoint of $$(x_I, 0)$$ and $$(0, y_I)$$ gives $$x_I = 2x_0$$ and $$y_I = 2y_0$$. Both equations yield the same ODE:

$$y_0 - x_0 y'(x_0) = 2 y_0 \implies x y' + y = 0.$$

**Step 3 — Solve:**
Notice $$x y' + y = (xy)' = 0$$, hence

$$xy = c \quad (c > 0).$$

**Conclusion:** The curves are the **rectangular hyperbolas** $$y = \frac{c}{x}$$.

### Example 3: The Parabolic Reflector

Find the curve in the first quadrant such that every light ray emitted from the origin $$O(0,0)$$ and striking the curve at $$P(x, y)$$ reflects parallel to the positive $$x$$-axis.

**Setup:** Let $$\theta$$ be the inclination angle of the tangent line at $$P$$ (so $$\tan\theta = y'$$). By the law of reflection, the radial ray $$OP$$ makes angle $$2\theta$$ with the positive $$x$$-axis:

$$\frac{y}{x} = \tan(2\theta) = \frac{2\tan\theta}{1 - \tan^2\theta} = \frac{2y'}{1 - (y')^2}.$$

Solving the quadratic for $$y' > 0$$ in the first quadrant gives

$$y(y')^2 + 2xy' - y = 0 \implies y' = \frac{-x + \sqrt{x^2 + y^2}}{y}.$$

Let $$u = \sqrt{x^2 + y^2}$$. Then $$u u' = x + y y' = \sqrt{x^2 + y^2} = u$$, so $$u' = 1$$ and $$u = x + c$$ ($$c > 0$$). Squaring both sides yields

$$x^2 + y^2 = (x + c)^2 \implies y^2 = 2cx + c^2.$$

These are **confocal parabolas** with focus at the origin—the geometric principle behind satellite dishes, headlights, and reflecting telescopes.

## Real-World Applications

- **Electrostatics:** Equipotential curves $$V(x, y) = c$$ and electric field lines $$\mathbf{E} = -\nabla V$$ form orthogonal families.
- **2D Potential Fluid Flow:** Velocity potential lines $$\phi(x, y) = c$$ and streamlines $$\psi(x, y) = k$$ intersect orthogonally to build engineering flow nets.
- **Heat Conduction:** Isotherms are everywhere orthogonal to heat-flux trajectories under Fourier's law.

## Practice Exercises (5 Tiers)

### Tier 1 (Recall)
Find a first-order differential equation for the one-parameter family $$y = c e^{3x}$$.

<details markdown="1">
<summary>Show Solution</summary>

Differentiating gives $$y' = 3 c e^{3x}$$. Since $$c e^{3x} = y$$, eliminating $$c$$ yields

$$y' = 3y.$$

</details>

### Tier 2 (Comprehension)
Find the orthogonal trajectories of the family of lines through the origin $$y = cx$$.

<details markdown="1">
<summary>Show Solution</summary>

1. From $$y = cx$$, we get $$y' = c = \frac{y}{x}$$.
2. The orthogonal family satisfies $$y' = -\frac{x}{y}$$.
3. Separating variables gives $$y\,dy = -x\,dx \implies x^2 + y^2 = R^2$$ ($$R > 0$$), the family of **concentric circles** centered at the origin.

</details>

### Tier 3 (Application)
Find the orthogonal trajectories of the family of hyperbolas $$xy = c$$.

<details markdown="1">
<summary>Show Solution</summary>

1. Differentiating implicitly gives $$y + xy' = 0 \implies y' = -\frac{y}{x}$$.
2. Orthogonal trajectories satisfy $$y' = \frac{x}{y}$$.
3. Integrating $$y\,dy = x\,dx$$ gives $$y^2 - x^2 = K$$, rectangular hyperbolas rotated by $$45^\circ$$.

</details>

### Tier 4 (Analysis)
Find the orthogonal trajectories of the family of circles tangent to the $$y$$-axis at the origin: $$x^2 + y^2 = 2cx$$.

<details markdown="1">
<summary>Show Solution</summary>

1. Rewrite as $$\frac{x^2 + y^2}{x} = 2c$$ and differentiate with respect to $$x$$:
   $$y' = \frac{y^2 - x^2}{2xy}.$$
2. Replacing $$y' \mapsto -\frac{1}{y'}$$ yields
   $$y' = \frac{2xy}{x^2 - y^2}.$$
3. By symmetry with Step 1 under $$x \leftrightarrow y$$, the solution is
   $$x^2 + y^2 = 2ky,$$
   the family of **circles tangent to the $$x$$-axis at the origin** (the 2D electric dipole field pattern).

</details>

### Tier 5 (Open Challenge)
Consider the polar family of cardioids $$r = c(1 + \cos\theta)$$. Show that in polar coordinates the orthogonal trajectory replacement is $$\frac{dr}{d\theta} \mapsto -\frac{r^2}{dr/d\theta}$$, and prove that this family of cardioids is **self-orthogonal** (its orthogonal trajectories are the same family reflected across the $$y$$-axis).

## Key Takeaways

- **Eliminate $$c$$ first:** Differentiate $$H(x, y, c) = 0$$ implicitly and eliminate $$c$$ to get $$y' = f(x, y)$$.
- **Orthogonal trajectories:** Replace $$y' = f(x, y)$$ with $$y' = -\frac{1}{f(x, y)}$$ and solve the resulting first-order ODE.
- **Isogonal trajectories (angle $$\alpha$$):** Replace $$y' = f(x, y)$$ with $$y' = \frac{f(x,y) + \tan\alpha}{1 - f(x,y)\tan\alpha}$$.

## References

- Trench, W. F. (2013). *Elementary Differential Equations with Boundary Value Problems*, Section 4.5: Applications to Curves, pp. 179–192. [Open PDF](https://facultyweb.kennesaw.edu/lritter/ElementaryDiffEq_Trench.pdf).
