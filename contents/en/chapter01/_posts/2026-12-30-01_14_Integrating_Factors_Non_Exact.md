---
layout: post
title: "01-14 Integrating Factors for Non-Exact Equations"
chapter: '01'
order: 14
owner: Course Team
lang: en
categories:
- chapter01
lesson_type: required
---

In Lesson 01-04, we saw that $$M(x,y)\,dx + N(x,y)\,dy = 0$$ can be solved directly whenever the exactness test $$M_y = N_x$$ holds. Most differential equations encountered in practice, however, fail this test as written. Fortunately, multiplying through by a suitable scaling function $$\mu(x,y)$$—called an **integrating factor**—can restore exactness and unlock an explicit potential function (following Trench, Section 2.6).

## Learning Objectives

By the end of this lesson, you will be able to:

1. Define an integrating factor $$\mu(x,y)$$ and derive its governing partial differential equation $$\mu(M_y - N_x) = \mu_x N - \mu_y M$$.
2. Apply Trench's Theorem 2.6.1 to detect and compute single-variable integrating factors $$\mu(x)$$ and $$\mu(y)$$.
3. Construct separable product integrating factors $$\mu(x,y) = P(x)Q(y)$$ and power-law factors $$\mu(x,y) = x^a y^b$$.
4. Check for extraneous or lost solutions introduced where $$\mu(x,y) = 0$$ or is undefined.

## Core Idea: Restoring Exactness by Rescaling

Consider the first-order differential equation

$$M(x, y)\,dx + N(x, y)\,dy = 0 \tag{1}$$

where $$M, N, M_y, N_x$$ are continuous on an open rectangle $$R$$, but $$M_y \ne N_x$$.

> **Definition (Integrating Factor).**
> A function $$\mu(x,y)$$ not identically zero on $$R$$ is an *integrating factor* for (1) if
>
> $$\mu(x, y) M(x, y)\,dx + \mu(x, y) N(x, y)\,dy = 0 \tag{2}$$
>
> is exact on $$R$$, i.e., $$\frac{\partial}{\partial y}(\mu M) = \frac{\partial}{\partial x}(\mu N)$$.

Expanding the product rule yields the **fundamental integrating-factor PDE**:

$$\mu (M_y - N_x) = \mu_x N - \mu_y M. \tag{3}$$

**Equivalence Caution:** Equations (1) and (2) are guaranteed to have the same solutions on any region where $$\mu(x,y)$$ is defined and nonzero. Curves along which $$\mu(x,y) = 0$$ may introduce extraneous solutions, while solutions where $$\mu$$ is undefined can be lost—always verify boundary cases in (1).

## Systematic Methods for Finding Integrating Factors (Trench, Section 2.6)

### 1. Product Integrating Factors $$\mu(x,y) = P(x)Q(y)$$

Substituting $$\mu(x,y) = P(x)Q(y)$$ into (3), dividing by $$P(x)Q(y)$$, and letting $$p(x) = \frac{P'(x)}{P(x)}$$ and $$q(y) = \frac{Q'(y)}{Q(y)}$$ gives:

$$M_y - N_x = p(x) N - q(y) M. \tag{4}$$

Whenever single-variable functions $$p(x)$$ and $$q(y)$$ satisfy (4), an integrating factor is

$$\mu(x, y) = \exp\!\left(\int p(x)\,dx\right)\exp\!\left(\int q(y)\,dy\right).$$

### 2. Single-Variable Criteria (Trench, Theorem 2.6.1)

| Test Expression | Resulting Integrating Factor |
|---|---|
| $$\dfrac{M_y - N_x}{N} = p(x)$$ depends only on $$x$$ | $$\mu(x) = \exp\!\left(\displaystyle\int p(x)\,dx\right)$$ |
| $$\dfrac{N_x - M_y}{M} = q(y)$$ depends only on $$y$$ | $$\mu(y) = \exp\!\left(\displaystyle\int q(y)\,dy\right)$$ |

### 3. Power-Law Integrating Factors $$\mu(x, y) = x^a y^b$$

When $$M$$ and $$N$$ are polynomials in $$x$$ and $$y$$, setting $$p(x) = \frac{a}{x}$$ and $$q(y) = \frac{b}{y}$$ turns (4) into the algebraic identity

$$M_y - N_x = \frac{a}{x} N - \frac{b}{y} M.$$

Matching like monomials yields a linear system for the exponents $$a$$ and $$b$$.

## Common Misconceptions

- **Sign reversal in the $$\mu(y)$$ formula:** For $$\mu(x)$$, the numerator is $$M_y - N_x$$ divided by $$N$$; for $$\mu(y)$$, the numerator reverses to $$N_x - M_y$$ divided by $$M$$. Forgetting this sign flip yields the reciprocal of the true factor.
- **Skipping the exactness check after multiplying:** Always verify $$(\mu M)_y = (\mu N)_x$$ before integrating to catch sign or algebra slips early.

