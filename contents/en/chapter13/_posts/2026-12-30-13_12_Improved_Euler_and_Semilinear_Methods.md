---
layout: post
title: "13-12 The Improved Euler (Heun), Midpoint, and Semilinear Methods"
chapter: '13'
order: 12
owner: Course Team
lang: en
categories:
- chapter13
lesson_type: required
---

Basic Euler's method has first-order global truncation error $$O(h)$$: gaining two extra digits of accuracy requires shrinking the step size by a factor of $$100$$, increasing both function evaluations and roundoff error. By averaging endpoint slopes (**Improved Euler / Heun's method**) or sampling the slope at the **midpoint**, we jump to second-order accuracy $$O(h^2)$$ using only two evaluations of $$f$$ per step. Moreover, William F. Trench (Section 3.2) introduces the **semilinear method**, which integrates the linear part analytically to cut numerical errors dramatically on rapidly decaying problems.

## Learning Objectives

By the end of this lesson, you will be able to:

1. Formulate and apply the **Improved Euler (Heun)** and **Midpoint** methods for $$y' = f(x, y), y(x_0) = y_0$$.
2. Compare computational efficiency between Euler ($$O(h)$$) and second-order methods ($$O(h^2)$$) at equal total function-evaluation counts.
3. Derive and execute Trench's **semilinear method** for $$y' + p(x)y = g(x, y)$$ via variation of parameters $$y = u\,y_1$$.
4. Implement and verify all three methods numerically.

## 1. Improved Euler (Heun) and Midpoint Methods

Consider the initial value problem on $$[x_0, b]$$ with step size $$h = (b - x_0)/n$$ and grid $$x_i = x_0 + ih$$:

$$y' = f(x, y), \qquad y(x_0) = y_0. \tag{1}$$

### Improved Euler (Heun) Predictor–Corrector

Instead of relying solely on the left-endpoint slope $$k_{1i} = f(x_i, y_i)$$, we **predict** the next value with Euler's method ($$\tilde{y}_{i+1} = y_i + h k_{1i}$$), evaluate the slope there, and average both slopes:

$$k_{1i} = f(x_i, y_i), \qquad k_{2i} = f(x_i + h,\, y_i + h k_{1i}),$$

$$y_{i+1} = y_i + \frac{h}{2}(k_{1i} + k_{2i}). \tag{2}$$

When $$f(x, y) = f(x)$$ is independent of $$y$$, (2) reduces identically to the **trapezoidal rule** of numerical integration.

### Midpoint Method

Another two-evaluation second-order scheme advances half a step to estimate the midpoint and uses the midpoint slope across the entire step $$h$$:

$$k_{1i} = f(x_i, y_i), \qquad k_{2i} = f\!\left(x_i + \frac{h}{2},\, y_i + \frac{h}{2}k_{1i}\right),$$

$$y_{i+1} = y_i + h\,k_{2i}. \tag{3}$$

