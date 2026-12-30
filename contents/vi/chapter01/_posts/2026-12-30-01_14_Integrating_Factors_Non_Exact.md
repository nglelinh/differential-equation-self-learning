---
layout: post
title: "01-14 Thừa số Tích phân cho Phương trình chưa Toàn phần"
chapter: '01'
order: 14
owner: Course Team
lang: vi
categories:
- chapter01
lesson_type: required
---

Trong Bài 01-04, ta thấy phương trình $$M(x,y)\,dx + N(x,y)\,dy = 0$$ giải được trực tiếp nếu điều kiện toàn phần $$M_y = N_x$$ thỏa mãn. Tuy nhiên, phần lớn các phương trình vi phân gặp trong thực tế **không toàn phần** ngay từ đầu. Tin vui là chỉ cần nhân hai vế với một hàm tỷ lệ thích hợp $$\mu(x,y)$$ — gọi là **thừa số tích phân** — phương trình bị "lệch" có thể lập tức trở thành toàn phần (theo Trench, Mục 2.6).

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

1. Phát biểu định nghĩa thừa số tích phân $$\mu(x,y)$$ và thiết lập phương trình đạo hàm riêng tổng quát $$\mu(M_y - N_x) = \mu_x N - \mu_y M$$.
2. Áp dụng Định lý 2.6.1 của Trench để nhận diện và tính nhanh thừa số tích phân chỉ phụ thuộc vào $$x$$ ($$\mu(x)$$) hoặc chỉ phụ thuộc vào $$y$$ ($$\mu(y)$$).
3. Tìm thừa số tích phân dạng tích $$\mu(x,y) = P(x)Q(y)$$ hoặc dạng lũy thừa $$\mu(x,y) = x^a y^b$$.
4. Nhận biết và kiểm tra các nghiệm ngoại lai hoặc nghiệm bị mất khi nhân phương trình với $$\mu(x,y)$$.

## Ý tưởng cốt lõi: Khôi phục tính toàn phần bằng nhân tỷ lệ

Xét phương trình vi phân cấp một

$$M(x, y)\,dx + N(x, y)\,dy = 0 \tag{1}$$

với $$M, N, M_y, N_x$$ liên tục trên một hình chữ nhật mở $$R$$ nhưng $$M_y \ne N_x$$.

> **Định nghĩa (Thừa số tích phân).**
> Hàm $$\mu(x,y)$$ không đồng nhất bằng $$0$$ trên $$R$$ được gọi là một *thừa số tích phân* của (1) nếu phương trình sau khi nhân
>
> $$\mu(x, y) M(x, y)\,dx + \mu(x, y) N(x, y)\,dy = 0 \tag{2}$$
>
> là phương trình toàn phần trên $$R$$, nghĩa là $$\frac{\partial}{\partial y}(\mu M) = \frac{\partial}{\partial x}(\mu N)$$.

Khai triển đạo hàm tích, ta thu được **phương trình điều kiện cơ bản cho $$\mu$$**:

$$\mu (M_y - N_x) = \mu_x N - \mu_y M. \tag{3}$$

**Cảnh báo về tính tương đương nghiệm:** Phương trình (1) và (2) chỉ chắc chắn có cùng tập nghiệm trên miền mà $$\mu(x,y)$$ xác định và khác $$0$$. Các đường cong làm $$\mu(x,y) = 0$$ có thể là nghiệm ngoại lai sinh thêm, còn nghiệm nằm trên miền $$\mu$$ không xác định có thể bị mất — cần kiểm tra lại vào phương trình (1) gốc.

## Phương pháp hệ thống tìm thừa số tích phân (Trench, Mục 2.6)

### 1. Thừa số tích phân tách biến dạng tích $$\mu(x,y) = P(x)Q(y)$$

Thay $$\mu(x,y) = P(x)Q(y)$$ vào (3) và chia hai vế cho $$P(x)Q(y)$$, đặt $$p(x) = \frac{P'(x)}{P(x)}$$ và $$q(y) = \frac{Q'(y)}{Q(y)}$$, ta được:

$$M_y - N_x = p(x) N - q(y) M. \tag{4}$$

Nếu tìm được hai hàm một biến $$p(x)$$ và $$q(y)$$ thỏa mãn (4), thì một thừa số tích phân là:

$$\mu(x, y) = \exp\!\left(\int p(x)\,dx\right)\exp\!\left(\int q(y)\,dy\right).$$

### 2. Hai tiêu chuẩn một biến quan trọng nhất (Định lý 2.6.1, Trench)