## Worked Examples

### Example 1: An Exponential $$\mu(x)$$ Factor (Trench, Example 2.6.1)

Solve the differential equation

$$(2xy^3 - 2x^3y^3 - 4xy^2 + 2x)\,dx + (3x^2y^2 + 4y)\,dy = 0.$$

**Step 1 — Test exactness:**
Here $$M = 2xy^3 - 2x^3y^3 - 4xy^2 + 2x$$ and $$N = 3x^2y^2 + 4y$$:

$$M_y = 6xy^2 - 6x^3y^2 - 8xy, \qquad N_x = 6xy^2.$$

Since $$M_y - N_x = -6x^3y^2 - 8xy \ne 0$$, the equation is not exact.

**Step 2 — Apply Theorem 2.6.1(a):**

$$\frac{M_y - N_x}{N} = \frac{-2x(3x^2y^2 + 4y)}{3x^2y^2 + 4y} = -2x = p(x).$$

Since this depends only on $$x$$, an integrating factor is

$$\mu(x) = e^{\int (-2x)\,dx} = e^{-x^2}.$$

Because $$e^{-x^2} > 0$$ everywhere, multiplication preserves the exact solution set.

**Step 3 — Solve the exact equation:**
Multiplying by $$e^{-x^2}$$ gives

$$e^{-x^2}(2xy^3 - 2x^3y^3 - 4xy^2 + 2x)\,dx + e^{-x^2}(3x^2y^2 + 4y)\,dy = 0.$$

Integrating $$F_y = e^{-x^2}(3x^2y^2 + 4y)$$ with respect to $$y$$ yields

$$F(x, y) = e^{-x^2}(x^2y^3 + 2y^2) + \psi(x).$$

Differentiating with respect to $$x$$ and matching $$\mu M$$ gives $$\psi'(x) = 2x e^{-x^2}$$, so $$\psi(x) = -e^{-x^2}$$. The implicit general solution is

$$e^{-x^2}\bigl(y^2(x^2y + 2) - 1\bigr) = c.$$

### Example 2: A $$\mu(y)$$ Factor (Trench, Example 2.6.2)

Solve

$$2xy^3\,dx + (3x^2y^2 + x^2y^3 + 1)\,dy = 0.$$

**Step 1 — Check exactness:**
$$M = 2xy^3$$, $$N = 3x^2y^2 + x^2y^3 + 1$$, so $$M_y = 6xy^2$$ and $$N_x = 6xy^2 + 2xy^3$$.

**Step 2 — Apply Theorem 2.6.1(b):**

$$\frac{N_x - M_y}{M} = \frac{2xy^3}{2xy^3} = 1 = q(y) \implies \mu(y) = e^y.$$

**Step 3 — Reconstruct the potential:**
Multiplying by $$e^y$$ gives $$2xy^3 e^y\,dx + (3x^2y^2 + x^2y^3 + 1)e^y\,dy = 0$$. Integrating $$F_x = 2xy^3 e^y$$ in $$x$$ gives $$F(x,y) = x^2 y^3 e^y + \phi(y)$$, and matching $$F_y = \mu N$$ yields $$\phi'(y) = e^y \implies \phi(y) = e^y$$.

**Conclusion:** The general solution is

$$(x^2 y^3 + 1)e^y = c.$$

### Example 3: Power-Law Factor $$\mu(x,y) = x^a y^b$$

Find an integrating factor $$\mu = x^a y^b$$ and solve

$$(3y^2 + 10xy)\,dx + (5xy + 12x^2)\,dy = 0.$$

**Solution:** We have $$M_y - N_x = (6y + 10x) - (5y + 24x) = y - 14x$$. Substituting $$p(x) = \frac{a}{x}$$ and $$q(y) = \frac{b}{y}$$ into (4):

$$y - 14x = \frac{a}{x}(5xy + 12x^2) - \frac{b}{y}(3y^2 + 10xy) = (5a - 3b)y + (12a - 10b)x.$$

Equating coefficients of $$y$$ and $$x$$ gives $$5a - 3b = 1$$ and $$12a - 10b = -14$$, whose solution is $$a = 2, b = 3$$. Multiplying by $$\mu(x,y) = x^2 y^3$$ produces

$$(3x^2 y^5 + 10x^3 y^4)\,dx + (5x^3 y^4 + 12x^4 y^3)\,dy = 0,$$

which is $$d(x^3 y^5 + 3x^4 y^4) = 0$$. Hence the general solution is

$$x^3 y^5 + 3 x^4 y^4 = c.$$

## Real-World Applications

