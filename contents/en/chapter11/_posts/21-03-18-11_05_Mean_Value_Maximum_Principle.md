---
layout: post
title: "11-05 Mean Value Property and Maximum Principle"
chapter: '11'
order: 5
owner: Course Team
lang: en
categories:
- chapter11
lesson_type: required
---

> **Storytelling Hook:** Suppose you measure the temperature on the walls of a source-free room and find every point on the boundary sits between $$18^\circ\text{C}$$ and $$24^\circ\text{C}$$. Without ever stepping inside, you can guarantee with mathematical certainty that no interior point is $$24.1^\circ\text{C}$$—and if even one interior point hits $$24^\circ\text{C}$$, the entire room must be a uniform $$24^\circ\text{C}$$. That astonishing rigidity flows from the **Mean Value Property** and **Maximum Principle**.

## Learning Objectives

This lesson studies qualitative properties of harmonic functions. Students should understand the mean value property, maximum principle, and the resulting uniqueness phenomena.

## Prerequisites

Students should know Laplace's equation and the idea that harmonic functions describe source-free equilibrium.

## Key ideas: Rigidity, Averaging, and Stability of Harmonic Functions

Four interlocking theorems turn the local statement $$\Delta u = 0$$ into global structural control:

1. **Spherical and Solid Mean Value Identities:** For any harmonic function $$u$$ and any closed ball $$\overline{B_R(x_0)} \subset \Omega$$, $$u(x_0)$$ equals both the surface average on $$\partial B_R(x_0)$$ and the volume average over $$B_R(x_0)$$. Conversely, any continuous function with the Mean Value Property is automatically $$C^\infty$$ and harmonic.
2. **Weak and Strong Maximum Principles:** On a bounded connected domain $$\Omega$$, a non-constant harmonic function attains its strict maximum and minimum exclusively on $$\partial\Omega$$. Reaching an extremum in the interior forces $$u$$ to be constant everywhere in $$\Omega$$.
3. **Uniqueness and $$L^\infty$$ Stability:** If two harmonic functions $$u_1, u_2$$ satisfy $$\vert u_1 - u_2\vert  \le \varepsilon$$ on $$\partial\Omega$$, applying the Maximum Principle to $$w = u_1 - u_2$$ proves $$\vert u_1 - u_2\vert  \le \varepsilon$$ throughout $$\Omega$$—giving immediate uniqueness ($$\varepsilon = 0$$) and continuous dependence on boundary data.
4. **Harnack's Inequality and Liouville's Theorem:** Positive harmonic functions cannot vary wildly on compact subsets (Harnack), and any bounded harmonic function on all of $$\mathbb{R}^n$$ must be constant (Liouville), echoing Liouville's theorem in complex analysis.

## Introduction

![Mean value property and maximum principle]({{ site.imgurl }}/chapter_img/chapter11/05_mean_value_maximum_principle.svg)

One of the most remarkable aspects of Laplace's equation is how rigid its solutions are. Harmonic functions do not behave like arbitrary smooth functions. They satisfy strong average and extremum properties that reveal how tightly the interior is controlled by the surrounding values.

The mean value property and the maximum principle are two of the most elegant expressions of this rigidity. Together, they explain why harmonic functions are so special and why elliptic equations are dominated by boundary behavior.

## Concept in Three Ways

### Intuitive View

A harmonic function is locally balanced. Its value at a point is not determined by a local spike or dip, but by a kind of equilibrium with nearby values.

### Visual View

If we average a harmonic function around a circle, the average equals the value at the center. This means the function cannot hide a sharp isolated peak in the interior.

### Formal View

For a harmonic function, the value at a point equals the average of the function on suitable surrounding spheres or circles. From this one derives the maximum principle: a nonconstant harmonic function cannot attain its maximum or minimum in the interior.

## Why These Principles Matter

These results are among the deepest structural theorems of elliptic PDE theory. They show that the interior values are constrained by the boundary, and they imply strong uniqueness results.