| Điều kiện kiểm tra | Kết luận về thừa số tích phân |
|---|---|
| $$\dfrac{M_y - N_x}{N} = p(x)$$ chỉ phụ thuộc $$x$$ | $$\mu(x) = \exp\!\left(\displaystyle\int p(x)\,dx\right)$$ |
| $$\dfrac{N_x - M_y}{M} = q(y)$$ chỉ phụ thuộc $$y$$ | $$\mu(y) = \exp\!\left(\displaystyle\int q(y)\,dy\right)$$ |

### 3. Dạng lũy thừa $$\mu(x, y) = x^a y^b$$

Khi $$M$$ và $$N$$ là các đa thức hai biến, ta thử $$\mu(x,y) = x^a y^b$$ (tương ứng $$p(x) = \frac{a}{x}$$ và $$q(y) = \frac{b}{y}$$). Phương trình (4) trở thành đẳng thức đại số:

$$M_y - N_x = \frac{a}{x} N - \frac{b}{y} M.$$

Đồng nhất hệ số các đơn thức hai vế sẽ cho hệ phương trình tuyến tính xác định $$a, b$$.

## Những ngộ nhận thường gặp

- **Nhầm dấu trong công thức $$\mu(y)$$:** Với $$\mu(x)$$ tử số là $$M_y - N_x$$ chia cho $$N$$; còn với $$\mu(y)$$ tử số **đảo dấu** thành $$N_x - M_y$$ chia cho $$M$$. Nếu quên đảo dấu sẽ tạo ra thừa số nghịch đảo sai hoàn toàn.
- **Không kiểm tra lại tính toàn phần sau khi nhân $$\mu$$:** Luôn tính nhanh $$(\mu M)_y$$ và $$(\mu N)_x$$ sau khi nhân để chắc chắn mình không sai dấu ở bước tích phân.

## Ví dụ được giải chi tiết

### Ví dụ 1: Thừa số tích phân $$\mu(x)$$ dạng hàm mũ (Trench, Ví dụ 2.6.1)

Giải phương trình:

$$(2xy^3 - 2x^3y^3 - 4xy^2 + 2x)\,dx + (3x^2y^2 + 4y)\,dy = 0.$$

**Bước 1 — Kiểm tra tính toàn phần:**
Ta có $$M = 2xy^3 - 2x^3y^3 - 4xy^2 + 2x$$ và $$N = 3x^2y^2 + 4y$$.

$$M_y = 6xy^2 - 6x^3y^2 - 8xy, \qquad N_x = 6xy^2.$$

Suy ra $$M_y - N_x = -6x^3y^2 - 8xy \ne 0$$, nên phương trình chưa toàn phần.

**Bước 2 — Kiểm tra tiêu chuẩn $$\mu(x)$$:**

$$\frac{M_y - N_x}{N} = \frac{-2x(3x^2y^2 + 4y)}{3x^2y^2 + 4y} = -2x = p(x).$$

Biểu thức chỉ phụ thuộc $$x$$! Do đó thừa số tích phân là:

$$\mu(x) = e^{\int (-2x)\,dx} = e^{-x^2}.$$

Vì $$e^{-x^2} > 0$$ với mọi $$x$$, phép nhân không thêm cũng không làm mất nghiệm nào.

**Bước 3 — Giải phương trình toàn phần mới:**
Nhân hai vế với $$e^{-x^2}$$:

$$e^{-x^2}(2xy^3 - 2x^3y^3 - 4xy^2 + 2x)\,dx + e^{-x^2}(3x^2y^2 + 4y)\,dy = 0.$$

Tìm hàm thế $$F(x,y)$$ sao cho $$F_y = e^{-x^2}(3x^2y^2 + 4y)$$. Tích phân theo $$y$$:

$$F(x, y) = e^{-x^2}(x^2y^3 + 2y^2) + \psi(x).$$

Lấy đạo hàm theo $$x$$ và so sánh với $$\mu M$$:

$$F_x = e^{-x^2}(2xy^3 - 2x^3y^3 - 4xy^2) + \psi'(x) = \mu M \implies \psi'(x) = 2x e^{-x^2}.$$

Chọn $$\psi(x) = -e^{-x^2}$$. Nghiệm tổng quát ở dạng ẩn là:

$$e^{-x^2}\bigl(y^2(x^2y + 2) - 1\bigr) = c.$$

### Ví dụ 2: Thừa số tích phân $$\mu(y)$$ (Trench, Ví dụ 2.6.2)

Giải phương trình:

$$2xy^3\,dx + (3x^2y^2 + x^2y^3 + 1)\,dy = 0.$$

**Bước 1 — Kiểm tra toàn phần:**
$$M = 2xy^3$$, $$N = 3x^2y^2 + x^2y^3 + 1$$.

$$M_y = 6xy^2, \qquad N_x = 6xy^2 + 2xy^3 \implies N_x - M_y = 2xy^3.$$

