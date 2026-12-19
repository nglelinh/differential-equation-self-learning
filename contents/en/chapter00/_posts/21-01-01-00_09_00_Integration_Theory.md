---
layout: post
title: "00-09 Integration Theory"
chapter: '00'
order: 9
owner: Course Team
lang: en
categories:
- chapter00
lesson_type: required
---

Solving differential equations constantly requires swapping limits, derivatives, and integrals: differentiating under an integral sign, integrating Fourier or power series term by term, and taking limits of approximate solutions. **Integration theory** (from Riemann to Lebesgue) gives the exact theorems that make these interchanges rigorous instead of hopeful guesses.

## Key Ideas: Four Pillars of Integration Theory for ODEs & PDEs

1. **Riemann vs. Lebesgue Integration:**
   Riemann integration partitions the domain, whereas Lebesgue integration partitions the range—handling discontinuous functions and making $$L^p$$ spaces **complete**.
2. **Convergence Theorems (MCT & DCT):**
   The Monotone Convergence Theorem and **Dominated Convergence Theorem** tell us when $$\lim_{n\to\infty} \int f_n = \int \lim_{n\to\infty} f_n$$ holds safely.
3. **Leibniz Rule (Differentiation Under the Integral Sign):**
   If $$f$$ and $$\partial_t f$$ are suitably dominated, $$\frac{d}{dt}\int_a^b f(t, x)\,dx = \int_a^b \frac{\partial f}{\partial t}(t, x)\,dx$$—essential for Laplace transforms and Duhamel's principle.
4. **Fubini / Tonelli Theorems:**
   Under nonnegativity (Tonelli) or absolute integrability (Fubini), we may interchange the order of integration: $$\iint f(x, y)\,dx\,dy = \iint f(x, y)\,dy\,dx$$—crucial for convolution theorems.

## Objectives
- Identify when an improper integral such as the Laplace transform converges absolutely.
- Apply the Dominated Convergence Theorem to justify passing a limit or derivative inside an integral.
- Use Fubini's theorem to prove the Laplace convolution property.

## Formal Results

**Theorem (Dominated Convergence Theorem).** Suppose $$f_n \to f$$ pointwise almost everywhere on a measure space $$E$$, and there exists an integrable dominating function $$g \in L^1(E)$$ such that $$\lvert f_n(x) \rvert \le g(x)$$ for all $$n$$. Then $$f \in L^1(E)$$ and

$$
\lim_{n \to \infty} \int_E f_n(x)\,dx = \int_E f(x)\,dx.
$$

**Theorem (Fubini's Theorem).** If $$\int_X \int_Y \lvert f(x, y) \rvert\,dy\,dx < \infty$$, then the iterated integrals exist and are equal:

$$
\int_X \left(\int_Y f(x, y)\,dy\right)dx = \int_Y \left(\int_X f(x, y)\,dx\right)dy.
$$

## Worked Examples

### Example 1: Differentiating the Laplace Transform
Let $$F(s) = \int_0^\infty e^{-st} f(t)\,dt$$, where $$\lvert f(t) \rvert \le M e^{ct}$$. For any $$s_0 > c$$ and $$s \ge s_0$$,

$$
\left\lvert \frac{\partial}{\partial s}\bigl(e^{-st} f(t)\bigr) \right\rvert = t e^{-st} \lvert f(t) \rvert \le M t e^{-(s_0 - c)t},
$$

which is integrable on $$[0, \infty)$$. By the Leibniz/DCT rule, we can safely differentiate inside the integral:

$$
F'(s) = -\int_0^\infty t e^{-st} f(t)\,dt = -\mathcal{L}\{t f(t)\}(s).
$$

### Example 2: Convolution via Fubini's Theorem
For $$f, g$$ of exponential order and $$s$$ sufficiently large,

$$
\mathcal{L}\{f * g\}(s) = \int_0^\infty e^{-st} \left(\int_0^t f(\tau) g(t-\tau)\,d\tau\right)dt.
$$

Swapping the integration order over $$0 \le \tau \le t < \infty$$ (justified by Fubini) and substituting $$u = t - \tau$$ yields

$$
\int_0^\infty e^{-s\tau} f(\tau) \left(\int_0^\infty e^{-su} g(u)\,du\right) d\tau = \mathcal{L}\{f\}(s)\,\mathcal{L}\{g\}(s).
$$

## Common Misconceptions
- **Limits always commute with integrals:** False. Consider $$f_n(x) = n \mathbf{1}_{(0, 1/n)}(x)$$: $$f_n(x) \to 0$$ pointwise for every $$x > 0$$, yet $$\int_0^1 f_n(x)\,dx = 1$$ for all $$n$$ (no integrable dominating function exists).
- **Iterated integrals can always be swapped:** Check absolute integrability (Fubini) or nonnegativity (Tonelli) before reversing the order of integration.

## Applications
These theorems power **Laplace and Fourier transform identities**, **Green's functions**, **Sobolev/weak derivative definitions**, and **energy methods** for PDEs.

## Summary
- Lebesgue integration completes $$L^p$$ spaces and handles rough functions arising in PDEs.
- Dominated Convergence justifies swapping limits and derivatives with integrals when an $$L^1$$ dominating bound exists.
- Fubini/Tonelli justify swapping double integrals such as convolutions.