They also provide one of the clearest examples in analysis of how a differential equation can impose global geometric behavior.

## Common Misconceptions

### "The mean value property is just a nice curiosity"

No. It is a fundamental characterization of harmonicity.

### "A harmonic function can have a sharp interior maximum if it is smooth enough"

No. The maximum principle forbids this unless the function is constant.

### "These are only abstract theorems with no practical role"

No. They are central for uniqueness, estimates, and qualitative understanding.

## Suggested Learning Path

### Step 1: Start from equilibrium intuition

Students should think of harmonic functions as perfectly balanced states.

### Step 2: Introduce the averaging principle

The mean value property should be presented visually and conceptually.

### Step 3: Derive the maximum principle idea

Students should see why interior spikes are impossible.

### Step 4: Apply to uniqueness

This is where the theory becomes operational.

### Checkpoints

- Can students explain the mean value property in words?
- Do they understand why an interior maximum is incompatible with harmonic balance?
- Can they connect these principles to uniqueness of solutions?

## Worked Examples


### Worked example: Direct Verification of the Mean Value Property and Boundary Bounds

Consider $$u(x,y) = x^2 - y^2 + 3x - 2$$. First verify directly that its average over *any* circle of radius $$R > 0$$ centered at $(1,2)$ equals $$u(1,2)$$, and then use the Maximum Principle to find the exact extrema of $$u$$ on the closed unit disk $$\overline{B_1}$$.

1. **Verify harmonicity and center value:** $$\Delta u = 2 - 2 = 0$$, so $$u$$ is harmonic everywhere. At $(1,2)$,
   $$u(1,2) = 1^2 - 2^2 + 3(1) - 2 = 1 - 4 + 3 - 2 = -2.$$
2. **Parameterize the circle of radius $$R$$ around $(1,2)$:** Write $$x = 1 + R\cos\theta$$, $$y = 2 + R\sin\theta$$ for $$\theta \in [0, 2\pi]$$. Expanding $$u$$ on this circle:
   $$u(1+R\cos\theta, 2+R\sin\theta) = (1 + 2R\cos\theta + R^2\cos^2\theta) - (4 + 4R\sin\theta + R^2\sin^2\theta) + (3 + 3R\cos\theta) - 2.$$
   Collect terms using $$\cos^2\theta - \sin^2\theta = \cos(2\theta)$$:
   $$u(1+R\cos\theta, 2+R\sin\theta) = -2 + 5R\cos\theta - 4R\sin\theta + R^2\cos(2\theta).$$
3. **Take the circular average:** Since $$\int_0^{2\pi} \cos\theta\,d\theta = \int_0^{2\pi} \sin\theta\,d\theta = \int_0^{2\pi} \cos(2\theta)\,d\theta = 0$$,
   $$\frac{1}{2\pi}\int_0^{2\pi} u(1+R\cos\theta, 2+R\sin\theta)\,d\theta = -2 = u(1,2),$$
   independently of $$R$$!
4. **Find the global maximum and minimum on $$\overline{B_1}$$:** By the Maximum Principle, extrema must lie on $$x^2 + y^2 = 1$$, where $$y^2 = 1 - x^2$$ for $$x \in [-1,1]$$. Substituting eliminates $$y$$:
   $$g(x) = x^2 - (1 - x^2) + 3x - 2 = 2x^2 + 3x - 3, \qquad x \in [-1,1].$$
   The critical point $$g'(x) = 4x + 3 = 0$$ gives $$x = -3/4 \in [-1,1]$$, where $$g(-3/4) = 2(9/16) - 9/4 - 3 = -33/8 = -4.125$$. Checking endpoints: $$g(-1) = -4$$, $$g(1) = 2$$. Thus on all of $$\overline{B_1}$$, $$-4.125 \le u(x,y) \le 2$$, attained on $$\partial B_1$$ at $$(-3/4, \pm\sqrt{7}/4)$$ and $(1,0)$, respectively.

### Example 1: Constant Function

