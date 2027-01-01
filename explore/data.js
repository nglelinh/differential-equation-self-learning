window.EXPLORE_CHAPTERS = {
  "01": {
    "vi": "ODE bậc 1 & Bậc 2",
    "en": "1st- & 2nd-Order ODEs"
  },
  "02": {
    "vi": "Hệ tuyến tính & Mặt phẳng pha",
    "en": "Linear Systems & Phase Plane"
  },
  "03": {
    "vi": "Laplace, Fourier & PDE",
    "en": "Laplace, Fourier & PDEs"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "ode-1-2",
      "phase-plane",
      "laplace-pde"
    ],
    "rel": [],
    "chapters": [
      "01",
      "02",
      "03"
    ],
    "title": {
      "vi": "Bản đồ Phương trình vi phân (ODE & PDE)",
      "en": "Differential Equations Concept Map"
    },
    "lead": {
      "vi": "Đi từ trường độ dốc bậc 1 qua dao động điều hòa, mặt phẳng pha trị riêng đến biến đổi Laplace và PDE.",
      "en": "From 1st-order slope fields and oscillators through phase planes to Laplace transforms and PDEs."
    },
    "what": {
      "vi": "Phương trình vi phân mô tả quy luật biến thiên của mọi hệ tự nhiên: cơ học, mạch điện, sinh học và tài chính.",
      "en": "Differential equations govern change across mechanics, circuits, biology, and physics."
    },
    "how": {
      "vi": "Hệ tuyến tính có nghiệm dạng mũ ma trận: $$\\mathbf{x}' = A\\mathbf{x} \\implies \\mathbf{x}(t) = e^{At}\\mathbf{x}_0$$",
      "en": "Linear systems evolve via matrix exponentials: $$\\mathbf{x}' = A\\mathbf{x} \\implies \\mathbf{x}(t) = e^{At}\\mathbf{x}_0$$"
    },
    "why": {
      "vi": "Biến bài toán động lực học phức tạp thành ngôn ngữ đại số tuyến tính và phân tích phổ.",
      "en": "Turns dynamical evolution into eigenanalysis and frequency-domain algebra."
    },
    "specs": [
      [
        {
          "vi": "ODE bậc 2",
          "en": "2nd-order"
        },
        "$my'' + cy' + ky = f(t)$"
      ],
      [
        {
          "vi": "Hệ tuyến tính",
          "en": "Systems"
        },
        "Phân loại điểm cân bằng qua $(\\mathrm{tr}\\,A, \\det A)$"
      ],
      [
        {
          "vi": "PDE kinh điển",
          "en": "Classic PDEs"
        },
        "Nhiệt, Sóng, Laplace"
      ]
    ],
    "fact": {
      "vi": "Mở ↗ Interactive Labs để khám phá studio mô phỏng mặt phẳng pha và Lorenz attractor.",
      "en": "Open ↗ Interactive Labs for slope-field, phase-plane, and Lorenz attractor tools."
    }
  },
  "ode-1-2": {
    "id": "ode-1-2",
    "level": 2,
    "parent": "overview",
    "scene": "ode-1-2",
    "children": [],
    "rel": [
      "phase-plane",
      "laplace-pde"
    ],
    "chapters": [
      "01"
    ],
    "title": {
      "vi": "ODE bậc 1 & Dao động bậc 2",
      "en": "1st-Order & Oscillators"
    },
    "lead": {
      "vi": "Nghiệm của ODE tuyến tính hệ số hằng được đọc trực tiếp từ nghiệm phương trình đặc trưng.",
      "en": "Constant-coefficient linear ODE solutions come straight from characteristic roots."
    },
    "what": {
      "vi": "Bao gồm phân ly biến số, thừa số tích phân, dao động điều hòa và nghiệm riêng biến thiên hằng số.",
      "en": "Covers separable ODEs, integrating factors, harmonic oscillators, and resonance."
    },
    "how": {
      "vi": "Dao động cơ học chuẩn: $$my'' + cy' + ky = F_0 \\cos(\\omega t)$$",
      "en": "Forced damped oscillator: $$my'' + cy' + ky = F_0 \\cos(\\omega t)$$"
    },
    "why": {
      "vi": "Mô hình hóa lò xo giảm chấn, mạch RLC và hệ điều khiển PID.",
      "en": "Models suspensions, RLC circuits, and PID control loops."
    },
    "specs": [
      [
        {
          "vi": "Quá tắt dần",
          "en": "Overdamped"
        },
        "$\\Delta > 0$ (2 nghiệm thực)"
      ],
      [
        {
          "vi": "Dao động",
          "en": "Underdamped"
        },
        "$\\Delta < 0$ (nghiệm phức)"
      ]
    ],
    "fact": {
      "vi": "Khi tần số kích thích trùng tần số riêng $\\omega = \\omega_0$ không ma sát, biên độ tăng tuyến tính theo $t$.",
      "en": "At undamped resonance $\\omega = \\omega_0$, amplitude grows linearly in $t$."
    }
  },
  "phase-plane": {
    "id": "phase-plane",
    "level": 2,
    "parent": "overview",
    "scene": "phase-plane",
    "children": [],
    "rel": [
      "ode-1-2",
      "laplace-pde"
    ],
    "chapters": [
      "02"
    ],
    "title": {
      "vi": "Hệ tuyến tính & Mặt phẳng pha",
      "en": "Linear Systems & Phase Plane"
    },
    "lead": {
      "vi": "Toàn bộ hình thái quỹ đạo 2D nằm gọn trên biểu đồ vết–định thức $(\\mathrm{tr}\\,A, \\det A)$.",
      "en": "Every 2D linear phase portrait maps onto the trace–determinant plane."
    },
    "what": {
      "vi": "Liên kết nghiệm hệ phương trình vi phân với trị riêng của ma trận $A$ và tuyến tính hóa quanh điểm cân bằng phi tuyến.",
      "en": "Links phase trajectories to eigenvalues of $A$ and nonlinear Jacobian linearization."
    },
    "how": {
      "vi": "Nghiệm tổng quát hệ chéo hóa: $$\\mathbf{x}(t) = c_1 e^{\\lambda_1 t}\\mathbf{v}_1 + c_2 e^{\\lambda_2 t}\\mathbf{v}_2$$",
      "en": "General diagonalizable solution: $$\\mathbf{x}(t) = c_1 e^{\\lambda_1 t}\\mathbf{v}_1 + c_2 e^{\\lambda_2 t}\\mathbf{v}_2$$"
    },
    "why": {
      "vi": "Phân tích ổn định quỹ đạo vệ tinh, hệ sinh thái Lotka–Volterra và mạch điều khiển.",
      "en": "Analyzes stability in aerospace, ecology (Lotka–Volterra), and control."
    },
    "specs": [
      [
        {
          "vi": "Hố ổn định",
          "en": "Stable sink"
        },
        "$\\mathrm{tr}\\,A < 0,\\ \\det A > 0$"
      ],
      [
        {
          "vi": "Yên ngựa",
          "en": "Saddle"
        },
        "$\\det A < 0$"
      ]
    ],
    "fact": {
      "vi": "Mọi hệ phi tuyến gần điểm cân bằng hyperbol đều hành xử giống hệ tuyến tính hóa Jacobian $J(x^*)$.",
      "en": "Near hyperbolic equilibria, nonlinear systems match their Jacobian linearization."
    }
  },
  "laplace-pde": {
    "id": "laplace-pde",
    "level": 2,
    "parent": "overview",
    "scene": "laplace-pde",
    "children": [],
    "rel": [
      "ode-1-2",
      "phase-plane"
    ],
    "chapters": [
      "03"
    ],
    "title": {
      "vi": "Laplace, Fourier & PDE",
      "en": "Laplace, Fourier & PDEs"
    },
    "lead": {
      "vi": "Biến đổi Laplace chuyển phép vi phân khó thành phép chia đa thức đại số trong miền $s$.",
      "en": "Laplace transforms turn calculus into algebraic division in the complex $s$-domain."
    },
    "what": {
      "vi": "Giải mạch điện có hàm bước/xung Dirac và phân tích phương trình nhiệt, sóng bằng chuỗi Fourier.",
      "en": "Solves step/impulse forcing and separates heat/wave PDEs into Fourier modes."
    },
    "how": {
      "vi": "Biến đổi Laplace: $$\\mathcal{L}\\{f\\}(s) = \\int_0^\\infty e^{-st} f(t)\\, dt$$",
      "en": "Laplace transform: $$\\mathcal{L}\\{f\\}(s) = \\int_0^\\infty e^{-st} f(t)\\, dt$$"
    },
    "why": {
      "vi": "Cầu nối trực tiếp giữa toán giải tích và lý thuyết điều khiển tự động / xử lý tín hiệu.",
      "en": "Bridges differential equations directly to control theory and DSP."
    },
    "specs": [
      [
        {
          "vi": "Phương trình nhiệt",
          "en": "Heat"
        },
        "$u_t = \\alpha u_{xx}$ (tắt dần theo $e^{-\\alpha n^2 t}$)"
      ],
      [
        {
          "vi": "Phương trình sóng",
          "en": "Wave"
        },
        "$u_{tt} = c^2 u_{xx}$ (bảo toàn năng lượng)"
      ]
    ],
    "fact": {
      "vi": "Các mode tần số cao trong phương trình nhiệt tắt nhanh hơn rất nhiều so với tần số thấp ($e^{-n^2 t}$).",
      "en": "High-frequency heat modes decay exponentially faster ($e^{-n^2 t}$) than low modes."
    }
  }
};