- **Thermodynamics (Entropy):** Infinitesimal heat transfer $$\delta Q = dU + P\,dV$$ is path-dependent (an *inexact* differential). Dividing by absolute temperature $$T$$—multiplying by the **integrating factor** $$\mu = \frac{1}{T}$$—turns $$\delta Q$$ into the exact differential $$dS = \frac{\delta Q}{T}$$, defining the state function **entropy** $$S$$.
- **First-Order Linear ODEs:** Writing $$y' + p(x)y = f(x)$$ as $$(p(x)y - f(x))\,dx + dy = 0$$ shows that the standard linear integrating factor $$\mu(x) = e^{\int p(x)\,dx}$$ is a direct corollary of Theorem 2.6.1(a).

## Practice Exercises (5 Tiers)

### Tier 1 (Recall)
Verify that $$\mu(x) = x$$ is an integrating factor for $$(3x + 2y^2)\,dx + 2xy\,dy = 0$$ and solve the equation (Trench, opening of Section 2.6).

<details markdown="1">
<summary>Show Solution</summary>

Multiplying by $$\mu(x) = x$$ gives $$(3x^2 + 2xy^2)\,dx + 2x^2y\,dy = 0$$. Since $$(\mu M)_y = 4xy = (\mu N)_x$$, the equation is exact and integrates to

$$x^3 + x^2 y^2 = c.$$

</details>

### Tier 2 (Comprehension)
Find a single-variable integrating factor and solve $$(2x^2 + y)\,dx + (x^2 y - x)\,dy = 0$$.

<details markdown="1">
<summary>Show Solution</summary>

$$M_y - N_x = 1 - (2xy - 1) = -2(xy - 1)$$, so $$\frac{M_y - N_x}{N} = -\frac{2}{x}$$, giving $$\mu(x) = x^{-2}$$ ($$x \ne 0$$). Multiplying gives $$(2 + y x^{-2})\,dx + (y - x^{-1})\,dy = 0$$, with general solution

$$2x - \frac{y}{x} + \frac{y^2}{2} = c$$

(plus the vertical line $$x = 0$$, which directly satisfies the original ODE).

</details>

### Tier 3 (Application)
Solve $$y\,dx + (2x - y e^y)\,dy = 0$$ using an integrating factor $$\mu(y)$$.

<details markdown="1">
<summary>Show Solution</summary>

$$\frac{N_x - M_y}{M} = \frac{2 - 1}{y} = \frac{1}{y} \implies \mu(y) = y$$. Multiplying by $$y$$ yields $$y^2\,dx + (2xy - y^2 e^y)\,dy = 0$$, which integrates to

$$x y^2 - (y^2 - 2y + 2)e^y = c.$$

</details>

### Tier 4 (Analysis)
Find a power-law integrating factor $$\mu(x,y) = x^a y^b$$ for $$(2y^2 + 3x)\,dx + 2xy\,dy = 0$$ and solve it.

<details markdown="1">
<summary>Show Solution</summary>

$$M_y - N_x = 2y = (2a - 2b)y - \frac{3bx}{y}$$ forces $$b = 0$$ and $$a = 1$$, so $$\mu(x) = x$$. Multiplying gives $$(2xy^2 + 3x^2)\,dx + 2x^2y\,dy = 0$$, whose general solution is $$x^2 y^2 + x^3 = c$$.

</details>

### Tier 5 (Open Challenge)
Prove that if $$M(x,y)\,dx + N(x,y)\,dy = 0$$ has the form $$y\,f(xy)\,dx + x\,g(xy)\,dy = 0$$ with $$f(u) \ne g(u)$$, then

$$\mu(x, y) = \frac{1}{x M - y N} = \frac{1}{xy\bigl(f(xy) - g(xy)\bigr)}$$

is always an integrating factor where the denominator is nonzero. Apply this to solve $$(y + xy^2)\,dx + (x - x^2 y)\,dy = 0$$.

## Key Takeaways

- **Fundamental PDE:** $$\mu(M_y - N_x) = \mu_x N - \mu_y M$$.
- **Function of $$x$$ alone:** If $$\frac{M_y - N_x}{N} = p(x)$$, use $$\mu(x) = e^{\int p(x)\,dx}$$.
- **Function of $$y$$ alone:** If $$\frac{N_x - M_y}{M} = q(y)$$, use $$\mu(y) = e^{\int q(y)\,dy}$$.
- **Product form:** Solve $$M_y - N_x = p(x)N - q(y)M$$ (especially $$p(x) = a/x, q(y) = b/y$$ for $$\mu = x^a y^b$$).

## References

- Trench, W. F. (2013). *Elementary Differential Equations with Boundary Value Problems*, Section 2.6: Integrating Factors, pp. 83–94. [Open PDF](https://facultyweb.kennesaw.edu/lritter/ElementaryDiffEq_Trench.pdf).