A constant function is harmonic and trivially satisfies both the mean value property and the maximum principle.

### Example 2: Linear Harmonic Function

A linear harmonic function has no isolated interior maximum, illustrating the rigidity of harmonic behavior.

### Example 3: Uniqueness of a Boundary-Value Problem

If two harmonic functions share the same boundary values, their difference is harmonic with zero boundary data. The maximum principle forces the difference to vanish.

## Regular Boundary Points for the Dirichlet Problem

The maximum principle gives **uniqueness** for the Dirichlet problem

$$
\Delta u = 0 \ \text{in } \Omega, \qquad u = g \ \text{on } \partial\Omega,
$$

but says nothing about the **existence** of a classical solution $$u \in C^2(\Omega)\cap C(\bar{\Omega})$$. Whether the solution really attains the boundary data depends on the **geometry of the boundary** at each point. This is what regularity of the boundary measures.

### Barriers and regular boundary points

<div class="textbook-definition" markdown="1">
**Definition (Barrier, regular boundary point).** Let $$\Omega \subset \mathbb{R}^n$$ be a bounded domain and $$\xi \in \partial\Omega$$. A function $$w \in C(\bar{\Omega})$$ is a **barrier** at $$\xi$$ if

1. $$w$$ is superharmonic in $$\Omega$$ (for instance harmonic, or $$\Delta w \le 0$$);
2. $$w(\xi) = 0$$ and $$w(x) > 0$$ for every $$x \in \bar{\Omega}\setminus\{\xi\}$$.

The point $$\xi$$ is a **regular boundary point** if a barrier exists at $$\xi$$. The boundary $$\partial\Omega$$ is **regular** if all of its points are regular.
</div>

Intuition: a barrier is a harmonic "funnel" touching zero exactly at $$\xi$$. It lets us squeeze the Perron solution between $$g(\xi) \pm \big(\varepsilon + k\,w(x)\big)$$, forcing it to tend to $$g(\xi)$$ as $$x \to \xi$$.

<div class="textbook-theorem" markdown="1">
**Theorem (Perron).** Let $$\Omega$$ be a bounded domain. The Dirichlet problem $$\Delta u = 0$$ in $$\Omega$$, $$u = g$$ on $$\partial\Omega$$ has a classical solution $$u \in C^2(\Omega)\cap C(\bar{\Omega})$$ **for every** $$g \in C(\partial\Omega)$$ if and only if every point of $$\partial\Omega$$ is regular. The solution is then unique (by the maximum principle).
</div>

Hence the equivalent definition often used in exams: **the boundary $$\partial\Omega$$ is regular if the Dirichlet problem for Laplace's equation has a classical solution, continuous up to the boundary, for every continuous boundary datum.**

### Two sufficient geometric criteria

<div class="textbook-theorem" markdown="1">
**Proposition (Exterior sphere condition).** If at $$\xi \in \partial\Omega$$ there is a ball $$B(y,\rho)$$ with $$\overline{B(y,\rho)} \cap \bar{\Omega} = \{\xi\}$$, then $$\xi$$ is regular. An explicit barrier is

$$
w(x) = \begin{cases} \ln\dfrac{\lvert x - y\rvert}{\rho}, & n = 2,\\[2mm] \rho^{2-n} - \lvert x - y\rvert^{2-n}, & n \ge 3. \end{cases}
$$

Here $$y$$ is the center of the exterior ball.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Since $$y \notin \bar{\Omega}$$, $$w$$ is a shifted fundamental solution, harmonic in $$\Omega$$ and continuous on $$\bar{\Omega}$$. It is strictly increasing in $$\lvert x - y\rvert$$ and vanishes when $$\lvert x - y\rvert = \rho$$. For $$x \in \bar{\Omega}\setminus\{\xi\}$$ we have $$\lvert x - y\rvert > \rho$$ (the closed ball touches $$\bar{\Omega}$$ only at $$\xi$$), so $$w(x) > 0$$, while $$w(\xi) = 0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition (Exterior cone condition).** If there is a finite right circular cone $$K$$ with vertex $$\xi$$ (positive opening angle, truncated at some height $$h > 0$$) such that $$K \cap \Omega = \varnothing$$, then $$\xi$$ is regular. In the plane an even weaker condition suffices: a **line segment** lying outside $$\Omega$$ with one endpoint at $$\xi$$.
</div>

