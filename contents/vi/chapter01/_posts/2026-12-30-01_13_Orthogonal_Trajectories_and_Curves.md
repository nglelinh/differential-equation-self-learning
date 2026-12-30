---
layout: post
title: "01-13 Quỹ đạo Trực giao và Ứng dụng Hình học của Đường cong"
chapter: '01'
order: 13
owner: Course Team
lang: vi
categories:
- chapter01
lesson_type: required
---

Khi nhìn vào một bản đồ địa hình, các đường đồng mức biểu diễn độ cao không đổi, còn dòng nước mưa chảy xuống sườn núi luôn cắt vuông góc với mọi đường đồng mức. Trong điện từ học, đường sức điện trường cũng cắt vuông góc với các đường đẳng thế. **Phương trình vi phân cấp một** cho phép ta đi ngược từ một họ đường cong hình học để tìm phương trình vi phân đặc trưng của nó, rồi từ đó xây dựng họ **quỹ đạo trực giao** cắt vuông góc với toàn bộ họ ban đầu (theo Trench, Mục 4.5).

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

1. Xác định phương trình vi phân cấp một đặc trưng cho một họ đường cong một tham số $$H(x, y, c) = 0$$ bằng cách lấy đạo hàm ẩn và khử tham số $$c$$.
2. Xây dựng và giải phương trình vi phân của **họ quỹ đạo trực giao** bằng phép thay hệ số góc $$y' \mapsto -\frac{1}{y'}$$.
3. Thiết lập và giải các bài toán hình học cổ điển liên quan đến tiếp tuyến, pháp tuyến, gương phản xạ parabol và quỹ đạo đẳng giác.
4. Nhận diện sự xuất hiện của nghiệm kỳ dị (hình bao) khi các đường cong tiếp tuyến ghép nối nhau.

## Dẫn nhập: Từ họ đường cong đến phương trình vi phân

Trong các bài học trước, ta thường bắt đầu từ một phương trình vi phân $$F(x, y, y') = 0$$ và giải ra một **họ đường cong tích phân một tham số** $$H(x, y, c) = 0$$. Bài toán ngược lại cũng quan trọng không kém trong hình học vi phân và vật lý:

> **Định nghĩa (Họ đường cong một tham số và phương trình vi phân của họ).**
> Phương trình $$H(x, y, c) = 0$$ xác định một *họ đường cong một tham số* nếu với mỗi giá trị $$c$$ thuộc một tập số thực khác rỗng, tập các điểm $$(x, y)$$ thỏa mãn phương trình tạo thành một đường cong trong mặt phẳng $$xy$$. Phương trình vi phân cấp một $$F(x, y, y') = 0$$ gọi là *phương trình vi phân của họ* nếu mọi đường cong trong họ đều là đường cong tích phân của nó.

**Quy trình 2 bước tìm phương trình vi phân của họ $$H(x, y, c) = 0$$:**

1. Lấy đạo hàm ẩn hai vế theo $$x$$:
   $$H_x(x, y, c) + H_y(x, y, c)\,y' = 0.$$
2. Khử tham số $$c$$ giữa hai phương trình $$H(x, y, c) = 0$$ và $$H_x + H_y y' = 0$$ để thu được $$F(x, y, y') = 0$$.

## Quỹ đạo trực giao và Quỹ đạo đẳng giác

Hai đường cong giao nhau tại điểm $$(x_0, y_0)$$ được gọi là **trực giao** (vuông góc) nếu hai tiếp tuyến của chúng tại $$(x_0, y_0)$$ vuông góc nhau — tức tích hai hệ số góc bằng $$-1$$ (hoặc một tiếp tuyến nằm ngang, một tiếp tuyến thẳng đứng).

> **Định lý (Quy tắc tìm họ quỹ đạo trực giao).**
> Nếu họ đường cong một tham số $$\mathcal{F}$$ có phương trình vi phân ở dạng chính tắc
>
> $$y' = f(x, y),$$
>
> thì mọi đường cong trong **họ quỹ đạo trực giao** $$\mathcal{F}^\perp$$ thỏa mãn phương trình vi phân
>
> $$y' = -\frac{1}{f(x, y)}.$$
>
> Tổng quát hơn, nếu đường cong mới cắt họ ban đầu dưới một góc không đổi $$\alpha$$ (với $$\tan \alpha = k$$), ta gọi đó là **quỹ đạo đẳng giác**, thỏa mãn công thức cộng góc của tang:
>
> $$y' = \frac{f(x, y) + k}{1 - k\,f(x, y)}.$$

### Trực giác hình học

Tại mỗi điểm $$(x, y)$$ trong mặt phẳng, phương trình $$y' = f(x, y)$$ gắn một vectơ tiếp tuyến $$(1, f(x, y))$$. Phép quay góc $$90^\circ$$ biến vectơ này thành $$(-f(x, y), 1)$$, có hệ số góc đúng bằng $$\frac{1}{-f(x, y)} = -\frac{1}{f(x, y)}$$. Do đó, trường hướng của họ quỹ đạo trực giao chỉ đơn giản là trường hướng ban đầu được xoay $$90^\circ$$ tại mọi điểm.

## Những ngộ nhận thường gặp

- **Quên khử hằng số $$c$$ trước khi thay $$y' \mapsto -1/y'$$:** Nếu giữ lại $$c$$ trong biểu thức của $$y'$$, hệ số góc sẽ chỉ đúng cho *một* đường cong cố định thay vì toàn bộ họ. Luôn khử hết $$c$$ để thu được $$y' = f(x, y)$$ trước khi lấy nghịch đảo âm.
- **Bỏ sót đường cong suy biến hoặc nghiệm kỳ dị:** Khi giải $$y' = -1/f(x,y)$$, cần kiểm tra riêng các đường có $$f(x,y) = 0$$ (tiếp tuyến ngang, trực giao với đường thẳng đứng $$x = \text{const}$$) và trường hợp mất nghiệm khi chia cho $$y$$ hoặc $$x$$.

## Ví dụ được giải chi tiết

### Ví dụ 1: Họ quỹ đạo trực giao của họ parabol $$y = c x^2$$ (Trench, Ví dụ 4.5.5)

Tìm phương trình vi phân của họ parabol $$y = c x^2$$ và xác định họ quỹ đạo trực giao của nó.

**Bước 1 — Tìm phương trình vi phân của họ đã cho:**
Lấy đạo hàm theo $$x$$:

$$y' = 2 c x \implies c = \frac{y'}{2x} \quad (x \ne 0).$$

