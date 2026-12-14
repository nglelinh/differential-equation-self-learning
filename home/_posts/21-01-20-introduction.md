---
layout: post
title: introduction
order: 1
chapter: home
---

# Phương trình Vi phân: Từ Định luật Tự nhiên Cục bộ đến Phổ Toán tử và Học Máy Khoa học

Tự nhiên hiếm khi ban sẵn cho con người công thức tường minh của quỹ đạo thiên thể, dòng điện trong mạch hay phân bố nhiệt độ trong động cơ. Thay vào đó, mọi định luật nền tảng của vật lý, hóa học, sinh học dịch tễ và tài chính đều được phát biểu dưới dạng **mối quan hệ giữa một đại lượng và tốc độ biến thiên tức thời của chính nó**: gia tốc tỷ lệ với hợp lực ($$m x'' = F$$), tốc độ nguội tỷ lệ với chênh lệch nhiệt độ ($$T' = -k(T - T_{\text{mt}})$$), hay mật độ nhiệt thay đổi theo độ cong không gian của trường nhiệt ($$u_t = \alpha \Delta u$$).

**Phương trình Vi phân** — bao gồm *Phương trình vi phân thường (ODE)* và *Phương trình đạo hàm riêng (PDE)* — là cỗ máy toán học tái dựng toàn bộ hành vi quá khứ, tương lai và cấu trúc không gian từ những quy luật cục bộ ấy. Khóa học này đi một hành trình toàn diện hiếm có qua **16 chương (193 bài giảng tiếng Việt và 187 bài tiếng Anh)**: khởi đầu từ những phương trình cấp một giải tay trực quan, tiến thẳng lên lý thuyết phổ Sturm–Liouville, giải tích hàm hiện đại (không gian $$L^p$$, đạo hàm yếu, không gian Sobolev $$H^k$$), phương pháp phần tử hữu hạn (FEM), toán tử giả vi phân và **Học máy Khoa học (SciML)** đương đại.

<div class="content-box insight-box textbook-block" markdown="1">

**Tư tưởng hạt nhân xuyên suốt 16 chương.** Khi bước từ một chất điểm lên hệ nhiều bậc tự do và môi trường liên tục vô hạn chiều, bài toán tiến hóa vi phân tuyến tính $$\partial_t u = \mathcal{L}u$$ được giải mã trọn vẹn nhờ **nguyên lý chồng chập và phân tích phổ của toán tử vi phân**:

$$\frac{\partial u}{\partial t} = \mathcal{L}u \quad \Longleftrightarrow \quad u(x, t) = \sum_{n=1}^{\infty} c_n e^{\lambda_n t}\,\phi_n(x)$$

*Hiểu trực quan:* Dù dao động của màng trống, xung nhiệt lan trong thanh kim loại hay sóng điện từ có hình thù ban đầu gồ ghề đến đâu, toán tử $$\mathcal{L}$$ luôn cho phép tách trạng thái phức tạp đó thành tổng các **"âm cơ bản" độc lập** (hàm riêng trực giao $$\phi_n$$). Mỗi âm cơ bản chỉ việc co giãn êm ả theo nhịp mũ $$e^{\lambda_n t}$$ của riêng nó — sợi chỉ đỏ nối liền hàm mũ ma trận $$e^{At}$$, chuỗi Fourier, hàm Green, không gian Sobolev cho tới kiến trúc *Fourier Neural Operator (FNO)* ngày nay.

</div>

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_concept.svg" alt="Trường hướng mặt phẳng pha ODE với chu trình giới hạn và sự làm trơn phổ Fourier của PDE truyền nhiệt" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Hai gương mặt phần chính của Phương trình vi phân: (Trái) Trong hệ ODE phi tuyến, trường vector cục bộ dẫn dắt các quỹ đạo trên mặt phẳng pha xoắn hội tụ về một chu trình giới hạn bền vững; (Phải) Trong PDE truyền nhiệt $\partial_t u = \alpha\,\partial_{xx}u$, các thành phần tần số cao $e^{-\alpha n^2 t}\sin(nx)$ tắt rất nhanh, tự động làm trơn mọi góc nhọn ban đầu.
  </figcaption>
</figure>

## Bốn tầng kiến thức của khóa học

Toàn bộ chương trình được chia thành bốn tầng kiến trúc tăng dần về chiều sâu toán học và sức mạnh mô hình hóa:

1. **Tầng I · Chương 00–04 — ODE Cổ điển, Biến đổi Laplace và Hệ Tuyến tính (63 bài VI):** Ôn tập nền tảng giải tích thực/phức/metric, giải tích định tính trên trường hướng, phương trình cấp một và cấp cao, dao động cộng hưởng mạch RLC, phép biến đổi Laplace cho tín hiệu gián đoạn/xung Dirac và hệ $$\mathbf{x}' = A\mathbf{x}$$ qua ma trận mũ $$e^{At}$$.
2. **Tầng II · Chương 05–08 — Động lực Phi tuyến, Nghiệm Chuỗi và Phổ Trực giao (45 bài VI):** Quỹ đạo không gian pha, điểm yên ngựa, chu trình giới hạn, hàm năng lượng ổn định Lyapunov, phương pháp chuỗi Frobenius (hàm Bessel, Legendre), bài toán biên **Sturm–Liouville** và khai triển chuỗi Fourier trực giao.
3. **Tầng III · Chương 09–12 — Ba Phương trình PDE Kinh điển và Giải tích Hàm (47 bài VI):** Ba phần chính của vật lý toán — *Truyền nhiệt* (parabolic), *Truyền sóng* (hyperbolic) và *Laplace/Poisson* (elliptic) — trước khi nâng lên ngôn ngữ hiện đại của không gian $$L^p$$, đạo hàm yếu phân bố, **không gian Sobolev $$H^k$$** và định lý Lax–Milgram.
4. **Tầng IV · Chương 13–15 — Giải tích Số, Toán tử Giả vi phân và Giải tích Vi địa phương (38 bài VI):** Sai phân hữu hạn, điều kiện ổn định Courant–Friedrichs–Lewy (CFL), phương pháp phần tử hữu hạn (FEM), ký hiệu toán tử giả vi phân và tập mặt đầu sóng (*wavefront sets*) theo trường phái Hörmander.

## Điểm nhấn học liệu: Nền tảng kinh điển gặp Khoa học Tính toán hiện đại

- **49 Minh hoạ tương tác & 193 video ngắn:** Thay đổi trực tiếp hệ số cản, tần số cưỡng bức, điều kiện đầu trên trình duyệt để quan sát hiện tượng cộng hưởng, rẽ nhánh mặt phẳng pha, sóng dừng và sự khuếch tán Fourier.
- **Bộ ba bài tổng kết đặc sắc ở cuối mỗi chương:** Ngoài chuỗi bài lý thuyết – chứng minh – ví dụ tính tay chuẩn mực, mỗi chương đều khép lại bằng *(1) Thư viện Minh hoạ tương tác*, *(2) Lịch sử tư tưởng toán học* (từ Newton, Euler, Laplace, Fourier đến Sobolev,Lax, Hörmander) và *(3) Ứng dụng Học máy Khoa học hiện đại* (Neural ODE, Hamiltonian Neural Networks, PINNs, Fourier/Laplace Neural Operators và mô hình sinh Score-based Diffusion).

## Điều kiện đầu vào và lộ trình học cá nhân hóa

**Kiến thức cần biết trước:** Nắm vững Giải tích 1–2 (đạo hàm, tích phân, chuỗi, đạo hàm riêng) và Đại số tuyến tính cơ bản (ma trận, định thức, trị riêng). [Chương 00]({{ site.baseurl }}/contents/vi/chapter00/) (14 bài) đã hệ thống hóa đầy đủ từ hội tụ đều, không gian metric, số phức đến giải tích vector để người tự học bù đắp ngay những chỗ hổng.

| Đối tượng người học | Lộ trình đề xuất | Trọng tâm chính cần nắm vững |
|---|---|---|
| **Sinh viên Kỹ thuật, Vật lý & Khoa học ứng dụng** | Chương 01–04 $$\rightarrow$$ Chương 08–11 $$\rightarrow$$ Chương 13 (phần ODE/FDM) | ODE tuyến tính, Biến đổi Laplace, hệ $$e^{At}$$, chuỗi Fourier, ba phương trình Nhiệt – Sóng – Laplace và phương pháp sai phân số |
| **Người làm AI Khoa học (SciML) & Mô phỏng Số** | Chương 01, 04–05 $$\rightarrow$$ Chương 08–11 $$\rightarrow$$ Chương 12–13 + chuỗi bài *Modern Applications* | Mặt phẳng pha, ổn định Lyapunov, phổ Fourier, nghiệm yếu FEM, Neural ODE, PINNs, Fourier Neural Operators và phương trình khuếch tán |
| **Sinh viên Toán & Nghiên cứu viên Giải tích PDE** | Học trọn vẹn Chương 00 $$\rightarrow$$ Chương 05–08 $$\rightarrow$$ Chương 09–15 | Định lý tồn tại duy nhất Picard–Lindelöf, phổ Sturm–Liouville, [Không gian $$L^p$$ & đạo hàm yếu]({{ site.baseurl }}/contents/vi/chapter12/12_02_Weak_Derivatives/), Sobolev $$H^k$$ và [Tập mặt đầu sóng]({{ site.baseurl }}/contents/vi/chapter15/15_01_Wave_Front_Sets/) |

## Vị trí trên Bản đồ Toán học và Kết nối Liên ngành

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_math_map.svg" alt="Bản đồ nhận thức Phương trình vi phân và giao lộ sang các ngành toán học khác" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Phương trình vi phân là nơi hội tụ của Giải tích, Đại số tuyến tính, Hình học và Giải tích hàm, đồng thời tỏa nhánh sang Hệ động lực, Giải tích điều hòa, Điều khiển tối ưu và Giải tích ngẫu nhiên.
  </figcaption>
</figure>

### Mở rộng sang các ngành Toán học hiện đại
- **Lý thuyết hệ động lực, Hỗn loạn và Lý thuyết Ergodic (*Dynamical Systems & Chaos*):** Khi hệ ODE phi tuyến (như bài toán ba vật thể hay hệ khí quyển Lorenz) không thể giải bằng công thức sơ cấp, tư duy định tính của Chương 05 mở ra ngành nghiên cứu phân nhánh (*bifurcation*), số mũ Lyapunov, lực hút lạ và hành vi thống kê dài hạn trên không gian pha.
- **Giải tích điều hòa và Lý thuyết phân bố (*Harmonic Analysis & Distribution Theory*):** Từ chuỗi Fourier và biến đổi tích phân ở Chương 03, 08, 14 phát triển thành lý thuyết phân bố Schwartz $$\mathcal{D}'(\Omega)$$, phép nhân tử Fourier, tích phân kỳ dị Calderón–Zygmund và wavelets để xử lý sóng xung kích và tín hiệu không trơn.
- **Giải tích hình học (*Geometric Analysis*):** Đưa phương trình đạo hàm riêng phi tuyến lên các đa tạp cong — tiêu biểu là *phương trình mặt cực tiểu*, *phương trình trường Einstein* và đặc biệt là *dòng Ricci* ($$\partial_t g = -2\operatorname{Ric}$$) giúp Grigori Perelman chứng minh Giả thuyết Poincaré của Tô-pô học.
- **Giải tích ngẫu nhiên (*Stochastic Calculus & SDEs*):** Khi bổ sung nhiễu chuyển động Brown vào ODE ($$dX_t = b(X_t)\,dt + \sigma(X_t)\,dW_t$$), bổ đề Itô và công thức Feynman–Kac nối trực tiếp phương trình vi phân ngẫu nhiên với PDE truyền nhiệt/Fokker–Planck — nền tảng của toán tài chính (Black–Scholes) và mô hình AI sinh ảnh Diffusion.
- **Phép tính biến phân và Lý thuyết điều khiển tối ưu (*Optimal Control*):** Nối bài toán biên ODE/PDE với nguyên lý cực đại Pontryagin và phương trình Hamilton–Jacobi–Bellman trong điều khiển tên lửa, robot và học tăng cường liên tục.

### Liên thông trực tiếp trong hệ sinh thái khóa học
- **[Giải tích 1 và 2](https://nglelinh.github.io/calculus-self-learning/) & [Đại số tuyến tính](https://nglelinh.github.io/linear-algebra-self-learning/):** Hai phần chính đầu vào cung cấp vi tích phân nhiều biến, định lý Green/Gauss cho công thức tích phân năng lượng PDE và trị riêng/vector riêng cho hệ phương trình vi phân.
- **[Giải tích phức](https://nglelinh.github.io/complex-analysis-self-learning/):** Dùng thặng dư tích phân đường phức (công thức Bromwich) để tính biến đổi ngược Laplace, đồng thời dùng ánh xạ bảo giác giải nghiệm điều hòa của phương trình Laplace phẳng $$\Delta u = 0$$.
- **[Hình học vi phân](https://nglelinh.github.io/differential-geometry-self-learning/):** Đường trắc địa trên mặt cong chính là nghiệm của hệ ODE phi tuyến cấp hai với ký hiệu Christoffel, còn toán tử Laplace–Beltrami tổng quát hóa $$\Delta u$$ lên đa tạp Riemann.
- **[Tối ưu hóa trong Khoa học Dữ liệu](https://nglelinh.github.io/optimization-for-data-science-self-learning/):** Nhìn từ thời gian liên tục, thuật toán Gradient Descent chính là phép rời rạc hóa Euler của dòng gradient $$\dot{x} = -\nabla f(x)$$, còn tăng tốc Nesterov tương ứng với phương trình vi phân dao động tắt dần cấp hai.

---

*English Overview: **Differential Equations Self-Learning** spans an unusually rich **16-chapter curriculum (193 Vietnamese and 187 English lessons)** with **49 interactive simulations** and **193 short videos**. It bridges classical ODEs, Laplace transforms, nonlinear phase-plane stability, Sturm–Liouville theory, and the canonical Heat/Wave/Laplace PDEs with modern functional analysis ($$L^p$$ and Sobolev spaces $$H^k$$), finite element methods, pseudo-differential operators, and Scientific Machine Learning (Neural ODEs, PINNs, Fourier Neural Operators). Switch to English via the top bar or start at [Chapter 00 (EN)]({{ site.baseurl }}/contents/en/chapter00/).*