A barrier for this "degenerate cone" in $$\mathbb{R}^2$$: if $$\xi = 0$$ and the ray $$\{(x,0): x \le 0\}$$ lies outside $$\Omega$$, then in polar coordinates with $$\theta \in (-\pi,\pi)$$ the function $$w = \sqrt{r}\,\cos(\theta/2) = \operatorname{Re}\sqrt{z}$$ is harmonic (real part of a holomorphic function), positive for $$r > 0$$ and zero at the origin.

<div class="textbook-statement" markdown="1">
**Remark.** Exterior sphere $$\Rightarrow$$ exterior cone: a ball tangent at $$\xi$$ always contains a narrow truncated cone with vertex $$\xi$$ pointing towards its center. Consequently every $$C^2$$ domain, every convex domain (use a supporting hyperplane) and every polygon has a regular boundary. The converse fails: a reentrant corner of a polygon has no exterior ball but still satisfies the exterior cone condition.
</div>

### Illustration on the annulus

Let $$R = \{(x,y)\in\mathbb{R}^2 : 1 < x^2 + y^2 < 4\}$$. Its boundary consists of the circles $$\lvert x\rvert = 1$$ and $$\lvert x\rvert = 2$$.

1. **Outer circle.** Take $$\xi$$ with $$\lvert \xi\rvert = 2$$. Choose the center $$y = \tfrac{3}{2}\xi$$ (so $$\lvert y\rvert = 3$$) and radius $$\rho = 1$$. For $$x$$ in the closed ball $$\overline{B(y,1)}$$, the triangle inequality gives $$\lvert x\rvert \ge \lvert y\rvert - \lvert x - y\rvert \ge 3 - 1 = 2$$, with equality only at $$x = \xi$$. Thus $$\overline{B(y,1)} \cap \bar{R} = \{\xi\}$$: the disk sits just outside the annulus and kisses it only at $$\xi$$. Barrier: $$w(x) = \ln\lvert x - \tfrac{3}{2}\xi\rvert$$.
2. **Inner circle.** Take $$\xi$$ with $$\lvert\xi\rvert = 1$$. The exterior disk must lie **inside the hole**: choose $$y = \tfrac{1}{2}\xi$$, $$\rho = \tfrac{1}{2}$$. For $$x \in \overline{B(y,\tfrac12)}$$ we get $$\lvert x\rvert \le \lvert y\rvert + \lvert x - y\rvert \le 1$$, with equality only at $$x = \xi$$. Hence $$\overline{B(y,\tfrac12)} \cap \bar{R} = \{\xi\}$$. Barrier: $$w(x) = \ln\big(2\lvert x - \tfrac{1}{2}\xi\rvert\big)$$.

Note that the whole hole $$B(0,1)$$ cannot serve as the exterior ball, because $$\overline{B(0,1)}\cap\bar{R}$$ is the **entire circle**, not a single point — a smaller disk tangent internally at $$\xi$$ is needed. Each of the exterior disks above also contains a narrow cone with vertex $$\xi$$, so the exterior cone condition holds as well.

Conclusion: every boundary point of $$R$$ is regular, so the Dirichlet problem on the annulus is solvable for **every** continuous datum on the two circles. For example, with $$u = 0$$ on $$r = 1$$ and $$u = 1$$ on $$r = 2$$, the solution $$u = \dfrac{\ln r}{\ln 2}$$ is continuous up to the boundary, as Perron's theorem predicts.

### Counterexample: an isolated boundary point is not regular

