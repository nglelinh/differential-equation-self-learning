---
layout: post
title: "02-14 Phương trình Tự trị Cấp hai và Hệ Bảo toàn"
chapter: '02'
order: 14
owner: Course Team
lang: vi
categories:
- chapter02
lesson_type: required
---

Một con lắc đơn dao động với biên độ lớn thỏa mãn phương trình phi tuyến $$y'' + \frac{g}{L}\sin y = 0$$. Phương trình này không giải được bằng hàm sơ cấp theo thời gian $$t$$, nhưng lại có một bí mật tuyệt đẹp: biến thời gian $$t$$ không xuất hiện tường minh ở bất kỳ đâu! Nhờ phép đổi biến vận tốc–vị trí $$v = y'$$, ta biến phương trình cấp hai phi tuyến thành phương trình cấp một trên **mặt phẳng pha Poincaré $$(y, v)$$**, qua đó đọc trọn vẹn chuyển động (dao động tuần hoàn, đường phân ly, điểm yên ngựa và bảo toàn cơ năng) mà không cần giải tường minh $$y(t)$$ (theo Trench, Mục 4.4).

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

1. Nhận diện phương trình vi phân cấp hai tự trị $$y'' = F(y, y')$$ và quy về phương trình mặt phẳng pha cấp một $$v\frac{dv}{dy} = F(y, v)$$.
2. Thiết lập **định luật bảo toàn năng lượng** $$\frac{1}{2}v^2 + P(y) = E$$ cho hệ bảo toàn $$y'' + p(y) = 0$$.
3. Phân tích dáng điệu nghiệm của con lắc phi tuyến không cản và có cản (dao động quanh vị trí cân bằng bền, đường phân ly *separatrix*, quay tròn liên tục).
4. Phân loại điểm cân bằng $$(y_0, 0)$$ dựa vào hình dạng hố thế năng $$P(y)$$ (cực tiểu địa phương $$\to$$ tâm bền; cực đại địa phương $$\to$$ điểm yên ngựa không bền).

## Phương trình Mặt phẳng Pha Poincaré

> **Định nghĩa (Phương trình tự trị cấp hai).**
> Phương trình vi phân cấp hai có dạng
>
> $$y'' = F(y, y') \tag{1}$$
>
> trong đó $$F$$ không phụ thuộc tường minh vào biến độc lập $$t$$, được gọi là **phương trình tự trị**.

Đặt vận tốc $$v = y' = \frac{dy}{dt}$$. Theo quy tắc dây chuyền:

$$y'' = \frac{dv}{dt} = \frac{dv}{dy}\frac{dy}{dt} = v\frac{dv}{dy}.$$

Thay vào (1), ta thu được **phương trình mặt phẳng pha tương đương**:

$$v\frac{dv}{dy} = F(y, v). \tag{2}$$

Mặt phẳng $$(y, v)$$ được gọi là **mặt phẳng pha Poincaré**. Với mỗi nghiệm $$y(t)$$ của (1), đường cong tham số $$(y(t), y'(t))$$ vẽ nên một **quỹ đạo pha** (trajectory) di chuyển sang phải ở nửa mặt phẳng trên ($$v > 0$$) và sang trái ở nửa mặt phẳng dưới ($$v < 0$$).

## Hệ Bảo toàn và Hàm Thế năng

Trong cơ học cổ điển, một hạt khối lượng $$m$$ chịu lực phục hồi chỉ phụ thuộc vị trí $$-m\,p(y)$$ và lực cản $$-m\,q(y, y')y'$$ tuân theo phương trình:

$$y'' + q(y, y')y' + p(y) = 0. \tag{3}$$

Khi không có lực cản ($$q \equiv 0$$), hệ gọi là **hệ bảo toàn** (undamped / conservative system):

$$y'' + p(y) = 0 \iff v\frac{dv}{dy} + p(y) = 0. \tag{4}$$

> **Định lý (Bảo toàn cơ năng — Trench, Mục 4.4).**
> Gọi $$P(y) = \int p(y)\,dy$$ là một nguyên hàm của $$p(y)$$ (hàm *thế năng* trên đơn vị khối lượng). Khi đó dọc theo mọi quỹ đạo của $$y'' + p(y) = 0$$, tổng cơ năng toàn phần là hằng số:
>
> $$E(y, v) = \frac{1}{2}v^2 + P(y) = c.$$
>
> Các quỹ đạo pha chính là các đường đồng mức $$v = \pm\sqrt{2(c - P(y))}$$, hoàn toàn đối xứng qua trục hoành $$Oy$$ (trục $$v = 0$$).

### Đọc chân dung pha từ đồ thị thế năng $$P(y)$$

- **Điểm cân bằng:** Nghiệm $$y_0$$ của $$p(y_0) = 0$$ ứng với điểm dừng $$(y_0, 0)$$ (cực trị của $$P(y)$$).
- **Đáy hố thế ($$P'(y_0) = 0, P''(y_0) > 0$$):** Các đường mức gần $$(y_0, 0)$$ là vòng kín đồng tâm $$\to$$ **tâm** (center), tương ứng dao động tuần hoàn bền.
- **Đỉnh đồi thế ($$P'(y_0) = 0, P''(y_0) < 0$$):** Quỹ đạo đi vào rồi bật ra theo hai nhánh cắt nhau $$\to$$ **điểm yên ngựa** (saddle), không bền. Các quỹ đạo đi qua đỉnh yên ngựa gọi là **đường phân ly** (*separatrix*), ngăn cách vùng dao động bị giam trong hố thế với vùng chuyển động vượt rào.

### Khi có lực cản ($$q(y, v) > 0$$)

Tính đạo hàm theo thời gian của cơ năng $$E(t) = \frac{1}{2}v^2 + P(y)$$:

$$\frac{dE}{dt} = v y'' + p(y) v = v\bigl(-q(y, v)v - p(y)\bigr) + p(y)v = -q(y, v)\,v^2 \le 0.$$

Cơ năng luôn giảm đơn điệu dọc theo chuyển động! Do đó quỹ đạo pha không thể khép kín mà **xoắn ốc đi vào** đáy hố thế (điểm cân bằng bền tiệm cận).

## Những ngộ nhận thường gặp

- **Nhầm lẫn chiều chuyển động trên mặt phẳng pha:** Khi $$v > 0$$ thì $$\frac{dy}{dt} > 0$$ nên quỹ đạo **luôn đi từ trái sang phải** ở nửa trên ($$v > 0$$) và **từ phải sang trái** ở nửa dưới ($$v < 0$$), bất kể dạng của $$p(y)$$.
- **Quên rằng $$v = 0$$ không tự động suy ra $$y' \equiv 0$$:** Tại điểm cắt trục hoành $$v = 0$$ với $$p(y) \ne 0$$, quỹ đạo cắt **vuông góc** trục $$y$$ (vì $$\frac{dv}{dy} = -\frac{p(y)}{v} \to \infty$$) và đổi chiều chuyển động.

## Ví dụ được giải chi tiết

### Ví dụ 1: Con lắc đơn phi tuyến không cản (Trench, Ví dụ 4.4.2)

Xét phương trình con lắc không cản (chọn đơn vị $$\frac{g}{L} = 1$$):

$$y'' + \sin y = 0.$$

**Bước 1 — Phương trình bảo toàn năng lượng:**
Với $$p(y) = \sin y$$, chọn thế năng $$P(y) = \int_0^y \sin s\,ds = 1 - \cos y \ge 0$$. Cơ năng bảo toàn là:

$$\frac{1}{2}v^2 + (1 - \cos y) = E \implies v = \pm\sqrt{2(E - 1 + \cos y)}.$$

**Bước 2 — Điểm cân bằng:**
$$\sin y = 0 \implies y = k\pi$$ ($$k \in \mathbb{Z}$$).
- Tại $$y = 2n\pi$$ (treo thẳng xuống): $$P''(2n\pi) = \cos(2n\pi) = 1 > 0$$ $$\to$$ **tâm** (cân bằng bền).
- Tại $$y = (2n+1)\pi$$ (dựng ngược lên trên): $$P''((2n+1)\pi) = -1 < 0$$ $$\to$$ **điểm yên ngựa** (cân bằng không bền), mức năng lượng ngưỡng $$E_{\text{crit}} = 1 - \cos\pi = 2$$.

**Bước 3 — Ba chế độ chuyển động theo năng lượng $$E$$:**
1. **$$0 < E < 2$$ (Dao động tuần hoàn):** Quỹ đạo là đường cong khép kín quanh $$(2n\pi, 0)$$; con lắc đung đưa qua lại với biên độ $$\lvert y \rvert \le \arccos(1 - E) < \pi$$.
2. **$$E = 2$$ (Đường phân ly — Separatrix):** $$v = \pm\sqrt{2(1 + \cos y)} = \pm 2\cos\frac{y}{2}$$. Con lắc tiến tiệm cận lên đỉnh $$y = \pm\pi$$ khi $$t \to \infty$$ mà không bao giờ dừng lại ở thời gian hữu hạn.
3. **$$E > 2$$ (Quay tròn liên tục):** $$v$$ không bao giờ triệt tiêu; con lắc quay vòng qua đỉnh liên tục theo một chiều cố định.

### Ví dụ 2: Dao động phi tuyến có hai hố thế (Phương trình Duffing)

Khảo sát mặt phẳng pha của hệ bảo toàn:

$$y'' - y + y^3 = 0.$$

**Bước 1 — Hàm thế năng và cơ năng:**
Ta có $$p(y) = y^3 - y$$, nên thế năng là:

$$P(y) = \int (y^3 - y)\,dy = \frac{y^4}{4} - \frac{y^2}{2}.$$

Phương trình quỹ đạo pha:

$$\frac{1}{2}v^2 + \frac{y^4}{4} - \frac{y^2}{2} = E.$$

**Bước 2 — Điểm cân bằng:**
Giải $$p(y) = y(y^2 - 1) = 0$$ được 3 điểm cân bằng:
- $$y = 0$$: $$P(0) = 0$$, $$P''(0) = -1 < 0$$ $$\to$$ **điểm yên ngựa** (đỉnh đồi ở giữa).
- $$y = \pm 1$$: $$P(\pm 1) = -\frac{1}{4}$$, $$P''(\pm 1) = 2 > 0$$ $$\to$$ hai **tâm** (hai đáy hố thế đối xứng).

**Bước 3 — Đường phân ly hình số 8:**
Tại $$E = P(0) = 0$$, ta thu được đường phân ly:

$$v^2 = y^2 - \frac{y^4}{2} = y^2\!\left(1 - \frac{y^2}{2}\right),$$

có dạng **hình số 8 (homoclinic loops)** nối điểm yên ngựa $$(0,0)$$ với chính nó, bao quanh hai hố thế $$y = -1$$ và $$y = 1$$. Với $$-\frac{1}{4} < E < 0$$, hạt bị giam dao động trong một trong hai hố; với $$E > 0$$, hạt dao động lớn trùm qua cả hai hố.

### Ví dụ 3: Giải tường minh một phương trình tự trị có vận tốc bậc hai

Giải bài toán giá trị ban đầu:

$$y'' = \frac{(y')^2}{y}, \qquad y(0) = 1, \quad y'(0) = 2.$$

**Giải:** Đặt $$v = y'$$ thì $$y'' = v\frac{dv}{dy}$$. Phương trình trở thành:

$$v\frac{dv}{dy} = \frac{v^2}{y}.$$

Vì $$v(0) = 2 \ne 0$$, chia hai vế cho $$v$$ và tách biến:

$$\frac{dv}{v} = \frac{dy}{y} \implies \ln\lvert v \rvert = \ln\lvert y \rvert + C_1 \implies v = k y.$$

Từ điều kiện đầu $$y(0) = 1, v(0) = 2$$ suy ra $$k = 2$$, tức $$y' = 2y$$. Tích phân lần hai với $$y(0) = 1$$:

$$y(t) = e^{2t}.$$

## Ứng dụng thực tế

- **Cơ học kết cấu & Rung động phi tuyến:** Phương trình Duffing mô tả dầm đàn hồi bị nén dọc trục (buckling) có hai trạng thái uốn ổn định đối xứng.
- **Vật lý plasma và quang học phi tuyến:** Phương trình con lắc phi tuyến mô tả sự giam giữ hạt tích điện trong sóng điện từ và tiếp giáp Josephson trong mạch siêu dẫn (qubit siêu dẫn).
- **Kỹ thuật hàng không vũ trụ:** Tính vận tốc thoát và quỹ đạo rơi tự do trong trường hấp dẫn thay đổi theo khoảng cách $$y'' = -\frac{GM}{(R+y)^2}$$ (Trench, Mục 4.3–4.4).

## Bài tập tự luyện (5 bậc)

### Bậc 1 (Nhận biết)
Đưa phương trình tự trị $$y'' + 4y^3 = 0$$ về phương trình cấp một trên mặt phẳng pha $$(y, v)$$ và viết biểu thức bảo toàn năng lượng $$E(y, v)$$.

<details markdown="1">
<summary>Xem lời giải</summary>

Đặt $$v = y'$$, ta có $$v\frac{dv}{dy} + 4y^3 = 0$$. Tích phân hai vế thu được:

$$\frac{1}{2}v^2 + y^4 = E.$$

</details>

### Bậc 2 (Thông hiểu)
Tìm tất cả các điểm cân bằng của $$y'' + y(y - 2) = 0$$ và phân loại chúng (tâm hay điểm yên ngựa).

<details markdown="1">
<summary>Xem lời giải</summary>

Ta có $$p(y) = y^2 - 2y$$, nên $$P'(y) = p(y) = 0 \implies y = 0$$ hoặc $$y = 2$$.
Tính $$P''(y) = p'(y) = 2y - 2$$:
- Tại $$y = 0$$: $$P''(0) = -2 < 0$$ $$\to$$ **điểm yên ngựa** (không bền).
- Tại $$y = 2$$: $$P''(2) = 2 > 0$$ $$\to$$ **tâm** (bền).

</details>

### Bậc 3 (Vận dụng)
Giải bài toán giá trị ban đầu tự trị $$y'' = 2 y y'$$ với $$y(0) = 1, y'(0) = 1$$.

<details markdown="1">
<summary>Xem lời giải</summary>

Đặt $$v = y'$$: $$v\frac{dv}{dy} = 2yv \implies \frac{dv}{dy} = 2y \implies v = y^2 + C$$.
Tại $$t = 0$$: $$1 = 1^2 + C \implies C = 0$$, nên $$\frac{dy}{dt} = y^2$$.
Tách biến: $$-y^{-1} = t + K$$. Với $$y(0) = 1$$ suy ra $$K = -1$$, do đó:

$$y(t) = \frac{1}{1 - t} \quad (t < 1).$$

</details>

### Bậc 4 (Phân tích)
Xét hệ bảo toàn $$y'' + y - y^2 = 0$$. Tìm phương trình đường phân ly đi qua điểm yên ngựa $$(1, 0)$$ và xác định điểm cực tiểu $$y_{\min}$$ mà quỹ đạo trên đường phân ly đạt tới.

<details markdown="1">
<summary>Xem lời giải</summary>

Thế năng $$P(y) = \frac{y^2}{2} - \frac{y^3}{3}$$. Điểm cân bằng: $$y = 0$$ (tâm, $$P(0) = 0$$) và $$y = 1$$ (yên ngựa, $$P(1) = \frac{1}{6}$$).
Đường phân ly ứng với mức năng lượng $$E = \frac{1}{6}$$:

$$\frac{1}{2}v^2 + \frac{y^2}{2} - \frac{y^3}{3} = \frac{1}{6} \implies v^2 = \frac{1}{3}(2y^3 - 3y^2 + 1) = \frac{1}{3}(y - 1)^2(2y + 1).$$

Đặt $$v = 0$$, ngoài nghiệm kép $$y = 1$$ ta được nghiệm đơn $$y_{\min} = -\frac{1}{2}$$.

</details>

### Bậc 5 (Thử thách mở)
Với con lắc phi tuyến có ma sát nhớt $$y'' + c y' + \sin y = 0$$ ($$c > 0$$), hãy chứng minh rằng cơ năng $$E(t) = \frac{1}{2}(y')^2 + (1 - \cos y)$$ thỏa mãn $$\frac{dE}{dt} = -c(y')^2 \le 0$$. Tại sao ta vẫn cần kiểm tra thêm (theo nguyên lý bất biến LaSalle) để kết luận con lắc không thể dừng vĩnh viễn ở một điểm $$y \notin \pi\mathbb{Z}$$ dù $$\frac{dE}{dt} = 0$$ mỗi khi $$y' = 0$$?

## Tóm tắt dễ nhớ

- **Quy về cấp một:** $$y'' = F(y, y') \xrightarrow{v = y'} v\frac{dv}{dy} = F(y, v)$$.
- **Hệ bảo toàn $$y'' + p(y) = 0$$:** Bảo toàn cơ năng $$\frac{1}{2}v^2 + P(y) = E$$ với $$P'(y) = p(y)$$.
- **Phân loại cân bằng:** $$P''(y_0) > 0 \to$$ tâm bền; $$P''(y_0) < 0 \to$$ yên ngựa không bền.
- **Lực cản dương $$q > 0$$:** $$\frac{dE}{dt} = -q v^2 \le 0$$, quỹ đạo xoắn ốc về đáy hố thế.

## Tài liệu tham khảo

- Trench, W. F. (2013). *Elementary Differential Equations with Boundary Value Problems*, Section 4.4: Autonomous Second Order Equations, pp. 162–178. [Truy cập bản PDF mở](https://facultyweb.kennesaw.edu/lritter/ElementaryDiffEq_Trench.pdf).
