---
layout: post
title: "02-15 Chuyển động dưới Lực Xuyên tâm và Các Định luật Kepler"
chapter: '02'
order: 15
owner: Course Team
lang: vi
categories:
- chapter02
lesson_type: required
---

Một trong những chiến công vĩ đại nhất của phương trình vi phân cấp hai là chứng minh rằng định luật vạn vật hấp dẫn tỷ lệ nghịch bình phương khoảng cách của Newton tự động suy ra **cả ba định luật Kepler** về chuyển động hành tinh! Thoạt nhìn, chuyển động trong mặt phẳng là hệ phương trình vi phân phi tuyến ghép cặp phức tạp. Thế nhưng bằng tọa độ cực và phép đổi biến Binet $$u = 1/r$$, phương trình quỹ đạo đột ngột thu gọn thành phương trình dao động điều hòa tuyến tính quen thuộc $$\frac{d^2 u}{d\theta^2} + u = \frac{k}{h^2}$$ (theo Trench, Mục 6.4).

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

1. Biểu diễn định luật II Newton dưới tác dụng của **lực xuyên tâm** $$\mathbf{F} = f(r)\,\mathbf{e}_1$$ trong cơ sở trực chuẩn cực $$(\mathbf{e}_1, \mathbf{e}_2)$$.
2. Chứng minh bảo toàn mômen động lượng $$r^2 \theta' = h$$ và suy ra trực tiếp **Định luật II Kepler** (diện tích quét đều).
3. Thiết lập **phương trình Binet** $$\frac{d^2 u}{d\theta^2} + u = -\frac{1}{m h^2 u^2} f(1/u)$$ qua phép đổi biến $$u = 1/r$$.
4. Giải phương trình quỹ đạo cho lực hấp dẫn nghịch đảo bình phương $$f(r) = -\frac{mk}{r^2}$$ để thu được **Định luật I Kepler** (quỹ đạo cônic: elip, parabol, hyperbol) và **Định luật III Kepler** ($$T^2 \propto a^3$$).

## Định luật II Newton trong Tọa độ Cực

Xét một vật khối lượng $$m$$ chuyển động trong mặt phẳng $$xy$$ dưới tác dụng của **lực xuyên tâm** (central force) luôn hướng dọc theo đường nối từ gốc tọa độ $$O$$ tới vị trí vật và có độ lớn chỉ phụ thuộc khoảng cách $$r$$:

$$\mathbf{F}(r, \theta) = f(r)\,\mathbf{e}_1,$$

trong đó hai vectơ đơn vị trực chuẩn tại góc cực $$\theta$$ là:

$$\mathbf{e}_1 = \cos\theta\,\mathbf{i} + \sin\theta\,\mathbf{j}, \qquad \mathbf{e}_2 = -\sin\theta\,\mathbf{i} + \cos\theta\,\mathbf{j}.$$

Lấy đạo hàm theo thời gian $$t$$ (dùng quy tắc dây chuyền với $$\frac{d\mathbf{e}_1}{d\theta} = \mathbf{e}_2$$ và $$\frac{d\mathbf{e}_2}{d\theta} = -\mathbf{e}_1$$):

$$\mathbf{e}_1' = \theta'\mathbf{e}_2, \qquad \mathbf{e}_2' = -\theta'\mathbf{e}_1.$$

Với vectơ vị trí $$\mathbf{r} = r\mathbf{e}_1$$, ta tính lần lượt vận tốc và gia tốc:

$$\mathbf{r}' = r'\mathbf{e}_1 + r\theta'\mathbf{e}_2,$$