**Bước 2 — Kiểm tra tiêu chuẩn $$\mu(y)$$:**

$$\frac{N_x - M_y}{M} = \frac{2xy^3}{2xy^3} = 1 = q(y).$$

Vậy $$\mu(y) = e^{\int 1\,dy} = e^y$$ là thừa số tích phân (khác $$0$$ với mọi $$y$$).

**Bước 3 — Tích phân tìm hàm thế:**
Nhân hai vế với $$e^y$$:

$$2xy^3 e^y\,dx + (3x^2y^2 + x^2y^3 + 1)e^y\,dy = 0.$$

Tích phân $$F_x = 2xy^3 e^y$$ theo $$x$$:

$$F(x, y) = x^2 y^3 e^y + \phi(y).$$

Lấy đạo hàm theo $$y$$: $$F_y = (3x^2y^2 + x^2y^3)e^y + \phi'(y)$$. So với $$\mu N$$ ta được $$\phi'(y) = e^y \implies \phi(y) = e^y$$.

**Kết luận:** Nghiệm tổng quát là

$$(x^2 y^3 + 1)e^y = c.$$

### Ví dụ 3: Thừa số tích phân dạng tích $$\mu(x,y) = x^a y^b$$

Tìm thừa số tích phân dạng $$\mu = x^a y^b$$ và giải phương trình:

$$(3y^2 + 10xy)\,dx + (5xy + 12x^2)\,dy = 0.$$

**Giải:** Ta có $$M_y = 6y + 10x$$, $$N_x = 5y + 24x$$, nên $$M_y - N_x = y - 14x$$. Áp dụng phương trình (4) với $$p(x) = \frac{a}{x}$$ và $$q(y) = \frac{b}{y}$$:

$$y - 14x = \frac{a}{x}(5xy + 12x^2) - \frac{b}{y}(3y^2 + 10xy) = (5a - 3b)y + (12a - 10b)x.$$

Đồng nhất hệ số của $$y$$ và $$x$$:

$$\begin{cases} 5a - 3b = 1, \\ 12a - 10b = -14. \end{cases}$$

Giải hệ ta được $$a = 2, b = 3$$, nên $$\mu(x,y) = x^2 y^3$$. Nhân hai vế với $$x^2 y^3$$:

$$(3x^2 y^5 + 10x^3 y^4)\,dx + (5x^3 y^4 + 12x^4 y^3)\,dy = 0.$$

Nhận thấy $$d(x^3 y^5 + 3x^4 y^4) = 0$$, nên nghiệm tổng quát là:

$$x^3 y^5 + 3 x^4 y^4 = c.$$

*(Lưu ý: $$x = 0$$ và $$y = 0$$ đều thỏa mãn phương trình gốc và đã nằm trong họ nghiệm khi $$c = 0$$.)*

## Ứng dụng thực tế

- **Nhiệt động lực học (Entropy):** Nhiệt lượng vi phân $$\delta Q = dU + P\,dV$$ **không** phải là vi phân toàn phần (phụ thuộc đường đi quá trình). Chia cho nhiệt độ tuyệt đối $$T$$ — tức nhân với **thừa số tích phân** $$\mu = \frac{1}{T}$$ — biến $$\delta Q$$ thành vi phân toàn phần $$dS = \frac{\delta Q}{T}$$, định nghĩa nên hàm trạng thái **entropy** $$S$$!
- **Phương trình tuyến tính cấp một:** Chính công thức thừa số tích phân $$\mu(x) = e^{\int p(x)\,dx}$$ cho $$y' + p(x)y = f(x)$$ là trường hợp đặc biệt trực tiếp của Định lý 2.6.1(a) khi viết lại dưới dạng $$(p(x)y - f(x))\,dx + dy = 0$$.

## Bài tập tự luyện (5 bậc)

### Bậc 1 (Nhận biết)
Kiểm tra xem $$\mu(x) = x$$ có phải là thừa số tích phân của $$(3x + 2y^2)\,dx + 2xy\,dy = 0$$ hay không và giải phương trình (Trench, mở đầu Mục 2.6).

<details markdown="1">
<summary>Xem lời giải</summary>

Nhân hai vế với $$\mu(x) = x$$: $$(3x^2 + 2xy^2)\,dx + 2x^2 y\,dy = 0$$. Ta có $$(\mu M)_y = 4xy = (\mu N)_x$$, nên phương trình toàn phần. Tích phân cho nghiệm tổng quát:

$$x^3 + x^2 y^2 = c.$$

</details>

### Bậc 2 (Thông hiểu)
Tìm thừa số tích phân phụ thuộc một biến và giải phương trình $$(2x^2 + y)\,dx + (x^2 y - x)\,dy = 0$$.

