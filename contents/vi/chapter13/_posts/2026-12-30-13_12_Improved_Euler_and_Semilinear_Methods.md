---
layout: post
title: "13-12 Phương pháp Euler Cải tiến (Heun), Điểm giữa và Phương pháp Bán tuyến tính"
chapter: '13'
order: 12
owner: Course Team
lang: vi
categories:
- chapter13
lesson_type: required
---

Phương pháp Euler cơ bản có sai số chặt cụt toàn cục bậc nhất $$O(h)$$: muốn tăng độ chính xác lên $$100$$ lần, bạn phải chia nhỏ bước nhảy đi $$100$$ lần, vừa tốn chi phí tính $$f(x, y)$$ vừa tích tụ sai số làm tròn. Bằng cách tận dụng **trung bình hai hệ số góc** (phương pháp **Euler cải tiến / Heun**) hoặc lấy hệ số góc tại **điểm giữa**, ta nhảy vọt lên bậc hội tụ $$O(h^2)$$ chỉ với $$2$$ lần đánh giá $$f$$ mỗi bước. Đặc biệt, William F. Trench (Mục 3.2) giới thiệu thêm **phương pháp bán tuyến tính** (*semilinear method*) tách phần tuyến tính giải chính xác để giảm sai số gấp hàng chục lần cho các bài toán suy giảm nhanh.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

1. Trình bày ý tưởng hình học và công thức thuật toán của **phương pháp Euler cải tiến (Heun)** và **phương pháp Điểm giữa (Midpoint)** cho bài toán giá trị ban đầu $$y' = f(x, y), y(x_0) = y_0$$.
2. So sánh hiệu quả tính toán giữa Euler ($$O(h)$$) và Euler cải tiến / Điểm giữa ($$O(h^2)$$) với cùng tổng số lần đánh giá hàm $$f$$.
3. Thiết lập và áp dụng **phương pháp bán tuyến tính** của Trench cho phương trình $$y' + p(x)y = g(x, y)$$ thông qua phép đổi biến $$y = u\,y_1$$.
4. Viết và kiểm chứng nhanh cài đặt Python cho cả ba phương pháp.

## 1. Phương pháp Euler Cải tiến (Heun) và Điểm giữa

Xét bài toán giá trị ban đầu trên đoạn $$[x_0, b]$$ với bước nhảy $$h = (b - x_0)/n$$ và lưới $$x_i = x_0 + i h$$:

$$y' = f(x, y), \qquad y(x_0) = y_0. \tag{1}$$

### Phương pháp Euler cải tiến (Heun — Dự báo–Hiệu chỉnh)

Thay vì chỉ dùng hệ số góc ở đầu trái $$k_{1i} = f(x_i, y_i)$$ như Euler, ta **dự báo** trước một điểm cuối bằng Euler ($$\tilde{y}_{i+1} = y_i + h k_{1i}$$), tính hệ số góc tại điểm dự báo đó, rồi lấy **trung bình cộng hai hệ số góc**:

$$k_{1i} = f(x_i, y_i), \qquad k_{2i} = f(x_i + h,\, y_i + h k_{1i}),$$

$$y_{i+1} = y_i + \frac{h}{2}(k_{1i} + k_{2i}). \tag{2}$$

Về mặt tích phân, nếu $$f(x, y) = f(x)$$ chỉ phụ thuộc $$x$$, công thức (2) trùng khớp hoàn toàn với **quy tắc hình thang** (*trapezoidal rule*).

### Phương pháp Điểm giữa (Midpoint Method)

Một cách tiếp cận bậc hai khác (cũng dùng đúng $$2$$ lần gọi hàm $$f$$ mỗi bước) là tiến nửa bước $$h/2$$ để ước lượng điểm giữa rồi dùng hệ số góc tại điểm giữa cho cả bước $$h$$:

$$k_{1i} = f(x_i, y_i), \qquad k_{2i} = f\!\left(x_i + \frac{h}{2},\, y_i + \frac{h}{2}k_{1i}\right),$$

$$y_{i+1} = y_i + h\,k_{2i}. \tag{3}$$