$$\mathbf{r}'' = \bigl(r'' - r(\theta')^2\bigr)\mathbf{e}_1 + \bigl(r\theta'' + 2 r'\theta'\bigr)\mathbf{e}_2.$$

Thay vào định luật II Newton $$m\mathbf{r}'' = f(r)\mathbf{e}_1$$ và đồng nhất thành phần theo $$\mathbf{e}_1, \mathbf{e}_2$$, ta thu được hệ hai phương trình cơ bản (Trench, (6.4.6)–(6.4.7)):

$$m\bigl(r'' - r(\theta')^2\bigr) = f(r) \tag{1}$$

$$r\theta'' + 2 r'\theta' = 0. \tag{2}$$

## Bảo toàn Mômen Động lượng và Định luật II Kepler

Nhân hai vế phương trình (2) với $$r$$ ta nhận ra ngay đạo hàm của tích:

$$r^2 \theta'' + 2 r r'\theta' = \frac{d}{dt}\bigl(r^2 \theta'\bigr) = 0 \implies r^2 \theta' = h \quad (\text{hằng số}). \tag{3}$$

Với điều kiện vectơ vị trí và vận tốc ban đầu không song song, ta có $$h = r(0)^2 \theta'(0) \ne 0$$ (nên góc $$\theta(t)$$ biến thiên đơn điệu và không bao giờ đổi chiều quay).

> **Định lý 6.4.1 (Định luật II Kepler — Luật Diện tích, Trench).**
> Vectơ vị trí nối tâm lực với vật chuyển động dưới bất kỳ lực xuyên tâm nào đều quét những diện tích bằng nhau trong những khoảng thời gian bằng nhau:
>
> $$A(t_1, t_2) = \frac{1}{2}\int_{\theta(t_1)}^{\theta(t_2)} r^2\,d\theta = \frac{1}{2}\int_{t_1}^{t_2} r^2 \theta'\,dt = \frac{h(t_2 - t_1)}{2}.$$

## Phép đổi biến Binet và Định luật I, III Kepler

Đặt $$u(\theta) = \frac{1}{r(\theta)}$$. Từ (3) ta có $$\theta' = h u^2$$. Dùng quy tắc dây chuyền theo $$\theta$$:

$$r' = -\frac{u'}{u^2} = -h\frac{u'}{\theta'} = -h\frac{du}{d\theta},$$

$$r'' = -h\frac{d}{dt}\!\left(\frac{du}{d\theta}\right) = -h\frac{d^2 u}{d\theta^2}\theta' = -h^2 u^2 \frac{d^2 u}{d\theta^2}.$$

Thay vào (1) rồi chia hai vế cho $$-m h^2 u^2$$, ta thu được **Phương trình Binet**:

$$\frac{d^2 u}{d\theta^2} + u = -\frac{1}{m h^2 u^2} f\!\left(\frac{1}{u}\right). \tag{4}$$

### Lực hấp dẫn nghịch đảo bình phương $$f(r) = -\frac{m k}{r^2}$$ (với $$k = GM > 0$$)

Thay $$f(1/u) = -m k u^2$$ vào (4), nhân tử $$u^2$$ triệt tiêu hoàn toàn! Phương trình phi tuyến lập tức trở thành **phương trình tuyến tính cấp hai hệ số hằng**:

$$\frac{d^2 u}{d\theta^2} + u = \frac{k}{h^2}. \tag{5}$$

Nghiệm tổng quát của (5) là tổng nghiệm thuần nhất (dao động điều hòa) và nghiệm riêng hằng số $$u_p = \frac{k}{h^2}$$:

$$u(\theta) = A\cos(\theta - \phi) + \frac{k}{h^2} \quad (A \ge 0).$$

Nghịch đảo lại để tìm $$r(\theta) = 1/u(\theta)$$, đặt $$\rho = \frac{h^2}{k}$$ (bán thông số tiêu) và $$e = \frac{A h^2}{k} \ge 0$$ (tâm sai):

$$r(\theta) = \frac{\rho}{1 + e\cos(\theta - \phi)}. \tag{6}$$

| Tâm sai $$e$$ | Hình dạng quỹ đạo cônic | Trạng thái năng lượng |
|---|---|---|
| $$e = 0$$ | Đường tròn bán kính $$\rho$$ | Quỹ đạo tròn kín |
| $$0 < e < 1$$ | **Elip** có một tiêu điểm tại gốc $$O$$ (**Định luật I Kepler**) | Bị ràng buộc ($$E < 0$$) |
| $$e = 1$$ | Parabol (thoát khỏi trường hấp dẫn với vận tốc tới hạn) | Vận tốc thoát ($$E = 0$$) |
| $$e > 1$$ | Hyperbol (bay sượt qua tâm hấp dẫn) | Không bị ràng buộc ($$E > 0$$) |

### Định luật III Kepler (Chu kỳ quỹ đạo elip)

Với quỹ đạo elip ($$0 \le e < 1$$), bán trục lớn $$a = \frac{\rho}{1 - e^2}$$ và bán trục nhỏ $$b = a\sqrt{1 - e^2} = \sqrt{a\rho}$$. Diện tích toàn phần của elip là $$\pi a b$$. Theo Định luật II Kepler, thời gian quay hết một vòng (chu kỳ $$T$$) thỏa mãn $$\pi a b = \frac{\lvert h \rvert T}{2}$$. Bình phương hai vế và thay $$\rho = \frac{h^2}{k}$$:

$$T^2 = \frac{4\pi^2 a^2 b^2}{h^2} = \frac{4\pi^2 a^2 (a\rho)}{k\rho} = \frac{4\pi^2}{GM}\,a^3.$$

Bình phương chu kỳ quỹ đạo tỷ lệ thuận với lập phương bán trục lớn!

## Ví dụ được giải chi tiết

### Ví dụ 1: Xác định loại quỹ đạo vệ tinh từ điều kiện phóng tại cận điểm

Một vệ tinh được phóng theo phương tiếp tuyến ($$r'(0) = 0$$) ở khoảng cách $$r(0) = r_0$$ tính từ tâm Trái Đất với vận tốc ngang $$v_0$$. Tìm phương trình quỹ đạo $$r(\theta)$$ và điều kiện của $$v_0$$ để quỹ đạo là đường tròn, elip hay parabol.

**Bước 1 — Tính hằng số $$h$$ và điều kiện ban đầu cho $$u(\theta)$$:**
Chọn trục cực sao cho $$\theta(0) = 0$$. Vì $$v_0 = r_0 \theta'(0)$$, ta có:

$$h = r_0^2 \theta'(0) = r_0 v_0.$$

Tại $$\theta = 0$$: $$u(0) = \frac{1}{r_0}$$ và $$u'(0) = -\frac{r'(0)}{h} = 0$$.

**Bước 2 — Giải phương trình Binet (5):**
Nghiệm tổng quát $$u(\theta) = C_1\cos\theta + C_2\sin\theta + \frac{k}{h^2}$$.
- Từ $$u'(0) = 0 \implies C_2 = 0$$.
- Từ $$u(0) = \frac{1}{r_0} \implies C_1 = \frac{1}{r_0} - \frac{k}{r_0^2 v_0^2}$$.

Do đó:

$$r(\theta) = \frac{r_0^2 v_0^2 / k}{1 + \left(\frac{r_0 v_0^2}{k} - 1\right)\cos\theta}.$$

**Bước 3 — Phân loại theo vận tốc phóng $$v_0$$ (đặt $$v_c = \sqrt{k/r_0}$$ là vận tốc vũ trụ cấp 1):**
- $$v_0 = v_c$$: $$e = 0$$ $$\to$$ **đường tròn** bán kính $$r_0$$.
- $$v_c < v_0 < \sqrt{2}\,v_c$$: $$0 < e < 1$$ $$\to$$ **elip** với $$r_0$$ là cận điểm.
- $$v_0 = \sqrt{2}\,v_c$$: $$e = 1$$ $$\to$$ **parabol** (đúng bằng vận tốc vũ trụ cấp 2 — vận tốc thoát!).
- $$v_0 > \sqrt{2}\,v_c$$: $$e > 1$$ $$\to$$ **hyperbol**.

### Ví dụ 2: Bài toán ngược — Tìm định luật lực từ quỹ đạo xoắn ốc

Một hạt khối lượng $$m$$ chuyển động dưới lực xuyên tâm theo quỹ đạo xoắn ốc nghịch đảo $$r(\theta) = \frac{1}{a\theta}$$ ($$a > 0$$). Tìm biểu thức của lực $$f(r)$$.

**Giải:** Đặt $$u(\theta) = \frac{1}{r(\theta)} = a\theta$$. Ta có $$\frac{d^2 u}{d\theta^2} = 0$$. Thay vào phương trình Binet (4):

$$0 + u = -\frac{1}{m h^2 u^2} f(1/u) \implies f(1/u) = -m h^2 u^3.$$

Đổi lại theo $$r = 1/u$$:

$$f(r) = -\frac{m h^2}{r^3}.$$

Quỹ đạo xoắn ốc $$r = \frac{1}{a\theta}$$ đòi hỏi một **lực hút tỷ lệ nghịch lập phương khoảng cách**.

## Ứng dụng thực tế

- **Cơ học thiên thể & Điều hướng vệ tinh:** Chuyển quỹ đạo Hohmann giữa hai quỹ đạo tròn dùng một nửa elip chuyển tiếp, tính trực tiếp từ công thức cận điểm/viễn điểm (6).
- **Tán xạ Rutherford:** Hạt alpha mang điện tích dương bị đẩy bởi hạt nhân theo lực Coulomb $$f(r) = +\frac{mk}{r^2}$$ cho quỹ đạo hyperbol — thí nghiệm lịch sử phát hiện ra hạt nhân nguyên tử.

## Bài tập tự luyện (5 bậc)

### Bậc 1 (Nhận biết)
Tại sao Định luật II Kepler (diện tích quét đều) đúng cho **mọi** lực xuyên tâm $$f(r)$$, trong khi Định luật I Kepler (quỹ đạo elip có tâm lực ở tiêu điểm) chỉ đúng cho lực nghịch đảo bình phương?

<details markdown="1">
<summary>Xem lời giải</summary>

Định luật II Kepler chỉ cần phương trình thành phần góc $$r\theta'' + 2r'\theta' = 0$$ (vì lực xuyên tâm không có thành phần tiếp tuyến theo $$\mathbf{e}_2$$), hoàn toàn độc lập với biểu thức $$f(r)$$. Ngược lại, phương trình tuyến tính $$u'' + u = \text{const}$$ chỉ xảy ra khi $$f(1/u) \propto u^2$$, tức $$f(r) \propto 1/r^2$$.

</details>

### Bậc 2 (Thông hiểu)
Một hành tinh quay quanh Mặt Trời theo quỹ đạo elip có khoảng cách cận nhật $$r_{\min} = 0{,}8\text{ AU}$$ và viễn nhật $$r_{\max} = 1{,}2\text{ AU}$$. Tính bán trục lớn $$a$$, tâm sai $$e$$ và chu kỳ $$T$$ (tính theo năm Trái Đất).

<details markdown="1">
<summary>Xem lời giải</summary>

Ta có $$a = \frac{r_{\min} + r_{\max}}{2} = 1{,}0\text{ AU}$$ và $$e = \frac{r_{\max} - r_{\min}}{r_{\max} + r_{\min}} = \frac{0{,}4}{2{,}0} = 0{,}2$$. Theo Định luật III Kepler ($$T^2 = a^3$$ tính theo năm và AU), chu kỳ là $$T = 1{,}0^{3/2} = 1{,}0\text{ năm}$$.

</details>

### Bậc 3 (Vận dụng)
Dùng phương trình Binet để tìm định luật lực xuyên tâm $$f(r)$$ tạo ra quỹ đạo đường tròn đi qua gốc tọa độ $$r(\theta) = 2R\cos\theta$$ ($$-\frac{\pi}{2} < \theta < \frac{\pi}{2}$$).

<details markdown="1">
<summary>Xem lời giải</summary>

Ta có $$u(\theta) = \frac{1}{2R}\sec\theta$$. Tính đạo hàm:
$$u' = \frac{1}{2R}\sec\theta\tan\theta, \qquad u'' = \frac{1}{2R}\bigl(\sec\theta\tan^2\theta + \sec^3\theta\bigr) = \frac{1}{2R}\bigl(2\sec^3\theta - \sec\theta\bigr).$$
Suy ra $$u'' + u = \frac{1}{R}\sec^3\theta = 8 R^2 u^3$$.
Từ phương trình Binet: $$f(1/u) = -m h^2 u^2(u'' + u) = -8 m h^2 R^2 u^5 \implies f(r) = -\frac{8 m h^2 R^2}{r^5}$$.

</details>

### Bậc 4 (Phân tích)
Xét lực xuyên tâm có thêm số hạng nhiễu loạn tương đối tính nhỏ $$f(r) = -\frac{mk}{r^2} - \frac{m\epsilon}{r^3}$$ với $$0 < \epsilon < h^2$$. Giải phương trình Binet và giải thích tại sao cận điểm của quỹ đạo elip bị **tiến động** (xoay chậm qua mỗi vòng quay).

<details markdown="1">
<summary>Xem lời giải</summary>

Phương trình Binet trở thành:

$$\frac{d^2 u}{d\theta^2} + \left(1 - \frac{\epsilon}{h^2}\right)u = \frac{k}{h^2}.$$

Đặt $$\omega = \sqrt{1 - \frac{\epsilon}{h^2}} < 1$$, nghiệm có dạng $$u(\theta) = A\cos(\omega\theta - \phi) + \frac{k}{h^2\omega^2}$$. Khoảng góc giữa hai lần cận điểm liên tiếp là $$\Delta\theta = \frac{2\pi}{\omega} > 2\pi$$, nên trục lớn của elip quay thêm một góc $$\Delta\theta - 2\pi > 0$$ sau mỗi chu kỳ (hiện tượng tiến động cận nhật).

</details>

### Bậc 5 (Thử thách mở)
Một vệ tinh đang bay trên quỹ đạo tròn bán kính $$r_1$$ quanh Trái Đất muốn chuyển lên quỹ đạo tròn đồng phẳng bán kính $$r_2 > r_1$$ bằng quỹ đạo chuyển tiếp elip Hohmann tiếp xúc với cả hai đường tròn (cận điểm tại $$r_1$$, viễn điểm tại $$r_2$$). Hãy tính tổng độ biến thiên vận tốc $$\Delta v_1 + \Delta v_2$$ cần thiết theo $$GM, r_1, r_2$$ và thời gian bay nửa vòng elip chuyển tiếp.

## Tóm tắt dễ nhớ

- **Hệ cực lực xuyên tâm:** $$m(r'' - r(\theta')^2) = f(r)$$ và $$r^2\theta' = h$$ (**Định luật II Kepler**).
- **Phương trình Binet ($$u = 1/r$$):** $$\frac{d^2 u}{d\theta^2} + u = -\frac{1}{m h^2 u^2} f(1/u)$$.
- **Lực hấp dẫn ($$f = -mk/r^2$$):** $$u'' + u = \frac{k}{h^2} \implies r = \frac{\rho}{1 + e\cos(\theta - \phi)}$$ (**Định luật I Kepler**) và $$T^2 = \frac{4\pi^2}{GM}a^3$$ (**Định luật III Kepler**).

## Tài liệu tham khảo

- Trench, W. F. (2013). *Elementary Differential Equations with Boundary Value Problems*, Section 6.4: Motion Under a Central Force, pp. 296–304. [Truy cập bản PDF mở](https://facultyweb.kennesaw.edu/lritter/ElementaryDiffEq_Trench.pdf).