Both (2) and (3) are **second-order Runge–Kutta (RK2)** methods with:
- **Local truncation error (LTE):** $$O(h^3)$$ (governed by $$\lvert y''' \rvert$$).
- **Global truncation error (GTE):** $$O(h^2)$$ — halving $$h$$ quarters the global error!

### Accuracy per Function Evaluation (Trench, Table 3.2.1)

Applying both schemes to $$y' = y, y(0) = 1$$ on $$[0, 1]$$ to approximate $$e \approx 2.718281828$$:

| Evaluations of $$f$$ | Euler ($$O(h)$$) | Improved Euler / Midpoint ($$O(h^2)$$) | Euler Error | Improved Euler Error |
|---:|---:|---:|---:|---:|
| 12 | 2.613035 | 2.707189 | 0.105247 | 0.011093 |
| 24 | 2.663731 | 2.715327 | 0.054551 | 0.002954 |
| 48 | 2.690497 | 2.717520 | 0.027785 | 0.000762 |

With only **12 evaluations of $$f$$**, Improved Euler already beats basic Euler using **48 evaluations**!

## 2. Trench's Semilinear Method

Many differential equations combine a strong linear term with a forcing or nonlinear term:

$$y' + p(x)y = g(x, y), \qquad y(x_0) = y_0. \tag{4}$$

When $$\lvert p(x) \rvert$$ is large, $$\lvert y''' \rvert$$ is large and standard explicit methods incur significant truncation error.

> **Semilinear Method (Trench, Section 3.2).**
> Let $$y_1(x) = \exp\!\left(-\int_{x_0}^x p(t)\,dt\right)$$ solve the homogeneous part $$y_1' + p(x)y_1 = 0$$ with $$y_1(x_0) = 1$$. Substitute
>
> $$y(x) = u(x)\,y_1(x)$$
>
> into (4). The linear term cancels identically, leaving a smoother IVP for $$u(x)$$:
>
> $$u' = \frac{g\bigl(x,\, u\,y_1(x)\bigr)}{y_1(x)}, \qquad u(x_0) = y_0. \tag{5}$$
>
> Apply Improved Euler (or RK4) to (5) to compute $$u_i$$, then recover $$y_i = u_i\,y_1(x_i)$$.

If $$g(x, y) \equiv 0$$, the semilinear method produces the **exact analytical solution** for any step size $$h$$!

## Worked Examples

### Example 1: One Hand Step of Improved Euler (Trench, Example 3.2.1)

Use Improved Euler with $$h = 0.1$$ to approximate $$y(0.1)$$ for

$$y' + 2y = x^3 e^{-2x}, \qquad y(0) = 1.$$

**Solution:** Rewrite as $$f(x, y) = -2y + x^3 e^{-2x}$$ with $$x_0 = 0, y_0 = 1$$:
1. $$k_{10} = f(0, 1) = -2$$.
2. Predictor: $$x_1 = 0.1$$, $$\tilde{y}_1 = 1 + 0.1(-2) = 0.8$$.
3. $$k_{20} = f(0.1, 0.8) = -2(0.8) + (0.1)^3 e^{-0.2} \approx -1.5991813$$.
4. Corrector: $$y_1 = 1 + 0.05(-2 - 1.5991813) \approx 0.820041$$.

Compared to the exact value $$y(0.1) = e^{-0.2}(1 + 0.1^4/4) \approx 0.818751$$, the error is $$0.00129$$ (more than **14× smaller** than Euler's error of $$0.01875$$).

### Example 2: Standard Heun vs. Semilinear Heun on a Rapidly Decaying Nonlinear ODE

Compare standard Improved Euler against **Semilinear Improved Euler** with coarse step $$h = 0.25$$ on $$[0, 1]$$ for the Bernoulli IVP:

$$y' + 3y = y^2, \qquad y(0) = 1,$$

whose exact solution is $$y(x) = \frac{3 e^{-3x}}{2 + e^{-3x}}$$.

**Semilinear setup:** Using $$y_1(x) = e^{-3x}$$ and $$y = u e^{-3x}$$ gives $$u' = e^{-3x} u^2, u(0) = 1$$.

| $$x$$ | Exact $$y(x)$$ | Standard Heun | Standard Error | Semilinear Heun | Semilinear Error |
|---:|---:|---:|---:|---:|---:|
| 0.25 | 0.573175 | 0.593750 | 0.020575 | 0.574992 | 0.001817 |
| 0.50 | 0.301103 | 0.333442 | 0.032340 | 0.303192 | 0.002089 |
| 0.75 | 0.150184 | 0.182160 | 0.031976 | 0.151613 | 0.001429 |
| 1.00 | 0.072867 | 0.098172 | 0.025305 | 0.073665 | 0.000798 |

At $$x = 1.00$$, Trench's semilinear method is **over 31× more accurate** than standard Improved Euler at the exact same step size!

## Real-World Applications

- **Stiff Circuits & Reaction Kinetics:** Modern *exponential integrators* generalize Trench's semilinear trick to large systems with fast linear decay and slower nonlinear coupling.
- **Real-Time Physics Engines:** Heun and Midpoint integrators provide an ideal balance of speed (2 force evaluations per frame) and second-order accuracy.

## Practice Exercises (5 Tiers)

### Tier 1 (Recall)
If you reduce the step size $$h$$ by a factor of $$4$$ in Improved Euler, by approximately what factor does the global error at the endpoint decrease?

<details markdown="1">
<summary>Show Solution</summary>

Because the global error is $$O(h^2)$$, shrinking $$h$$ by a factor of $$4$$ reduces the error by roughly $$4^2 = 16$$.

</details>

### Tier 2 (Comprehension)
Take one step of the Midpoint method with $$h = 0.2$$ to estimate $$y(0.2)$$ for $$y' = x + y, y(0) = 1$$.

<details markdown="1">
<summary>Show Solution</summary>

$$k_1 = f(0, 1) = 1$$; midpoint $$(0.1, 1.1)$$; $$k_2 = f(0.1, 1.1) = 1.2$$; $$y_1 = 1 + 0.2(1.2) = 1.24$$ (exact: $$2e^{0.2} - 1.2 \approx 1.2428$$).

</details>

### Tier 3 (Application)
Write the transformed semilinear IVP for $$u(x)$$ when applying Trench's semilinear method to $$y' + 4y = \sin x, y(0) = 2$$.

<details markdown="1">
<summary>Show Solution</summary>

Using $$y_1(x) = e^{-4x}$$ and $$y = u e^{-4x}$$ yields $$u' = e^{4x}\sin x$$, $$u(0) = 2$$, with $$y_i = u_i e^{-4x_i}$$.

</details>

### Tier 4 (Analysis)
Show that for $$y' = \lambda y$$, both Improved Euler (2) and Midpoint (3) produce the exact same recurrence

$$y_{i+1} = \left(1 + h\lambda + \frac{(h\lambda)^2}{2}\right)y_i,$$

matching the Taylor expansion of $$e^{h\lambda}$$ through $$O(h^2)$$.

<details markdown="1">
<summary>Show Solution</summary>

For Improved Euler, $$k_1 = \lambda y_i$$ and $$k_2 = \lambda(1 + h\lambda)y_i$$ give $$y_{i+1} = \left(1 + h\lambda + \frac{h^2\lambda^2}{2}\right)y_i$$. For Midpoint, $$k_2 = \lambda\left(1 + \frac{h\lambda}{2}\right)y_i$$ gives the identical polynomial, which differs from $$e^{h\lambda}$$ by $$O(h^3)$$.

</details>

### Tier 5 (Open Challenge)
For the general two-stage Runge–Kutta method $$y_{i+1} = y_i + h(a k_1 + b k_2)$$ with $$k_1 = f(x_i, y_i)$$ and $$k_2 = f(x_i + \alpha h, y_i + \beta h k_1)$$, use a two-variable Taylor expansion to prove that second-order accuracy (LTE $$= O(h^3)$$) requires $$a + b = 1$$ and $$b\alpha = b\beta = \frac{1}{2}$$. Verify that Improved Euler, Midpoint, and Ralston's method ($$a = \frac{1}{3}, b = \frac{2}{3}, \alpha = \beta = \frac{3}{4}$$) all satisfy these conditions.

## Key Takeaways

- **Improved Euler (Heun):** $$y_{i+1} = y_i + \frac{h}{2}\bigl(f(x_i, y_i) + f(x_i + h, y_i + h f(x_i, y_i))\bigr)$$, global error $$O(h^2)$$.
- **Midpoint:** $$y_{i+1} = y_i + h\,f\!\left(x_i + \frac{h}{2},\, y_i + \frac{h}{2}f(x_i, y_i)\right)$$, global error $$O(h^2)$$.
- **Semilinear (Trench):** For $$y' + p(x)y = g(x, y)$$, set $$y = u y_1$$ ($$y_1' + p y_1 = 0$$), solve $$u' = g(x, u y_1)/y_1$$ numerically, and reconstruct $$y_i = u_i y_1(x_i)$$.

## References

- Trench, W. F. (2013). *Elementary Differential Equations with Boundary Value Problems*, Section 3.2: The Improved Euler Method and Related Methods, pp. 109–118. [Open PDF](https://facultyweb.kennesaw.edu/lritter/ElementaryDiffEq_Trench.pdf).
