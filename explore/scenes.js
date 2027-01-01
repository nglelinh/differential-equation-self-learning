window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Differential Equations \u2014 Dynamics & Transforms" : "Ph\u01b0\u01a1ng tr\u00ecnh vi ph\u00e2n \u2014 \u0110\u1ed9ng l\u1ef1c h\u1ecdc & Bi\u1ebfn \u0111\u1ed5i", L === "en" ? "Click each pillar (\u2197) to inspect phase planes and transforms" : "B\u1ea5m t\u1eebng tr\u1ee5 c\u1ed9t (\u2197) \u0111\u1ec3 kh\u00e1m ph\u00e1 m\u1eb7t ph\u1eb3ng pha & bi\u1ebfn \u0111\u1ed5i t\u00edch ph\u00e2n");
    const c1 = K.card(svg, 42, 102, 274, 466, {
      accent: "#10b981",
      badge: L === "en" ? "PILLAR 1 \u00b7 BASICS" : "TR\u1ee4 C\u1ed8T 1 \u00b7 C\u01a0 B\u1ea2N",
      title: L === "en" ? "1st-Order & Oscillators" : "ODE b\u1eadc 1 & Dao \u0111\u1ed9ng b\u1eadc 2",
      sub: "Separable \u00b7 Integrating Factor",
      formula: "y'' + 2\u03b6\u03c9\u2080y' + \u03c9\u2080\u00b2y = f(t)",
      targetId: "ode-1-2", go: go
    });
    K.block(svg, "ode-phase-plane", 66, 212, 104, 92, { label: "Slope Field", targetId: "ode-1-2", go: go });
    K.block(svg, "fourier-wave", 188, 212, 104, 92, { label: "Harmonic", targetId: "ode-1-2", go: go });
    K.block(svg, "derivative-tangent", 94, 344, 170, 108, { label: "Tangent", targetId: "ode-1-2", go: go });
    K.mathPill(svg, 179, 498, 224, "\u03b6 < 1 underdamped oscillation", { accent: "#10b981" });
    const c2 = K.card(svg, 343, 102, 274, 466, {
      accent: "#2563eb",
      badge: L === "en" ? "PILLAR 2 \u00b7 SYSTEMS" : "TR\u1ee4 C\u1ed8T 2 \u00b7 H\u1ec6 ODE",
      title: L === "en" ? "Linear Systems & Phase Plane" : "H\u1ec7 tuy\u1ebfn t\u00ednh & M\u1eb7t ph\u1eb3ng pha",
      sub: "Trace-Det \u00b7 Stability \u00b7 Eigen",
      formula: "x' = Ax, \u03bb\u00b2 - tr(A)\u03bb + det(A) = 0",
      targetId: "phase-plane", go: go
    });
    K.block(svg, "eigen-transform", 367, 212, 104, 92, { label: "Eigen Axes", targetId: "phase-plane", go: go });
    K.block(svg, "vector-field", 489, 212, 104, 92, { label: "Vector Field", targetId: "phase-plane", go: go });
    K.block(svg, "ode-phase-plane", 395, 344, 170, 108, { label: "Portraits", targetId: "phase-plane", go: go });
    K.mathPill(svg, 480, 498, 224, "Re(\u03bb\u1d62) < 0 \u21d2 asymptotically stable", { accent: "#2563eb" });
    const c3 = K.card(svg, 644, 102, 274, 466, {
      accent: "#7c3aed",
      badge: L === "en" ? "PILLAR 3 \u00b7 TRANSFORMS" : "TR\u1ee4 C\u1ed8T 3 \u00b7 BI\u1ebeN \u0110\u1ed4I",
      title: L === "en" ? "Laplace, Fourier & PDEs" : "Laplace, Fourier & PDE",
      sub: "s-domain \u00b7 Heat \u00b7 Wave",
      formula: "u_t = \u03b1 u_{xx}",
      targetId: "laplace-pde", go: go
    });
    K.block(svg, "pde-heat-wave", 668, 212, 104, 92, { label: "Heat / Wave", targetId: "laplace-pde", go: go });
    K.block(svg, "fourier-wave", 790, 212, 104, 92, { label: "Fourier Modes", targetId: "laplace-pde", go: go });
    K.block(svg, "complex-plane", 696, 344, 170, 108, { label: "s-Plane", targetId: "laplace-pde", go: go });
    K.mathPill(svg, 781, 498, 224, "L{y'} = sY(s) - y(0)", { accent: "#7c3aed" });
    K.connector(svg, [[316, 330], [343, 330]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[617, 330], [644, 330]], { arrow: true, flow: true, color: "#2563eb" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "ODE bậc 1 & 2",
                  "en": "1st/2nd Order"
            },
            "desc": {
                  "vi": "Giải nghiệm riêng từ trường hướng và dao động cộng hưởng.",
                  "en": "Traces trajectories from slope fields and resonant oscillators."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Mặt phẳng pha",
                  "en": "Phase Plane"
            },
            "desc": {
                  "vi": "Trị riêng của $A$ quyết định nguồn, hố, yên ngựa hay xoáy ốc.",
                  "en": "Eigenvalues of $A$ classify sources, sinks, saddles, and spirals."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Laplace & PDE",
                  "en": "Laplace & PDE"
            },
            "desc": {
                  "vi": "Biến đạo hàm thành phép nhân đại số $sY(s)$ và tách biến Fourier.",
                  "en": "Turns derivatives into algebraic $sY(s)$ and Fourier modes."
            }
      }
];
    const groups = [c1, c2, c3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["ode-1-2"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "1st-Order & Oscillators" : "ODE b\u1eadc 1 & Dao \u0111\u1ed9ng b\u1eadc 2", L === "en" ? "From slope fields to damped oscillation and resonance" : "T\u1eeb tr\u01b0\u1eddng \u0111\u1ed9 d\u1ed1c \u0111\u1ebfn dao \u0111\u1ed9ng t\u1eaft d\u1ea7n & c\u1ed9ng h\u01b0\u1edfng");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Slope Field" : "Tr\u01b0\u1eddng \u0111\u1ed9 d\u1ed1c",
      sub: "H\u00ecnh h\u1ecdc nghi\u1ec7m",
      formula: "y' = f(x, y)"
    });
    K.block(svg, "ode-phase-plane", 102, 256, 140, 118, { label: "Slopes" });
    K.mathPill(svg, 172, 428, 208, "IVP uniqueness", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Char. Equation" : "Ph\u01b0\u01a1ng tr\u00ecnh \u0111\u1eb7c tr\u01b0ng",
      sub: "Nghi\u1ec7m th\u1ef1c / ph\u1ee9c",
      formula: "ar\u00b2 + br + c = 0"
    });
    K.block(svg, "derivative-tangent", 410, 256, 140, 118, { label: "Roots" });
    K.mathPill(svg, 480, 428, 208, "e^{rt} basis", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Resonance" : "C\u1ed9ng h\u01b0\u1edfng",
      sub: "\u0110\u00e1p \u1ee9ng c\u01b0\u1ee1ng b\u1ee9c",
      formula: "\u03c9 \u2248 \u03c9\u2080"
    });
    K.block(svg, "fourier-wave", 718, 256, 140, 118, { label: "Oscillation" });
    K.mathPill(svg, 788, 428, 208, "RLC / Spring", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Characteristic eq: r\u00b2 + br + c = 0", { accent: "#10b981" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Trường hướng",
                  "en": "Slope Field"
            },
            "desc": {
                  "vi": "Nhìn ngay xu hướng nghiệm mà chưa cần giải tích.",
                  "en": "Reads solution behavior directly without solving."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Đặc trưng",
                  "en": "Characteristic"
            },
            "desc": {
                  "vi": "Nghiệm phức sinh dao động sin/cos nhân hàm mũ tắt dần.",
                  "en": "Complex roots produce exponentially modulated sinusoids."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Cộng hưởng",
                  "en": "Resonance"
            },
            "desc": {
                  "vi": "Hiện tượng khuếch đại biên độ mạnh khi đồng pha tần số riêng.",
                  "en": "Strong amplitude amplification at the natural frequency."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["phase-plane"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Linear Systems & Phase Plane" : "H\u1ec7 tuy\u1ebfn t\u00ednh & M\u1eb7t ph\u1eb3ng pha", L === "en" ? "Classifying equilibria and stability via trace and determinant" : "Ph\u00e2n lo\u1ea1i \u0111i\u1ec3m c\u00e2n b\u1eb1ng v\u00e0 \u0111\u1ed9 \u1ed5n \u0111\u1ecbnh b\u1eb1ng v\u1ebft & \u0111\u1ecbnh th\u1ee9c");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Vector Field" : "Tr\u01b0\u1eddng vector",
      sub: "Qu\u1ef9 \u0111\u1ea1o pha",
      formula: "(x', y') = F(x,y)"
    });
    K.block(svg, "vector-field", 102, 256, 140, 118, { label: "Flow" });
    K.mathPill(svg, 172, 428, 208, "No crossings", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Eigenanalysis" : "Tr\u1ecb ri\u00eang & Tr\u1ee5c",
      sub: "H\u01b0\u1edbng b\u1ea5t bi\u1ebfn",
      formula: "Av = \u03bbv"
    });
    K.block(svg, "eigen-transform", 410, 256, 140, 118, { label: "Eigen" });
    K.mathPill(svg, 480, 428, 208, "Trace\u2013Det plane", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Stability" : "Ph\u00e2n lo\u1ea1i \u1ed5n \u0111\u1ecbnh",
      sub: "Sink / Source / Saddle",
      formula: "Re(\u03bb) < 0"
    });
    K.block(svg, "ode-phase-plane", 718, 256, 140, 118, { label: "Portrait" });
    K.mathPill(svg, 788, 428, 208, "Jacobian linearize", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "det(A) < 0 \u21d2 saddle point (unstable)", { accent: "#2563eb" });
    const steps = [
      {
            "ch": "02",
            "title": {
                  "vi": "Trường pha",
                  "en": "Phase Flow"
            },
            "desc": {
                  "vi": "Mỗi điểm trong mặt phẳng pha chỉ duy nhất một quỹ đạo đi qua.",
                  "en": "Uniqueness prevents distinct trajectories from crossing."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Trị riêng",
                  "en": "Eigenvalues"
            },
            "desc": {
                  "vi": "Dấu phần thực quyết định quỹ đạo hút vào hay văng ra xa.",
                  "en": "Signs of $\\mathrm{Re}(\\lambda)$ determine attraction vs repulsion."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Ổn định",
                  "en": "Stability"
            },
            "desc": {
                  "vi": "Biểu đồ vết–định thức tóm gọn toàn bộ phân loại điểm cân bằng.",
                  "en": "Trace–det plane summarizes all 2D equilibrium types."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["laplace-pde"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Laplace, Fourier & PDEs" : "Laplace, Fourier & PDE", L === "en" ? "Laplace transforms for impulse IVPs and PDE separation of variables" : "Bi\u1ebfn \u0111\u1ed5i Laplace gi\u1ea3i IVP c\u00f3 xung l\u1ef1c v\u00e0 t\u00e1ch bi\u1ebfn PDE");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Laplace s-Domain" : "Mi\u1ec1n Laplace s",
      sub: "Chuy\u1ec3n \u0111\u1ea1o h\u00e0m \u2192 s",
      formula: "Y(s) = H(s)F(s)"
    });
    K.block(svg, "complex-plane", 102, 256, 140, 118, { label: "s-Plane" });
    K.mathPill(svg, 172, 428, 208, "Transfer func H(s)", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Fourier Modes" : "T\u00e1ch bi\u1ebfn Fourier",
      sub: "Ch\u1ed3ng ch\u1ea5t s\u00f3ng",
      formula: "\u2211 b\u2099 sin(n\u03c0x/L)"
    });
    K.block(svg, "fourier-wave", 410, 256, 140, 118, { label: "Modes" });
    K.mathPill(svg, 480, 428, 208, "Eigenfunctions", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Heat / Wave PDE" : "Ph\u01b0\u01a1ng tr\u00ecnh PDE",
      sub: "Truy\u1ec1n nhi\u1ec7t & S\u00f3ng",
      formula: "u_t = \u03b1 u_{xx}"
    });
    K.block(svg, "pde-heat-wave", 718, 256, 140, 118, { label: "PDE" });
    K.mathPill(svg, 788, 428, 208, "Boundary values", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Wave: u_tt = c\u00b2 u_xx  (eigenmodes sin(n\u03c0x/L))", { accent: "#7c3aed" });
    const steps = [
      {
            "ch": "03",
            "title": {
                  "vi": "Laplace",
                  "en": "Laplace"
            },
            "desc": {
                  "vi": "Giải gọn hàm gián đoạn (Heaviside) và xung lực Dirac.",
                  "en": "Handles step (Heaviside) and Dirac impulse forcing effortlessly."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Fourier",
                  "en": "Fourier"
            },
            "desc": {
                  "vi": "Chiếu điều kiện đầu lên cơ sở dao động riêng trực giao.",
                  "en": "Expands initial profiles onto orthogonal spatial eigenmodes."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "PDE",
                  "en": "PDEs"
            },
            "desc": {
                  "vi": "Mỗi mode tiến hóa độc lập rồi cộng chồng lại thành nghiệm tổng.",
                  "en": "Evolves each mode independently and superposes the full solution."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.CourseExplorer.init({
    storageKey: "ode-explore-lang",
    brand: { vi: "Kh\u00e1m ph\u00e1 Ph\u01b0\u01a1ng tr\u00ecnh vi ph\u00e2n", en: "ODE / PDE Explorer" },
    docTitle: { vi: "Kh\u00e1m ph\u00e1 Ph\u01b0\u01a1ng tr\u00ecnh vi ph\u00e2n \u2014 Interactive Explorer", en: "Differential Equations Explorer \u2014 Interactive Concept Map" },
    rootId: "overview"
  });
})();