Thay ngược vào $$y = c x^2$$ ta khử được $$c$$:

$$y = \frac{y'}{2x} \cdot x^2 = \frac{x y'}{2} \implies y' = \frac{2y}{x}.$$

**Bước 2 — Lập phương trình vi phân của họ quỹ đạo trực giao:**
Thay $$y'$$ bằng $$-\frac{1}{y'}$$:

$$-\frac{1}{y'} = \frac{2y}{x} \implies y' = -\frac{x}{2y}.$$

**Bước 3 — Giải phương trình tách biến:**

$$2y\,dy = -x\,dx \implies y^2 = -\frac{x^2}{2} + K \implies \frac{x^2}{2} + y^2 = K \quad (K > 0).$$

**Kết luận:** Họ quỹ đạo trực giao của họ parabol $$y = c x^2$$ là **họ các elip đồng tâm** tại gốc tọa độ có tỉ số bán trục $$\sqrt{2} : 1$$.

### Ví dụ 2: Bài toán hình học — Tiếp tuyến bị chia đôi tại tiếp điểm (Trench, Ví dụ 4.5.7)

Tìm các đường cong $$y = y(x)$$ trong góc phần tư thứ nhất sao cho mọi điểm $$P(x_0, y(x_0))$$ trên đường cong đều là trung điểm của đoạn tiếp tuyến bị chắn giữa hai trục tọa độ.

**Bước 1 — Tìm giao điểm của tiếp tuyến với hai trục:**
Phương trình tiếp tuyến tại $$P(x_0, y_0)$$ là $$y = y_0 + y'(x_0)(x - x_0)$$.
- Giao với trục $$Ox$$ ($$y = 0$$): $$x_I = x_0 - \frac{y_0}{y'(x_0)}$$.
- Giao với trục $$Oy$$ ($$x = 0$$): $$y_I = y_0 - x_0 y'(x_0)$$.

**Bước 2 — Áp dụng điều kiện trung điểm:**
Để $$(x_0, y_0)$$ là trung điểm của $$(x_I, 0)$$ và $$(0, y_I)$$, ta cần $$x_I = 2 x_0$$ và $$y_I = 2 y_0$$. Cả hai điều kiện đều dẫn đến cùng một phương trình vi phân:

$$y_0 - x_0 y'(x_0) = 2 y_0 \implies x y' + y = 0.$$

**Bước 3 — Giải phương trình:**
Nhận thấy $$x y' + y = (xy)' = 0$$, suy ra

$$xy = c \quad (c > 0).$$

**Kết luận:** Các đường cong thỏa mãn chính là **họ hyperbol vuông** $$y = \frac{c}{x}$$.

### Ví dụ 3: Gương phản xạ Parabol (Ứng dụng quang học)

Một gương phẳng cong đi qua góc phần tư thứ nhất có tính chất: mọi tia sáng đi từ gốc tọa độ $$O(0,0)$$ đến gặp gương tại $$P(x, y)$$ đều phản xạ song song với trục dương $$Ox$$. Tìm hình dạng của gương.

**Thiết lập:** Gọi $$\theta$$ là góc giữa tiếp tuyến tại $$P$$ với trục $$Ox$$ ($$\tan \theta = y'$$). Theo định luật phản xạ ánh sáng (góc tới bằng góc phản xạ), tam giác tạo bởi gốc $$O$$, tiếp điểm $$P(x, y)$$ và giao điểm $$T(x_T, 0)$$ của tiếp tuyến với trục $$Ox$$ là tam giác cân tại $$T$$, nên độ dài $$OT = TP$$.

Khoảng cách $$OP = \sqrt{x^2 + y^2}$$ và góc của $$OP$$ với trục $$Ox$$ là $$2\theta$$, do đó:

$$\frac{y}{x} = \tan(2\theta) = \frac{2\tan\theta}{1 - \tan^2\theta} = \frac{2 y'}{1 - (y')^2}.$$

Giải phương trình bậc hai theo $$y'$$ (chọn nhánh $$y' > 0$$ ở góc phần tư thứ nhất):

$$y (y')^2 + 2 x y' - y = 0 \implies y' = \frac{-x + \sqrt{x^2 + y^2}}{y}.$$

Đặt $$u = \sqrt{x^2 + y^2}$$ thì $$u u' = x + y y' = \sqrt{x^2 + y^2} = u$$, suy ra $$u' = 1$$ hay $$u = x + c$$ ($$c > 0$$). Bình phương hai vế:

$$x^2 + y^2 = (x + c)^2 \implies y^2 = 2cx + c^2.$$

Đây là họ **parabol đồng tiêu** có tiêu điểm tại gốc $$O(0,0)$$ — nguyên lý cốt lõi của ăng-ten chảo vệ tinh, đèn pha ô tô và kính thiên văn phản xạ.

## Ứng dụng thực tế

- **Điện từ học và Trường thế:** Trong mặt phẳng, các đường đẳng thế $$V(x, y) = c$$ và các đường sức điện trường $$\mathbf{E} = -\nabla V$$ tạo thành hai họ quỹ đạo trực giao nhau.
- **Thủy động lực học (Dòng thế 2D):** Hàm thế vận tốc $$\phi(x, y) = c$$ và hàm dòng $$\psi(x, y) = k$$ luôn trực giao nhau, tạo thành lưới dòng chảy (flow net) dùng trong thiết kế đập nước và cánh máy bay.
- **Nhiệt học:** Đường đẳng nhiệt (isotherms) luôn vuông góc với các đường dòng nhiệt (heat-flow lines) theo định luật Fourier.

## Bài tập tự luyện (5 bậc)

### Bậc 1 (Nhận biết)
Tìm phương trình vi phân của họ đường cong một tham số $$y = c e^{3x}$$.

<details markdown="1">
<summary>Xem lời giải</summary>

Lấy đạo hàm theo $$x$$: $$y' = 3 c e^{3x}$$. Vì $$c e^{3x} = y$$, ta khử ngay được $$c$$ và thu được phương trình vi phân:

$$y' = 3y.$$

</details>

### Bậc 2 (Thông hiểu)
Tìm họ quỹ đạo trực giao của họ đường thẳng đi qua gốc tọa độ $$y = c x$$.

<details markdown="1">
<summary>Xem lời giải</summary>

1. Từ $$y = c x$$ ta có $$c = y/x$$ và $$y' = c = \frac{y}{x}$$.
2. Phương trình quỹ đạo trực giao: $$y' = -\frac{x}{y}$$.
3. Tách biến: $$y\,dy = -x\,dx \implies x^2 + y^2 = R^2$$ ($$R > 0$$).

Họ quỹ đạo trực giao là **họ các đường tròn đồng tâm** tại gốc tọa độ.

</details>

### Bậc 3 (Vận dụng)
Tìm họ quỹ đạo trực giao của họ hyperbol $$xy = c$$.

<details markdown="1">
<summary>Xem lời giải</summary>

1. Lấy đạo hàm ẩn: $$y + x y' = 0 \implies y' = -\frac{y}{x}$$.
2. Quỹ đạo trực giao thỏa mãn: $$y' = \frac{x}{y}$$.
3. Tách biến và tích phân: $$y\,dy = x\,dx \implies y^2 - x^2 = K$$.

Đây là họ hyperbol vuông xoay một góc $$45^\circ$$ so với họ ban đầu.

</details>

### Bậc 4 (Phân tích)
Tìm họ quỹ đạo trực giao của họ đường tròn tiếp xúc với trục $$Oy$$ tại gốc tọa độ: $$x^2 + y^2 = 2 c x$$.

<details markdown="1">
<summary>Xem lời giải</summary>

1. Viết lại $$\frac{x^2 + y^2}{x} = 2c$$, lấy đạo hàm hai vế theo $$x$$:
   $$\frac{(2x + 2y y')x - (x^2 + y^2)}{x^2} = 0 \implies y' = \frac{y^2 - x^2}{2xy}.$$
2. Thay $$y' \mapsto -\frac{1}{y'}$$ cho họ trực giao:
   $$y' = \frac{2xy}{x^2 - y^2}.$$
3. Phương trình đẳng cấp (đặt $$y = vx$$, hoặc đổi vai trò $$x$$ và $$y$$: $$\frac{dx}{dy} = \frac{x^2 - y^2}{2xy}$$). Do đối xứng với bước 1 khi hoán đổi $$x \leftrightarrow y$$, nghiệm ngay lập tức là:
   $$x^2 + y^2 = 2 k y.$$

Đó là **họ đường tròn tiếp xúc với trục $$Ox$$ tại gốc tọa độ** (mô hình đường sức của lưỡng cực điện 2D).

</details>

### Bậc 5 (Thử thách mở)
Một họ đường cong được cho trong tọa độ cực bởi $$r = c(1 + \cos\theta)$$ (họ đường hình tim — cardioid). Hãy chứng minh rằng trong tọa độ cực, phép thay đổi sang họ quỹ đạo trực giao tương ứng với quy tắc $$\frac{dr}{d\theta} \mapsto -\frac{r^2}{dr/d\theta}$$, rồi chứng minh họ cardioid này là **tự trực giao** (tức họ quỹ đạo trực giao của nó trùng với chính nó sau phép đối xứng qua trục $$Oy$$).

## Tóm tắt dễ nhớ

- **Khử tham số:** Từ $$H(x, y, c) = 0$$, lấy đạo hàm ẩn và khử $$c$$ để thu được $$y' = f(x, y)$$.
- **Quỹ đạo trực giao:** Đổi $$y' = f(x, y)$$ thành $$y' = -\frac{1}{f(x, y)}$$ rồi giải phương trình cấp một thu được.
- **Quỹ đạo đẳng giác (góc $$\alpha$$):** Đổi $$y' = f(x, y)$$ thành $$y' = \frac{f(x,y) + \tan\alpha}{1 - f(x,y)\tan\alpha}$$.

## Tài liệu tham khảo

- Trench, W. F. (2013). *Elementary Differential Equations with Boundary Value Problems*, Section 4.5: Applications to Curves, pp. 179–192. [Truy cập bản PDF mở](https://facultyweb.kennesaw.edu/lritter/ElementaryDiffEq_Trench.pdf).