Consider the punctured disk $$\Omega = \{0 < x^2 + y^2 < 1\}$$, whose boundary is $$\{r = 1\}\cup\{0\}$$. Let $$g = 0$$ on $$r = 1$$ and $$g(0) = 1$$. Suppose a solution $$u \in C^2(\Omega)\cap C(\bar{\Omega})$$ exists; then $$u$$ is bounded, $$\lvert u\rvert \le M$$. For $$\varepsilon > 0$$ put

$$
w_\varepsilon(x) = u(x) - \varepsilon\ln\frac{1}{\lvert x\rvert}.
$$

The function $$w_\varepsilon$$ is harmonic in $$\Omega$$, equals $$0$$ on $$r = 1$$, and $$w_\varepsilon \to -\infty$$ as $$x \to 0$$. The maximum principle on the annulus $$\delta < r < 1$$ with $$\delta$$ small gives $$w_\varepsilon \le 0$$, i.e. $$u(x) \le \varepsilon\ln(1/\lvert x\rvert)$$. Letting $$\varepsilon \to 0$$: $$u \le 0$$. The same argument for $$-u$$ gives $$u \ge 0$$. Hence $$u \equiv 0$$ in $$\Omega$$, contradicting $$u(x) \to 1$$ as $$x \to 0$$.

<div class="textbook-statement" markdown="1">
**Conclusion.** The isolated point $$0$$ of the boundary of the punctured disk is **not regular**: harmonic functions "do not see" a single point (removable singularity). The exterior cone condition also fails, since no segment outside $$\Omega$$ ends at $$0$$.
</div>

The trick of adding $$\varepsilon\ln\lvert x - p\rvert$$ also yields a useful fact: **in the plane, the maximum principle still holds for bounded harmonic functions whose boundary data are discontinuous at finitely many points.** We use this in the triangle example below.

## The Schwarz Reflection Principle for Harmonic Functions

In Chapter 10 we used even/odd reflection to solve the wave equation on a half-line. For harmonic functions the idea is the same: a homogeneous boundary condition on a **straight segment** lets us "mirror" the solution to the other side while keeping it harmonic. Let $$\Omega^+$$ be a domain in the half-plane $$y > 0$$ whose boundary contains an open segment $$L$$ of the axis $$y = 0$$; let $$\Omega^- = \{(x,-y) : (x,y)\in\Omega^+\}$$ be its mirror image, and assume $$\Omega = \Omega^+\cup L\cup\Omega^-$$ is a domain.

<div class="textbook-theorem" markdown="1">
**Theorem (Schwarz reflection — homogeneous Dirichlet condition, odd reflection).** If $$u \in C^2(\Omega^+)\cap C(\Omega^+\cup L)$$ is harmonic in $$\Omega^+$$ and $$u = 0$$ on $$L$$, then

$$
\tilde{u}(x,y) = \begin{cases} u(x,y), & y \ge 0,\\ -u(x,-y), & y < 0 \end{cases}
$$

is harmonic in all of $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** On $$\Omega^-$$ the function $$-u(x,-y)$$ is harmonic because the Laplacian is invariant under $$y \mapsto -y$$. The function $$\tilde{u}$$ is continuous on $$\Omega$$ (both pieces vanish on $$L$$). It remains to check points $$p \in L$$. Take a disk $$D = B(p,r) \subset \Omega$$ and let $$v$$ be the Poisson solution of the Dirichlet problem on $$D$$ with data $$\tilde{u}$$ on $$\partial D$$. These data are odd in $$y$$, so $$-v(x,-y)$$ solves the same problem; by uniqueness $$v(x,-y) = -v(x,y)$$, hence $$v = 0$$ on $$D\cap L$$. On the upper half-disk $$D^+$$ the difference $$v - \tilde{u}$$ is harmonic, continuous up to the boundary and zero on the whole boundary (arc: same data; diameter: both zero). By the maximum principle $$v = \tilde{u}$$ on $$D^+$$, and similarly on $$D^-$$. Thus $$\tilde{u} = v$$ is harmonic in $$D$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem (Schwarz reflection — homogeneous Neumann condition, even reflection).** If $$u \in C^2(\Omega^+)\cap C^1(\Omega^+\cup L)$$ is harmonic in $$\Omega^+$$ and $$u_y = 0$$ on $$L$$, then