Cả phương pháp Euler cải tiến (2) và phương pháp Điểm giữa (3) đều thuộc họ **Runge–Kutta bậc 2 (RK2)**, có:
- **Sai số chặt cụt địa phương (LTE):** $$O(h^3)$$ (tỷ lệ với $$\lvert y''' \rvert$$).
- **Sai số chặt cụt toàn cục (GTE):** $$O(h^2)$$ — giảm bước $$h$$ đi một nửa sẽ làm sai số giảm đi **$$4$$ lần**!

### So sánh hiệu quả trên cùng số lần tính hàm $$f$$ (Trench, Bảng 3.2.1)

Áp dụng cho bài toán chuẩn $$y' = y, y(0) = 1$$ trên $$[0, 1]$$ để xấp xỉ hằng số $$e \approx 2{,}718281828$$:

| Số lần gọi $$f$$ | Euler ($$O(h)$$) | Euler cải tiến / Điểm giữa ($$O(h^2)$$) | Sai số Euler | Sai số Euler cải tiến |
|---:|---:|---:|---:|---:|
| 12 | 2,613035 | 2,707189 | 0,105247 | 0,011093 |
| 24 | 2,663731 | 2,715327 | 0,054551 | 0,002954 |
| 48 | 2,690497 | 2,717520 | 0,027785 | 0,000762 |

Chỉ với **12 lần gọi hàm $$f$$**, phương pháp Euler cải tiến đã chính xác hơn phương pháp Euler cơ bản dùng tới **48 lần gọi hàm**!

## 2. Phương pháp Bán tuyến tính của Trench (Semilinear Method)

Nhiều phương trình vi phân xuất hiện ở dạng có một phần tuyến tính mạnh (ví dụ suy giảm mũ nhanh) cộng với một số hạng phi tuyến hoặc ngoại lực:

$$y' + p(x)y = g(x, y), \qquad y(x_0) = y_0. \tag{4}$$

Nếu giải trực tiếp (4) bằng Euler cải tiến khi $$\lvert p(x) \rvert$$ lớn, đạo hàm bậc ba $$\lvert y''' \rvert$$ rất lớn khiến sai số chặt cụt tăng vọt.

> **Ý tưởng phương pháp Bán tuyến tính (Trench, Mục 3.2):**
> Gọi $$y_1(x) = \exp\!\left(-\int_{x_0}^x p(t)\,dt\right)$$ là nghiệm khác không của phương trình thuần nhất $$y_1' + p(x)y_1 = 0$$ với $$y_1(x_0) = 1$$. Đặt **biến thiên hằng số**
>
> $$y(x) = u(x)\,y_1(x).$$
>
> Thay vào (4), phần tuyến tính triệt tiêu hoàn toàn, để lại bài toán mượt hơn nhiều cho $$u(x)$$:
>
> $$u' = \frac{g\bigl(x,\, u\,y_1(x)\bigr)}{y_1(x)}, \qquad u(x_0) = y_0. \tag{5}$$
>
> Ta áp dụng Euler cải tiến (hoặc RK4) để tính $$u_i$$ từ (5), rồi khôi phục $$y_i = u_i\,y_1(x_i)$$.

Nếu $$g(x, y) \equiv 0$$, phương pháp bán tuyến tính cho **nghiệm chính xác tuyệt đối** với mọi bước $$h$$!

## Ví dụ được giải chi tiết

### Ví dụ 1: Một bước Euler cải tiến bằng tay (Trench, Ví dụ 3.2.1)

Dùng phương pháp Euler cải tiến với $$h = 0{,}1$$ để xấp xỉ $$y(0{,}1)$$ cho bài toán:

$$y' + 2y = x^3 e^{-2x}, \qquad y(0) = 1.$$

**Bước 1 — Đưa về dạng $$y' = f(x, y)$$:**
$$f(x, y) = -2y + x^3 e^{-2x}$$, với $$x_0 = 0, y_0 = 1$$.

**Bước 2 — Tính $$k_{10}$$ và $$k_{20}$$:**
- $$k_{10} = f(0, 1) = -2(1) + 0 = -2$$.
- Điểm dự báo: $$x_1 = 0{,}1$$, $$\tilde{y}_1 = 1 + 0{,}1(-2) = 0{,}8$$.
- $$k_{20} = f(0{,}1,\, 0{,}8) = -2(0{,}8) + (0{,}1)^3 e^{-0{,}2} \approx -1{,}6 + 0{,}0008187 = -1{,}5991813$$.

**Bước 3 — Cập nhật $$y_1$$:**

$$y_1 = 1 + \frac{0{,}1}{2}(-2 - 1{,}5991813) \approx 0{,}820041.$$

So với nghiệm chính xác $$y(x) = e^{-2x}\!\left(1 + \frac{x^4}{4}\right)$$ tại $$x = 0{,}1$$ là $$y(0{,}1) \approx 0{,}818751$$, sai số chỉ khoảng $$0{,}00129$$ (so với sai số $$0{,}01875$$ của Euler cơ bản — cải thiện hơn **14 lần**).

### Ví dụ 2: Sức mạnh của Phương pháp Bán tuyến tính trên bài toán phi tuyến suy giảm nhanh

So sánh Euler cải tiến chuẩn và **Euler cải tiến bán tuyến tính** với bước lớn $$h = 0{,}25$$ trên $$[0, 1]$$ cho bài toán Bernoulli:

$$y' + 3y = y^2, \qquad y(0) = 1$$

(có nghiệm giải tích chính xác $$y(x) = \frac{3 e^{-3x}}{2 + e^{-3x}}$$).

**Thiết lập bán tuyến tính:** Phần thuần nhất $$y_1' + 3y_1 = 0$$ có nghiệm $$y_1(x) = e^{-3x}$$. Đặt $$y = u e^{-3x}$$:

$$u' = \frac{(u e^{-3x})^2}{e^{-3x}} = e^{-3x} u^2, \qquad u(0) = 1.$$

Chạy 4 bước với $$h = 0{,}25$$ ta thu được bảng so sánh (đã kiểm chứng bằng Python):

| $$x$$ | Nghiệm chính xác $$y(x)$$ | Euler cải tiến chuẩn | Sai số chuẩn | Bán tuyến tính (Heun) | Sai số bán tuyến tính |
|---:|---:|---:|---:|---:|---:|
| 0,25 | 0,573175 | 0,593750 | 0,020575 | 0,574992 | 0,001817 |
| 0,50 | 0,301103 | 0,333442 | 0,032340 | 0,303192 | 0,002089 |
| 0,75 | 0,150184 | 0,182160 | 0,031976 | 0,151613 | 0,001429 |
| 1,00 | 0,072867 | 0,098172 | 0,025305 | 0,073665 | 0,000798 |

Tại $$x = 1{,}00$$, phương pháp bán tuyến tính của Trench đạt sai số **nhỏ hơn 31 lần** so với Euler cải tiến chuẩn dù cùng bước $$h = 0{,}25$$!

## Ứng dụng thực tế

- **Mô phỏng mạch RC/RLC và hóa động học (phương trình cứng — stiff):** Các hệ có thành phần tắt dần tuyến tính mạnh kết hợp phi tuyến nhẹ tận dụng trực tiếp kỹ thuật tích phân hàm mũ (*exponential integrators*), chính là sự mở rộng hiện đại của phương pháp bán tuyến tính Trench.
- **Động cơ game và mô phỏng vật lý thời gian thực:** Thuật toán Heun và Midpoint là tiêu chuẩn cân bằng giữa tốc độ (chỉ 2 lần tính lực/bước) và độ chính xác bậc hai.

## Bài tập tự luyện (5 bậc)

### Bậc 1 (Nhận biết)
Nếu giảm bước nhảy $$h$$ xuống còn $$1/4$$ ban đầu trong phương pháp Euler cải tiến, sai số toàn cục tại điểm cuối $$b$$ dự kiến giảm đi khoảng bao nhiêu lần?

<details markdown="1">
<summary>Xem lời giải</summary>

Vì sai số toàn cục của Euler cải tiến là $$O(h^2)$$, khi $$h \mapsto h/4$$ thì sai số giảm đi khoảng $$4^2 = 16$$ lần.

</details>

### Bậc 2 (Thông hiểu)
Áp dụng 1 bước phương pháp Điểm giữa với $$h = 0{,}2$$ để ước lượng $$y(0{,}2)$$ cho $$y' = x + y, y(0) = 1$$.

<details markdown="1">
<summary>Xem lời giải</summary>

- $$k_1 = f(0, 1) = 0 + 1 = 1$$.
- Điểm giữa: $$x_m = 0{,}1$$, $$y_m = 1 + 0{,}1(1) = 1{,}1$$.
- $$k_2 = f(0{,}1,\, 1{,}1) = 0{,}1 + 1{,}1 = 1{,}2$$.
- $$y_1 = 1 + 0{,}2(1{,}2) = 1{,}24$$ (nghiệm chính xác $$2 e^{0{,}2} - 1{,}2 \approx 1{,}2428$$).

</details>

### Bậc 3 (Vận dụng)
Với bài toán $$y' + 4y = \sin x, y(0) = 2$$, hãy viết phương trình rút gọn cho $$u(x)$$ theo phương pháp bán tuyến tính của Trench.

<details markdown="1">
<summary>Xem lời giải</summary>

Nghiệm thuần nhất là $$y_1(x) = e^{-4x}$$. Đặt $$y = u e^{-4x}$$, ta thu được:

$$u' = e^{4x}\sin x, \qquad u(0) = 2,$$

và sau khi tính $$u_i$$, khôi phục $$y_i = u_i e^{-4x_i}$$.

</details>

### Bậc 4 (Phân tích)
Chứng minh rằng khi áp dụng cho phương trình tuyến tính thuần nhất $$y' = \lambda y$$, cả phương pháp Euler cải tiến (2) và phương pháp Điểm giữa (3) đều cho cùng một công thức truy hồi:

$$y_{i+1} = \left(1 + h\lambda + \frac{(h\lambda)^2}{2}\right)y_i,$$

khớp với khai triển Taylor của $$e^{h\lambda}$$ đến bậc hai (nên sai số địa phương là $$O(h^3)$$).

<details markdown="1">
<summary>Xem lời giải</summary>

- **Euler cải tiến:** $$k_1 = \lambda y_i$$, $$k_2 = \lambda(y_i + h\lambda y_i) = \lambda(1 + h\lambda)y_i$$, nên
  $$y_{i+1} = y_i + \frac{h}{2}\bigl(\lambda + \lambda + h\lambda^2\bigr)y_i = \left(1 + h\lambda + \frac{h^2\lambda^2}{2}\right)y_i.$$
- **Điểm giữa:** $$k_1 = \lambda y_i$$, $$k_2 = \lambda\left(y_i + \frac{h}{2}\lambda y_i\right)$$, nên
  $$y_{i+1} = y_i + h k_2 = \left(1 + h\lambda + \frac{h^2\lambda^2}{2}\right)y_i.$$

Vì $$e^{h\lambda} = 1 + h\lambda + \frac{(h\lambda)^2}{2} + \frac{(h\lambda)^3}{6} + \cdots$$, sai số một bước là $$O(h^3)$$.

</details>

### Bậc 5 (Thử thách mở)
Một họ phương pháp Runge–Kutta bậc hai tổng quát có dạng $$y_{i+1} = y_i + h\bigl(a k_1 + b k_2\bigr)$$ với $$k_1 = f(x_i, y_i)$$ và $$k_2 = f(x_i + \alpha h,\, y_i + \beta h k_1)$$. Hãy khai triển Taylor hai biến để chứng minh điều kiện để phương pháp đạt bậc hai (LTE $$= O(h^3)$$) là $$a + b = 1$$ và $$b\alpha = b\beta = \frac{1}{2}$$. Kiểm tra rằng Euler cải tiến ($$a = b = \frac{1}{2}, \alpha = \beta = 1$$), Điểm giữa ($$a = 0, b = 1, \alpha = \beta = \frac{1}{2}$$) và phương pháp Ralston ($$a = \frac{1}{3}, b = \frac{2}{3}, \alpha = \beta = \frac{3}{4}$$) đều thuộc họ này.

## Tóm tắt dễ nhớ

- **Euler cải tiến (Heun):** $$y_{i+1} = y_i + \frac{h}{2}\bigl(f(x_i, y_i) + f(x_i + h, y_i + h f(x_i, y_i))\bigr)$$, bậc $$O(h^2)$$.
- **Điểm giữa (Midpoint):** $$y_{i+1} = y_i + h\,f\!\left(x_i + \frac{h}{2},\, y_i + \frac{h}{2}f(x_i, y_i)\right)$$, bậc $$O(h^2)$$.
- **Bán tuyến tính (Trench):** Với $$y' + p(x)y = g(x, y)$$, đặt $$y = u y_1$$ ($$y_1' + p y_1 = 0$$), giải số cho $$u' = g(x, u y_1)/y_1$$ rồi nhân lại $$y_i = u_i y_1(x_i)$$.

## Tài liệu tham khảo

- Trench, W. F. (2013). *Elementary Differential Equations with Boundary Value Problems*, Section 3.2: The Improved Euler Method and Related Methods, pp. 109–118. [Truy cập bản PDF mở](https://facultyweb.kennesaw.edu/lritter/ElementaryDiffEq_Trench.pdf).