<details markdown="1">
<summary>Xem lời giải</summary>

$$M_y = 1, N_x = 2xy - 1 \implies M_y - N_x = 2 - 2xy = -2(xy - 1)$$.
Kiểm tra: $$\frac{M_y - N_x}{N} = \frac{-2(xy - 1)}{x(xy - 1)} = -\frac{2}{x}$$.
Thừa số tích phân: $$\mu(x) = e^{\int -2/x\,dx} = x^{-2}$$ ($$x \ne 0$$).
Nhân vào: $$(2 + y x^{-2})\,dx + (y - x^{-1})\,dy = 0 \implies d\!\left(2x - \frac{y}{x} + \frac{y^2}{2}\right) = 0$$.
Nghiệm tổng quát: $$2x - \frac{y}{x} + \frac{y^2}{2} = c$$ (và đường thẳng $$x = 0$$ cũng thỏa mãn phương trình gốc).

</details>

### Bậc 3 (Vận dụng)
Giải phương trình $$y\,dx + (2x - y e^y)\,dy = 0$$ bằng cách tìm thừa số tích phân $$\mu(y)$$.

<details markdown="1">
<summary>Xem lời giải</summary>

$$M = y, N = 2x - y e^y \implies N_x - M_y = 2 - 1 = 1$$.
$$\frac{N_x - M_y}{M} = \frac{1}{y} \implies \mu(y) = e^{\int dy/y} = y.$$
Nhân với $$y$$: $$y^2\,dx + (2xy - y^2 e^y)\,dy = 0$$.
Tích phân $$F_x = y^2 \implies F = x y^2 + \phi(y)$$. Từ $$F_y = 2xy + \phi'(y) = 2xy - y^2 e^y$$ suy ra $$\phi'(y) = -y^2 e^y \implies \phi(y) = -(y^2 - 2y + 2)e^y$$.
Nghiệm tổng quát: $$x y^2 - (y^2 - 2y + 2)e^y = c$$.

</details>

### Bậc 4 (Phân tích)
Tìm thừa số tích phân dạng $$\mu(x,y) = x^a y^b$$ cho phương trình $$(2y^2 + 3x)\,dx + 2xy\,dy = 0$$ và giải nó.

<details markdown="1">
<summary>Xem lời giải</summary>

$$M_y - N_x = 4y - 2y = 2y$$. Ta có:
$$2y = \frac{a}{x}(2xy) - \frac{b}{y}(2y^2 + 3x) = (2a - 2b)y - \frac{3bx}{y}.$$
Để triệt tiêu số hạng $$\frac{x}{y}$$, ta buộc phải có $$b = 0$$, rồi $$2a = 2 \implies a = 1$$. Vậy $$\mu(x) = x$$.
Nhân vào: $$(2xy^2 + 3x^2)\,dx + 2x^2y\,dy = 0 \implies x^2 y^2 + x^3 = c$$.

</details>

### Bậc 5 (Thử thách mở)
Chứng minh rằng nếu $$M(x,y)\,dx + N(x,y)\,dy = 0$$ có dạng $$y\,f(xy)\,dx + x\,g(xy)\,dy = 0$$ với $$f(u) \ne g(u)$$, thì

$$\mu(x, y) = \frac{1}{x M - y N} = \frac{1}{xy\bigl(f(xy) - g(xy)\bigr)}$$

luôn là một thừa số tích phân của phương trình trên miền $$xy(f(xy) - g(xy)) \ne 0$$. Áp dụng kết quả này để giải $$(y + xy^2)\,dx + (x - x^2 y)\,dy = 0$$.

## Tóm tắt dễ nhớ

- **Điều kiện thừa số tích phân:** $$\mu(M_y - N_x) = \mu_x N - \mu_y M$$.
- **Chỉ phụ thuộc $$x$$:** Nếu $$\frac{M_y - N_x}{N} = p(x)$$, chọn $$\mu(x) = e^{\int p(x)\,dx}$$.
- **Chỉ phụ thuộc $$y$$:** Nếu $$\frac{N_x - M_y}{M} = q(y)$$, chọn $$\mu(y) = e^{\int q(y)\,dy}$$.
- **Dạng tích:** Thử $$M_y - N_x = p(x)N - q(y)M$$ (đặc biệt $$p(x) = a/x, q(y) = b/y$$ cho $$\mu = x^a y^b$$).

## Tài liệu tham khảo

- Trench, W. F. (2013). *Elementary Differential Equations with Boundary Value Problems*, Section 2.6: Integrating Factors, pp. 83–94. [Truy cập bản PDF mở](https://facultyweb.kennesaw.edu/lritter/ElementaryDiffEq_Trench.pdf).