$$
\tilde{u}(x,y) = \begin{cases} u(x,y), & y \ge 0,\\ u(x,-y), & y < 0 \end{cases}
$$

is harmonic in all of $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** We reduce to the Dirichlet case via a harmonic conjugate. Take a disk $$D = B(p,r)\subset\Omega$$ with $$p \in L$$. On the (simply connected) half-disk $$D^+$$ choose a harmonic conjugate $$w$$ of $$u$$: $$w_x = -u_y$$, $$w_y = u_x$$. Since $$\nabla u$$ is continuous up to $$L$$, $$w$$ extends as a $$C^1$$ function up to $$D\cap L$$, and $$w_x = -u_y = 0$$ on the segment $$D\cap L$$, so $$w$$ is constant there; subtracting that constant, $$w = 0$$ on $$D\cap L$$. By the previous theorem the odd reflection $$W$$ of $$w$$ is harmonic in $$D$$. Let $$U$$ satisfy $$U_x = W_y$$, $$U_y = -W_x$$ in $$D$$ (it exists since $$D$$ is simply connected), normalized so that $$U = u$$ on $$D^+$$. For $$y < 0$$ we have $$W(x,y) = -w(x,-y)$$, so

$$
U_x(x,y) = W_y(x,y) = w_y(x,-y) = u_x(x,-y), \qquad U_y(x,y) = -W_x(x,y) = w_x(x,-y) = -u_y(x,-y).
$$

This is exactly the gradient of $$u(x,-y)$$, so $$U(x,y) - u(x,-y)$$ is constant on $$D^-$$; by continuity across $$L$$ the constant is $$0$$. Thus $$\tilde{u} = U$$ is harmonic in $$D$$.
</div>

<div class="textbook-statement" markdown="1">
**Rule of thumb.** $$u = 0$$ on a straight segment $$\Rightarrow$$ **odd** reflection; $$\partial_\nu u = 0$$ on a straight segment $$\Rightarrow$$ **even** reflection. Reflection turns a mixed Dirichlet–Neumann problem into a pure Dirichlet problem on the doubled domain, where the maximum principle and separation of variables apply directly.
</div>

### Example: A Mixed Problem on a Triangle

Let $$T = \{(x,y) : 0 < y < 1 - \lvert 1 - x\rvert\}$$, the triangle with vertices $$(0,0)$$, $$(2,0)$$, $$(1,1)$$, and consider

$$
\begin{cases}
\Delta u = 0 & \text{in } T,\\
u_y(x,0) = 0, & 0 < x < 2,\\
u(y,y) = y, & 0 \le y < 1 \quad (\text{left side } y = x),\\
u(2-y,y) = 0, & 0 \le y < 1 \quad (\text{right side } y = 2 - x).
\end{cases}
$$

Task: prove $$0 < u < 1$$ in $$T$$ and find $$u$$.

**Step 1: Even reflection across $$y = 0$$.** The homogeneous Neumann condition on the base suggests the even reflection $$\tilde{u}(x,y) = u(x,\lvert y\rvert)$$. By the Schwarz principle $$\tilde{u}$$ is harmonic in the rotated square

$$
Q = \{(x,y) : \lvert y\rvert < 1 - \lvert 1 - x\rvert\},
$$

with vertices $$(0,0)$$, $$(1,1)$$, $$(2,0)$$, $$(1,-1)$$. Boundary data of $$\tilde{u}$$ on $$\partial Q$$:

- on the two left sides $$y = \pm x$$, $$0 \le x \le 1$$: $$\tilde{u} = x$$ (since $$\tilde{u}(x,-x) = u(x,x) = x$$);
- on the two right sides $$y = \pm(2 - x)$$: $$\tilde{u} = 0$$.

Conversely, the Dirichlet problem on $$Q$$ with these even data has a unique solution $$U$$; since $$U(x,-y)$$ is also a solution, $$U$$ is even in $$y$$, so $$U_y(x,0) = 0$$ and $$U\vert_T$$ solves the original problem. The two problems are **equivalent**.

**Step 2: The maximum principle gives $$0 < u < 1$$.** The boundary data on $$\partial Q$$ lie in $$[0,1]$$ and are not constant. They are discontinuous only at the two vertices $$(1,\pm 1)$$ (jumping from $$1$$ to $$0$$), so by the remark at the end of the regular-boundary section the maximum principle still applies to the bounded solution: $$0 \le \tilde{u} \le 1$$ on $$Q$$. By the strong maximum principle ($$Q$$ connected, $$\tilde{u}$$ nonconstant) the inequalities are strict: $$0 < \tilde{u} < 1$$ in $$Q$$. Since $$T \subset Q$$ (including the interior points of the base $$0 < x < 2$$, $$y = 0$$), we obtain

$$
0 < u < 1 \quad \text{in } T.
$$

Note: without reflection we cannot apply a Dirichlet-type maximum principle directly, since the values of $$u$$ on the base are unknown; reflection turns the base into **interior points**, where extrema cannot occur.

**Step 3: Rotate by $$45^\circ$$ to the unit square.** Put

$$
X = \frac{x + y}{2}, \qquad Y = \frac{x - y}{2} \qquad (x = X + Y,\ y = X - Y).
$$

This is a $$45^\circ$$ rotation combined with scaling by $$1/\sqrt{2}$$, sending $$(0,0)\mapsto(0,0)$$, $$(1,1)\mapsto(1,0)$$, $$(2,0)\mapsto(1,1)$$, $$(1,-1)\mapsto(0,1)$$, i.e. $$Q \mapsto (0,1)^2$$. With $$V(X,Y) = \tilde{u}(X+Y, X-Y)$$ the chain rule gives $$V_{XX} + V_{YY} = 2(\tilde{u}_{xx} + \tilde{u}_{yy}) = 0$$, so $$V$$ is still harmonic. The boundary data become

$$
V(X,0) = X, \qquad V(0,Y) = Y, \qquad V(1,Y) = 0, \qquad V(X,1) = 0.
$$

**Step 4: Separation of variables (as in Lesson 11.2).** Write $$V = A + B$$, where $$A$$ carries the data $$X$$ on the side $$Y = 0$$ (zero on the other three sides) and $$B(X,Y) = A(Y,X)$$ by symmetry. Separation of variables gives

$$
A(X,Y) = \sum_{n=1}^{\infty} a_n \sin(n\pi X)\,\frac{\sinh\big(n\pi(1-Y)\big)}{\sinh(n\pi)}, \qquad a_n = 2\int_0^1 X\sin(n\pi X)\,dX = \frac{2(-1)^{n+1}}{n\pi}.
$$

Therefore

$$
V(X,Y) = \sum_{n=1}^{\infty} \frac{2(-1)^{n+1}}{n\pi\,\sinh(n\pi)}\Big[\sin(n\pi X)\sinh\big(n\pi(1-Y)\big) + \sin(n\pi Y)\sinh\big(n\pi(1-X)\big)\Big],
$$

and the solution of the original problem is $$u(x,y) = V\!\left(\dfrac{x+y}{2}, \dfrac{x-y}{2}\right)$$ for $$(x,y)\in T$$.

**Check.** On the base $$y = 0$$ we have $$X = Y$$, and $$u_y = \tfrac{1}{2}(V_X - V_Y) = 0$$ because $$V$$ is symmetric under $$X \leftrightarrow Y$$ — exactly the Neumann condition. At the center of the square, $$u(1,0) = V(\tfrac12,\tfrac12) = \tfrac14$$ (computed numerically from the series, and also obtainable from the symmetry of harmonic measure), well inside $$(0,1)$$.

## Conceptual Questions

1. Why does the mean value property express local equilibrium?
2. Why is the maximum principle a global consequence of local harmonicity?
3. Why are these principles so useful for uniqueness?

## Application Problems

1. Why does steady-state temperature inside a plate not develop an interior hot spot unless the boundary or source structure forces it?
2. Why is electrostatic potential in a charge-free region strongly constrained by surrounding values?
3. Why are qualitative principles valuable when explicit formulas are difficult or impossible?

## Interactive Teaching Strategies

- Use circle-averaging pictures to visualize the mean value property.
- Ask students to predict whether a nonconstant harmonic function can peak inside the domain.
- Compare harmonic functions with generic smooth functions that do not satisfy Laplace's equation.
- Use uniqueness proofs as the first serious application.

## Differentiation

### Support for Struggling Students

Students needing support should begin with graphical intuition and simple harmonic examples before formal theorem statements.

### Challenge for Advanced Students

Advanced students can investigate converse questions, such as whether the mean value property characterizes harmonic functions.

## Summary

Harmonic functions are rigid objects. The mean value and maximum principles express this rigidity in elegant and powerful ways, and they are among the most important structural tools in elliptic PDE theory.

## Extended: Applications, Intuition, and Visualization

### 1. Real-World Applications

#### Validating thermal sensor data
- Problem: If boundary temperatures stay within a fixed range, the interior cannot exceed that range when there is no source.
- Model: This follows from the maximum principle for $$ \Delta u=0 $$.
- Assumptions and limitations: Connected domain, sufficiently smooth harmonic function.
- Interpretation: Extremes of a harmonic function occur on the boundary, not in the interior.

#### Electrostatic potential without interior extrema
- Problem: In a charge-free region, electrostatic potential cannot have a strict interior maximum or minimum.
- Model: Mean value property and maximum principle for harmonic functions.
- Assumptions and limitations: No internal sources, sufficient smoothness.
- Interpretation: This qualitative fact is often more useful than an explicit formula.

### 2. Additional Intuition and Connections

The mean value property says that the value at a point equals the average over nearby circles. If a point were a genuine interior maximum, nearby averages would have to be smaller, which is impossible. That is the core intuition behind the maximum principle.

### 3. Python Visualization

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-1, 1, 200)
y = np.linspace(-1, 1, 200)
X, Y = np.meshgrid(x, y)
U = X**2 - Y**2

plt.contour(X, Y, U, levels=20)
plt.scatter([0], [0], color="red", label="u(0,0)=0 equals local average")
plt.axis("equal")
plt.legend()
plt.title("Contour lines of a harmonic function")
plt.show()
```

### 4. Suggested Searches

- search: maximum principle harmonic function visualization
- search: mean value property Laplace equation animation
- search: harmonic function no interior maxima

### 5. Worked Example

If $$ u $$ is harmonic on a bounded domain and $$ u=0 $$ on the entire boundary, then the maximum principle says both the maximum and minimum of $$ u $$ equal $$ 0 $$. Therefore
$$ u\equiv 0. $$
This gives a fast uniqueness proof without constructing the solution explicitly.

### 6. Difficulty Layering

**Undergraduate level.** Use the maximum principle for bounds and uniqueness.

**Graduate level.** Connect to Harnack inequalities, unique continuation, and weak maximum principles.

## Video tham khảo

- xem trước: [Harmonic functions: Mean value theorem](https://www.youtube.com/watch?v=p60dU_62KcQ) — Dr Chris Tisdell, English. Chris Tisdell proves the mean-value property of a harmonic function.
- [Properties of harmonic functions part 2: the mean value property](https://www.youtube.com/watch?v=_bC91Xqirgs) — William Nesse, English. The mean-value property stated and used.
- [Qualitative Properties of Laplace's Equation - Partial Differential Equations &#124; Lecture 12](https://www.youtube.com/watch?v=Mi25YqpsxlM) — Jason Bramburger, English. Jason Bramburger on qualitative properties of Laplace's equation, including the maximum principle.

## References

- Evans, Chapter 2.
