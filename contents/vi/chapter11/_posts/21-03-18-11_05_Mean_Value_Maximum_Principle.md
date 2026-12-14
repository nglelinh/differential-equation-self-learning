---
layout: post
title: "Tính Chất Trung Bình và Cực Đại"
chapter: '11'
order: 5
owner: Lê Minh Hoàng
lang: vi
categories:
- chapter11
lesson_type: required
---

![21 03 18 11 05 Mean Value Maximum Principle]({{ site.imgurl }}/chapter_img/chapter11/05_mean_value_maximum_principle.svg)

Không cần giải ra một công thức nghiệm nào, chỉ nhìn vào bốn ký tự $$\Delta u = 0$$ ta đã có thể tuyên bố chắc nịch hai định luật thép: nhiệt độ tại tâm bất kỳ hình cầu nào luôn bằng **đúng trung bình cộng** nhiệt độ trên mặt cầu bao quanh nó, và điểm nóng nhất hay lạnh nhất của cả căn phòng cân bằng nhiệt **chỉ có thể nằm trên tường biên** chứ không bao giờ lơ lửng giữa phòng! Hai tính chất tưởng giản dị ấy—Tính chất Trung bình và Nguyên lý Cực đại—lại là vũ khí sắc bén nhất để chứng minh tính duy nhất và ổn định nghiệm của PDE elliptic.

## Kiến thức cần nhớ: Bốn phần chính của Tính chất Trung bình & Nguyên lý Cực đại

1. **Tính chất Giá trị Trung bình (Mean Value Property — MVP)**:
   Với mọi hình cầu $$B(x_0, r) \subset \Omega$$, hàm điều hòa $$u$$ thỏa mãn $$u(x_0) = \frac{1}{|\partial B|}\int_{\partial B(x_0, r)} u\,dS = \frac{1}{|B|}\int_{B(x_0, r)} u\,dx$$. Đáng kinh ngạc hơn: tính chất này là **điều kiện cần và đủ** để một hàm liên tục là hàm điều hòa!
2. **Nguyên lý Cực đại Yếu và Mạnh**:
   - *Yếu*: $$\max_{\bar{\Omega}} u = \max_{\partial\Omega} u$$ và $$\min_{\bar{\Omega}} u = \min_{\partial\Omega} u$$.
   - *Mạnh*: Nếu miền $$\Omega$$ liên thông và $$u$$ đạt cực đại (hoặc cực tiểu) tại một **điểm trong**, thì $$u$$ buộc phải là **hằng số trên toàn miền $$\Omega$$**.
3. **Hệ quả tức thì: Tính duy nhất và Phụ thuộc liên tục vào Dữ liệu biên**:
   Nếu $$u_1, u_2$$ có cùng dữ liệu biên thì $$w = u_1 - u_2$$ điều hòa với $$w|_{\partial\Omega} = 0 \implies w \equiv 0$$. Tổng quát hơn, $$\|u_1 - u_2\|_{L^\infty(\Omega)} \le \|g_1 - g_2\|_{L^\infty(\partial\Omega)}$$: sai số biên không bao giờ bị khuếch đại vào bên trong!
4. **Định lý Liouville và Bất đẳng thức Harnack**:
   Từ MVP suy ra ngay Định lý Liouville (mọi hàm điều hòa bị chặn trên toàn $$\mathbb{R}^n$$ đều là hằng số) và Bất đẳng thức Harnack (hàm điều hòa dương không thể dao động quá mạnh giữa hai điểm gần nhau).

## Mục tiêu

Bài học này trình bày hai tính chất định tính quan trọng của hàm điều hòa: tính chất giá trị trung bình và nguyên lý cực đại. Sau bài học, sinh viên cần hiểu vì sao giá trị của một hàm điều hòa tại một điểm bằng trung bình của nó xung quanh điểm đó, nắm được hệ quả rằng hàm điều hòa không thể có cực đại hay cực tiểu chặt bên trong miền trừ khi là hàm hằng, và biết dùng nguyên lý cực đại để chứng minh tính duy nhất của nghiệm bài toán Dirichlet.

## Kiến thức nền

Sinh viên cần nắm phương trình Laplace, trực giác về trạng thái cân bằng không nguồn và khái niệm bài toán biên. Đây là bài lý thuyết phần chính của chương vì nó mô tả hành vi đặc trưng của hàm điều hòa mà không cần đến công thức nghiệm tường minh.

## Dẫn nhập

### Video ngắn: Tính Chất Trung Bình & Nguyên Lý Cực Đại Elliptic

<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:10px;background:#050508;" src="{{ site.baseurl }}/public/videos/reels/de-1105-mean-value-max.mp4"></video>

Video dài khoảng 22 giây (phong cách 3D phát sáng + nhạc nền nhẹ nhàng): giá trị tại tâm bằng trung bình trên vòng tròn bảo đảm tính duy nhất nghiệm.

Điều làm hàm điều hòa trở nên đặc biệt không chỉ là phương trình $$ \Delta u=0 $$, mà là những tính chất định tính chặt chẽ đi kèm. Một trong số đó là giá trị tại một điểm không tồn tại độc lập, mà bằng trung bình các giá trị xung quanh nó. Từ tính chất này suy ra ngay rằng nghiệm điều hòa khác hằng không thể tự tạo ra đỉnh cực đại hay đáy cực tiểu bên trong miền.

Tại đây, trực giác về trạng thái cân bằng trở thành phát biểu toán học chính xác. Khi không có nguồn bên trong miền, không có cơ chế nào để đẩy giá trị nghiệm lên cực đại cục bộ hay kéo xuống cực tiểu cục bộ bên trong; mọi giá trị bên trong đều bị ràng buộc bởi lân cận và cuối cùng bởi dữ liệu trên biên.


### Giải thích: Kiểm chứng trực tiếp cả MVP lẫn Nguyên lý Cực đại trên một đĩa đóng

Xét hàm điều hòa $$u(x, y) = x^2 - y^2 + 3$$ trên đĩa đóng $$\bar{D}: x^2 + y^2 \le 4$$ (bán kính $$R = 2$$):
1. **Kiểm tra Tính chất Trung bình trên đường tròn biên $$r = 2$$**:
   Thay $$x = 2\cos\theta$$, $$y = 2\sin\theta$$:
   $$u(2\cos\theta, 2\sin\theta) = 4(\cos^2\theta - \sin^2\theta) + 3 = 4\cos(2\theta) + 3.$$
   Lấy trung bình trên $$[0, 2\pi]$$:
   $$\frac{1}{2\pi}\int_0^{2\pi} \big(4\cos(2\theta) + 3\big)\,d\theta = 0 + 3 = \mathbf{3} = u(0, 0)!$$
2. **Tìm cực đại và cực tiểu toàn cục mà không cần giải hệ đạo hàm**:
   Theo Nguyên lý Cực đại, ta chỉ cần nhìn biểu thức trên biên $$4\cos(2\theta) + 3$$:
   - **Cực đại**: $$4(1) + 3 = \mathbf{7}$$, đạt tại hai điểm biên $$(\pm 2, 0)$$.
   - **Cực tiểu**: $$4(-1) + 3 = \mathbf{-1}$$, đạt tại hai điểm biên $$(0, \pm 2)$$.
   Mọi điểm bên trong đĩa đều có giá trị nằm chặt trong khoảng $(-1, 7)$!
## Khái niệm theo ba cách

### Cách nhìn trực quan

Khi phân bố nhiệt độ đã đạt trạng thái ổn định không nguồn, nhiệt độ tại một điểm không thể cao hơn hẳn mọi điểm ngay xung quanh nó, vì nếu vậy nhiệt vẫn sẽ tiếp tục truyền đi và hệ chưa đạt cân bằng. Do đó, ở trạng thái điều hòa, giá trị tại mỗi điểm phải cân bằng với trung bình của vùng lân cận — đó là trực giác của tính chất giá trị trung bình.

### Cách nhìn hình ảnh

Hãy xét một màng đàn hồi mỏng được căng giữ theo đường biên. Nếu bề mặt có tính điều hòa, nó không thể tạo ra một đỉnh nhọn nằm hoàn toàn bên trong mà không có lực nâng từ phía dưới. Nếu tồn tại cực đại chặt bên trong miền, giá trị trung bình xung quanh điểm đó sẽ nhỏ hơn giá trị tại chính điểm đó, mâu thuẫn với tính chất giá trị trung bình. Lập luận này dẫn thẳng tới nguyên lý cực đại.

### Cách nhìn hình thức

Nếu $$ u $$ điều hòa trong miền $$ \Omega $$ và hình cầu $$ B_r(x_0)\subset \Omega $$, thì:

$$
u(x_0)=\frac{1}{\lvert B_r\rvert}\int_{B_r(x_0)}u(x)\,dx.
$$

Công thức tương tự cũng đúng với trung bình trên mặt cầu. Từ đó suy ra nguyên lý cực đại:

$$
\max_{\overline{\Omega}}u=\max_{\partial\Omega}u,
\qquad
\min_{\overline{\Omega}}u=\min_{\partial\Omega}u,
$$

với điều kiện $$ u $$ điều hòa trong $$ \Omega $$ và liên tục trên bao đóng $$ \overline{\Omega} $$ của miền bị chặn.

## Những ngộ nhận thường gặp

- "Tính chất giá trị trung bình chỉ là một kỹ thuật tính tích phân." Sai; nó phản ánh trực tiếp bản chất hình học của hàm điều hòa.
- "Nguyên lý cực đại có nghĩa là hàm điều hòa không thể nhận giá trị lớn." Không đúng; nguyên lý chỉ khẳng định cực trị phải đạt được trên biên nếu hàm không phải hàm hằng.
- "Nếu có cực đại bên trong miền thì chỉ là do hình dạng đặc biệt của đồ thị." Sai; cấu trúc của phương trình Laplace loại trừ khả năng này đối với hàm điều hòa khác hằng.
- "Tính duy nhất của bài toán Dirichlet phải chứng minh từ công thức nghiệm." Không cần thiết; nguyên lý cực đại cho phép chứng minh tính duy nhất một cách trực tiếp.

## Tiến trình học tập đề xuất

### Bước 1: Hiểu tính chất giá trị trung bình

Nắm vững phát biểu nền tảng về giá trị tại tâm hình cầu hoặc mặt cầu.

### Bước 2: Suy ra nguyên lý cực đại

Nhìn nhận nguyên lý cực đại như hệ quả trực tiếp từ tính chất giá trị trung bình thay vì một định lý tách rời.

### Bước 3: Áp dụng chứng minh tính duy nhất

Sử dụng nguyên lý cực đại cho hiệu của hai nghiệm của bài toán Dirichlet.

### Các checkpoint

- Sinh viên có giải thích được bằng lời vì sao giá trị tại tâm bằng trung bình các giá trị xung quanh hay không.
- Sinh viên có hiểu vì sao cực đại chặt bên trong miền không thể tồn tại đối với hàm điều hòa khác hằng hay không.
- Sinh viên có vận dụng được nguyên lý cực đại để chứng minh tính duy nhất của nghiệm hay không.

## Ví dụ được giải chi tiết

### Ví dụ 1: Hàm hằng

Nếu $$ u(x)\equiv C $$, hiển nhiên giá trị tại mọi điểm đều bằng trung bình trên mọi hình cầu xung quanh. Đây là trường hợp đơn giản nhất minh họa tính chất giá trị trung bình.

### Ví dụ 2: Hàm tuyến tính trong một chiều

Trong một chiều, $$ u''=0 $$ cho $$ u(x)=ax+b $$. Giá trị tại trung điểm của một đoạn thẳng đúng bằng trung bình cộng của giá trị tại hai đầu mút. Đây là phiên bản một chiều trực quan của tính chất giá trị trung bình.

### Ví dụ 3: Tính duy nhất của bài toán Dirichlet

Giả sử $$ u_1,\ u_2 $$ là hai nghiệm của cùng một bài toán Dirichlet cho phương trình Laplace. Đặt $$ w=u_1-u_2 $$, khi đó:

$$
\Delta w=0,
\qquad
w=0 \text{ trên } \partial\Omega.
$$

Theo nguyên lý cực đại, $$ \max_{\overline{\Omega}}w=0 $$ và $$ \min_{\overline{\Omega}}w=0 $$, suy ra $$ w\equiv 0 $$. Đây là ứng dụng trọng tâm của bài học.

### Ví dụ 4: Kiểm tra tính hợp lý của nghiệm số

Nếu một nghiệm số của bài toán Laplace với dữ liệu biên không âm lại xuất hiện giá trị âm bên trong miền, ta biết ngay phép tính hoặc sơ đồ số có sai sót. Ví dụ này nối trực tiếp lý thuyết định tính với tính toán số.

## Biên chính quy của bài toán Dirichlet

Nguyên lý cực đại cho ta **tính duy nhất** của bài toán Dirichlet

$$
\Delta u = 0 \ \text{trong } \Omega, \qquad u = g \ \text{trên } \partial\Omega,
$$

nhưng không nói gì về **sự tồn tại** của nghiệm cổ điển $$u \in C^2(\Omega)\cap C(\bar{\Omega})$$. Câu hỏi "nghiệm có thực sự chạm tới dữ liệu biên hay không?" phụ thuộc vào **hình học của biên** tại từng điểm. Đó là nội dung của khái niệm biên chính quy.

### Hàm rào và điểm biên chính quy

<div class="textbook-definition" markdown="1">
**Định nghĩa (Hàm rào, điểm biên chính quy).** Cho $$\Omega \subset \mathbb{R}^n$$ là miền bị chặn và $$\xi \in \partial\Omega$$. Một hàm $$w \in C(\bar{\Omega})$$ gọi là **hàm rào** (barrier) tại $$\xi$$ nếu

1. $$w$$ siêu điều hòa trong $$\Omega$$ (chẳng hạn $$w$$ điều hòa, hoặc $$\Delta w \le 0$$);
2. $$w(\xi) = 0$$ và $$w(x) > 0$$ với mọi $$x \in \bar{\Omega}\setminus\{\xi\}$$.

Điểm $$\xi$$ gọi là **điểm biên chính quy** nếu tồn tại hàm rào tại $$\xi$$. Biên $$\partial\Omega$$ gọi là **biên chính quy** nếu mọi điểm của nó đều chính quy.
</div>

Trực giác: hàm rào là một "cái phễu" điều hòa chạm đáy đúng tại $$\xi$$. Nhờ nó, ta kẹp được nghiệm Perron giữa $$g(\xi) \pm \big(\varepsilon + k\,w(x)\big)$$, nên nghiệm buộc phải tiến về $$g(\xi)$$ khi $$x \to \xi$$.

<div class="textbook-theorem" markdown="1">
**Định lý (Perron).** Cho $$\Omega$$ là miền bị chặn. Bài toán Dirichlet $$\Delta u = 0$$ trong $$\Omega$$, $$u = g$$ trên $$\partial\Omega$$ có nghiệm cổ điển $$u \in C^2(\Omega)\cap C(\bar{\Omega})$$ **với mọi** $$g \in C(\partial\Omega)$$ khi và chỉ khi mọi điểm của $$\partial\Omega$$ đều chính quy. Khi đó nghiệm là duy nhất (theo nguyên lý cực đại).
</div>

Vì vậy, định nghĩa tương đương thường gặp trong đề thi: **biên $$\partial\Omega$$ là chính quy nếu bài toán Dirichlet cho phương trình Laplace có nghiệm cổ điển, liên tục tới biên, với mọi dữ liệu biên liên tục.**

### Hai tiêu chuẩn hình học đủ

<div class="textbook-theorem" markdown="1">
**Mệnh đề (Tiêu chuẩn hình cầu ngoài).** Nếu tại $$\xi \in \partial\Omega$$ có một hình cầu $$B(y,\rho)$$ với $$\overline{B(y,\rho)} \cap \bar{\Omega} = \{\xi\}$$, thì $$\xi$$ là điểm chính quy. Một hàm rào cụ thể là

$$
w(x) = \begin{cases} \ln\dfrac{\lvert x - y\rvert}{\rho}, & n = 2,\\[2mm] \rho^{2-n} - \lvert x - y\rvert^{2-n}, & n \ge 3. \end{cases}
$$

Ở đây $$y$$ là tâm của hình cầu ngoài.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vì $$y \notin \bar{\Omega}$$ nên $$w$$ là nghiệm cơ bản dịch chuyển, điều hòa trong $$\Omega$$ và liên tục trên $$\bar{\Omega}$$. Hàm $$w$$ tăng ngặt theo $$\lvert x - y\rvert$$ và bằng $$0$$ khi $$\lvert x - y\rvert = \rho$$. Với $$x \in \bar{\Omega}\setminus\{\xi\}$$ ta có $$\lvert x - y\rvert > \rho$$ (do $$\bar{\Omega}$$ chỉ chạm hình cầu đóng tại $$\xi$$), nên $$w(x) > 0$$; còn $$w(\xi) = 0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề (Tiêu chuẩn nón ngoài).** Nếu tồn tại một nón tròn hữu hạn $$K$$ đỉnh $$\xi$$ (một nón có góc mở dương, cắt cụt ở độ dài $$h > 0$$) sao cho $$K \cap \Omega = \varnothing$$, thì $$\xi$$ là điểm chính quy. Trong mặt phẳng, điều kiện còn yếu hơn: chỉ cần một **đoạn thẳng** nằm ngoài $$\Omega$$ có một đầu mút tại $$\xi$$.
</div>

Ví dụ hàm rào cho trường hợp "nón suy biến" trong $$\mathbb{R}^2$$: nếu $$\xi = 0$$ và tia $$\{(x,0): x \le 0\}$$ nằm ngoài $$\Omega$$, thì trong tọa độ cực với $$\theta \in (-\pi,\pi)$$, hàm $$w = \sqrt{r}\,\cos(\theta/2) = \operatorname{Re}\sqrt{z}$$ điều hòa (phần thực của hàm chỉnh hình), dương khi $$r > 0$$ và bằng $$0$$ tại gốc.

<div class="textbook-statement" markdown="1">
**Nhận xét.** Hình cầu ngoài $$\Rightarrow$$ nón ngoài: một hình cầu tiếp xúc tại $$\xi$$ luôn chứa một nón hẹp, cắt cụt, đỉnh $$\xi$$, trục theo hướng vào tâm. Do đó mọi miền có biên trơn lớp $$C^2$$, mọi miền lồi (dùng siêu phẳng tựa) và mọi đa giác đều có biên chính quy. Điều ngược lại không đúng: góc trong lõm của đa giác không có hình cầu ngoài nhưng vẫn thỏa tiêu chuẩn nón ngoài.
</div>

### Minh họa trên hình vành khăn

Xét $$R = \{(x,y)\in\mathbb{R}^2 : 1 < x^2 + y^2 < 4\}$$. Biên gồm hai đường tròn $$\lvert x\rvert = 1$$ và $$\lvert x\rvert = 2$$.

1. **Đường tròn ngoài.** Lấy $$\xi$$ với $$\lvert \xi\rvert = 2$$. Chọn tâm $$y = \tfrac{3}{2}\xi$$ (nên $$\lvert y\rvert = 3$$) và bán kính $$\rho = 1$$. Với $$x$$ thuộc hình cầu đóng $$\overline{B(y,1)}$$, bất đẳng thức tam giác cho $$\lvert x\rvert \ge \lvert y\rvert - \lvert x - y\rvert \ge 3 - 1 = 2$$, dấu bằng chỉ khi $$x = \xi$$. Vậy $$\overline{B(y,1)} \cap \bar{R} = \{\xi\}$$: hình tròn này "đặt sát bên ngoài" vành khăn và chỉ hôn biên tại $$\xi$$. Hàm rào: $$w(x) = \ln\lvert x - \tfrac{3}{2}\xi\rvert$$.
2. **Đường tròn trong.** Lấy $$\xi$$ với $$\lvert\xi\rvert = 1$$. Hình tròn ngoài phải nằm **trong lỗ**: chọn $$y = \tfrac{1}{2}\xi$$, $$\rho = \tfrac{1}{2}$$. Với $$x \in \overline{B(y,\tfrac12)}$$ ta có $$\lvert x\rvert \le \lvert y\rvert + \lvert x - y\rvert \le 1$$, dấu bằng chỉ khi $$x = \xi$$. Vậy $$\overline{B(y,\tfrac12)} \cap \bar{R} = \{\xi\}$$. Hàm rào: $$w(x) = \ln\big(2\lvert x - \tfrac{1}{2}\xi\rvert\big)$$.

Chú ý: không thể chọn cả lỗ $$B(0,1)$$ làm hình cầu ngoài, vì $$\overline{B(0,1)}\cap\bar{R}$$ là **cả đường tròn** chứ không phải một điểm — phải dùng hình tròn nhỏ hơn tiếp xúc trong tại $$\xi$$. Bên trong mỗi hình tròn ngoài nói trên lại chứa một nón hẹp đỉnh $$\xi$$, nên tiêu chuẩn nón ngoài cũng thỏa.

Kết luận: mọi điểm biên của $$R$$ đều chính quy, nên bài toán Dirichlet trên vành khăn giải được với **mọi** dữ liệu liên tục trên hai đường tròn. Chẳng hạn với $$u = 0$$ trên $$r = 1$$ và $$u = 1$$ trên $$r = 2$$, nghiệm là $$u = \dfrac{\ln r}{\ln 2}$$, liên tục tới biên đúng như định lý Perron dự báo.

### Phản ví dụ: điểm biên cô lập không chính quy

Xét đĩa thủng $$\Omega = \{0 < x^2 + y^2 < 1\}$$, biên là $$\{r = 1\}\cup\{0\}$$. Cho $$g = 0$$ trên $$r = 1$$ và $$g(0) = 1$$. Giả sử có nghiệm $$u \in C^2(\Omega)\cap C(\bar{\Omega})$$, khi đó $$u$$ bị chặn, $$\lvert u\rvert \le M$$. Với $$\varepsilon > 0$$ đặt

$$
w_\varepsilon(x) = u(x) - \varepsilon\ln\frac{1}{\lvert x\rvert}.
$$

Hàm $$w_\varepsilon$$ điều hòa trong $$\Omega$$, bằng $$0$$ trên $$r = 1$$ và $$w_\varepsilon \to -\infty$$ khi $$x \to 0$$. Áp dụng nguyên lý cực đại trên vành $$\delta < r < 1$$ với $$\delta$$ đủ nhỏ, ta được $$w_\varepsilon \le 0$$, tức $$u(x) \le \varepsilon\ln(1/\lvert x\rvert)$$. Cho $$\varepsilon \to 0$$: $$u \le 0$$. Lập luận tương tự với $$-u$$ cho $$u \ge 0$$. Vậy $$u \equiv 0$$ trong $$\Omega$$, mâu thuẫn với $$u(x) \to 1$$ khi $$x \to 0$$.

<div class="textbook-statement" markdown="1">
**Kết luận.** Điểm cô lập $$0$$ của biên đĩa thủng **không chính quy**: hàm điều hòa "không nhìn thấy" một điểm đơn lẻ (kỳ dị bỏ được). Tiêu chuẩn nón ngoài cũng thất bại vì không có đoạn thẳng nào nằm ngoài $$\Omega$$ có đầu mút tại $$0$$.
</div>

Kỹ thuật cộng thêm $$\varepsilon\ln\lvert x - p\rvert$$ trong lập luận trên còn cho một hệ quả hữu ích: **nguyên lý cực đại vẫn đúng cho hàm điều hòa bị chặn khi dữ liệu biên chỉ gián đoạn tại hữu hạn điểm** (trong mặt phẳng). Ta sẽ dùng điều này ngay trong ví dụ tam giác dưới đây.

## Nguyên lý phản xạ Schwarz cho hàm điều hòa

Ở Chương 10 ta đã dùng phản xạ chẵn/lẻ để giải phương trình sóng trên nửa đường thẳng. Với hàm điều hòa, ý tưởng hoàn toàn tương tự: một điều kiện biên thuần nhất trên một **đoạn thẳng** cho phép "soi gương" nghiệm sang phía bên kia mà vẫn giữ tính điều hòa. Ký hiệu $$\Omega^+$$ là một miền nằm trong nửa mặt phẳng $$y > 0$$, có biên chứa đoạn mở $$L$$ trên trục $$y = 0$$; $$\Omega^- = \{(x,-y) : (x,y)\in\Omega^+\}$$ là ảnh gương, và giả sử $$\Omega = \Omega^+\cup L\cup\Omega^-$$ là một miền.

<div class="textbook-theorem" markdown="1">
**Định lý (Phản xạ Schwarz — điều kiện Dirichlet thuần nhất, phản xạ lẻ).** Nếu $$u \in C^2(\Omega^+)\cap C(\Omega^+\cup L)$$ điều hòa trong $$\Omega^+$$ và $$u = 0$$ trên $$L$$, thì

$$
\tilde{u}(x,y) = \begin{cases} u(x,y), & y \ge 0,\\ -u(x,-y), & y < 0 \end{cases}
$$

điều hòa trên toàn $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Trên $$\Omega^-$$, hàm $$-u(x,-y)$$ điều hòa vì toán tử Laplace bất biến qua phép đối xứng $$y \mapsto -y$$. Hàm $$\tilde{u}$$ liên tục trên $$\Omega$$ (hai vế cùng bằng $$0$$ trên $$L$$). Chỉ còn kiểm tra tại $$p \in L$$. Lấy đĩa $$D = B(p,r) \subset \Omega$$ và gọi $$v$$ là nghiệm Poisson của bài toán Dirichlet trên $$D$$ với dữ liệu $$\tilde{u}$$ trên $$\partial D$$. Dữ liệu này lẻ theo $$y$$, nên $$-v(x,-y)$$ cũng là nghiệm của cùng bài toán; theo tính duy nhất, $$v(x,-y) = -v(x,y)$$, do đó $$v = 0$$ trên $$D\cap L$$. Trên nửa đĩa trên $$D^+$$, hiệu $$v - \tilde{u}$$ điều hòa, liên tục tới biên và bằng $$0$$ trên toàn biên (cung tròn: cùng dữ liệu; đường kính: cùng bằng $$0$$). Theo nguyên lý cực đại $$v = \tilde{u}$$ trên $$D^+$$; tương tự trên $$D^-$$. Vậy $$\tilde{u} = v$$ điều hòa trong $$D$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý (Phản xạ Schwarz — điều kiện Neumann thuần nhất, phản xạ chẵn).** Nếu $$u \in C^2(\Omega^+)\cap C^1(\Omega^+\cup L)$$ điều hòa trong $$\Omega^+$$ và $$u_y = 0$$ trên $$L$$, thì

$$
\tilde{u}(x,y) = \begin{cases} u(x,y), & y \ge 0,\\ u(x,-y), & y < 0 \end{cases}
$$

điều hòa trên toàn $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ta quy về trường hợp Dirichlet nhờ hàm liên hợp điều hòa. Lấy đĩa $$D = B(p,r)\subset\Omega$$ với $$p \in L$$. Trên nửa đĩa (đơn liên) $$D^+$$, chọn $$w$$ liên hợp điều hòa của $$u$$: $$w_x = -u_y$$, $$w_y = u_x$$. Vì $$\nabla u$$ liên tục tới $$L$$, $$w$$ thác triển thành hàm $$C^1$$ tới $$D\cap L$$ và $$w_x = -u_y = 0$$ trên đoạn $$D\cap L$$, nên $$w$$ là hằng trên đó; trừ đi hằng số, $$w = 0$$ trên $$D\cap L$$. Theo định lý trước, phản xạ lẻ $$W$$ của $$w$$ điều hòa trên $$D$$. Gọi $$U$$ là hàm thỏa $$U_x = W_y$$, $$U_y = -W_x$$ trên $$D$$ (tồn tại vì $$D$$ đơn liên), chọn hằng số sao cho $$U = u$$ trên $$D^+$$. Với $$y < 0$$ ta có $$W(x,y) = -w(x,-y)$$, nên

$$
U_x(x,y) = W_y(x,y) = w_y(x,-y) = u_x(x,-y), \qquad U_y(x,y) = -W_x(x,y) = w_x(x,-y) = -u_y(x,-y).
$$

Đây chính là gradient của $$u(x,-y)$$, nên $$U(x,y) - u(x,-y)$$ là hằng trên $$D^-$$; do tính liên tục qua $$L$$, hằng số đó bằng $$0$$. Vậy $$\tilde{u} = U$$ điều hòa trong $$D$$.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc nhớ.** $$u = 0$$ trên đoạn thẳng $$\Rightarrow$$ phản xạ **lẻ**; $$\partial_\nu u = 0$$ trên đoạn thẳng $$\Rightarrow$$ phản xạ **chẵn**. Phép phản xạ biến bài toán hỗn hợp Dirichlet–Neumann thành bài toán Dirichlet thuần túy trên miền gấp đôi, nơi nguyên lý cực đại và tách biến dùng được trực tiếp.
</div>

### Ví dụ: Bài toán hỗn hợp trên tam giác

Xét tam giác $$T = \{(x,y) : 0 < y < 1 - \lvert 1 - x\rvert\}$$ với các đỉnh $$(0,0)$$, $$(2,0)$$, $$(1,1)$$, và bài toán

$$
\begin{cases}
\Delta u = 0 & \text{trong } T,\\
u_y(x,0) = 0, & 0 < x < 2,\\
u(y,y) = y, & 0 \le y < 1 \quad (\text{cạnh trái } y = x),\\
u(2-y,y) = 0, & 0 \le y < 1 \quad (\text{cạnh phải } y = 2 - x).
\end{cases}
$$

Yêu cầu: chứng minh $$0 < u < 1$$ trong $$T$$ và tìm $$u$$.

**Bước 1: Phản xạ chẵn qua $$y = 0$$.** Điều kiện Neumann thuần nhất trên đáy gợi ý phản xạ chẵn $$\tilde{u}(x,y) = u(x,\lvert y\rvert)$$. Theo nguyên lý Schwarz, $$\tilde{u}$$ điều hòa trên hình vuông xoay

$$
Q = \{(x,y) : \lvert y\rvert < 1 - \lvert 1 - x\rvert\},
$$

có các đỉnh $$(0,0)$$, $$(1,1)$$, $$(2,0)$$, $$(1,-1)$$. Dữ liệu biên của $$\tilde{u}$$ trên $$\partial Q$$:

- trên hai cạnh trái $$y = \pm x$$, $$0 \le x \le 1$$: $$\tilde{u} = x$$ (vì $$\tilde{u}(x,-x) = u(x,x) = x$$);
- trên hai cạnh phải $$y = \pm(2 - x)$$: $$\tilde{u} = 0$$.

Ngược lại, bài toán Dirichlet trên $$Q$$ với dữ liệu chẵn này có nghiệm duy nhất $$U$$; vì $$U(x,-y)$$ cũng là nghiệm nên $$U$$ chẵn theo $$y$$, suy ra $$U_y(x,0) = 0$$ và $$U\vert_T$$ chính là nghiệm của bài toán ban đầu. Hai bài toán **tương đương**.

**Bước 2: Nguyên lý cực đại cho $$0 < u < 1$$.** Dữ liệu biên trên $$\partial Q$$ nằm trong $$[0,1]$$ và không là hằng. Dữ liệu chỉ gián đoạn tại hai đỉnh $$(1,\pm 1)$$ (từ $$1$$ nhảy xuống $$0$$), nên theo nhận xét ở cuối mục biên chính quy, nguyên lý cực đại vẫn áp dụng cho nghiệm bị chặn: $$0 \le \tilde{u} \le 1$$ trên $$Q$$. Theo nguyên lý cực đại mạnh ($$Q$$ liên thông, $$\tilde{u}$$ không hằng), các bất đẳng thức là chặt: $$0 < \tilde{u} < 1$$ trong $$Q$$. Vì $$T \subset Q$$ (kể cả các điểm trong của đáy $$0 < x < 2$$, $$y = 0$$), ta được

$$
0 < u < 1 \quad \text{trong } T.
$$

Lưu ý: nếu không phản xạ, ta không thể áp dụng trực tiếp nguyên lý cực đại kiểu Dirichlet vì trên đáy không biết giá trị của $$u$$; phản xạ biến đáy thành **điểm trong**, nơi cực trị không thể xảy ra.

**Bước 3: Xoay $$45^\circ$$ về hình vuông đơn vị.** Đặt

$$
X = \frac{x + y}{2}, \qquad Y = \frac{x - y}{2} \qquad (x = X + Y,\ y = X - Y).
$$

Phép biến đổi là phép quay $$45^\circ$$ kết hợp co $$1/\sqrt{2}$$, mang $$(0,0)\mapsto(0,0)$$, $$(1,1)\mapsto(1,0)$$, $$(2,0)\mapsto(1,1)$$, $$(1,-1)\mapsto(0,1)$$, tức $$Q \mapsto (0,1)^2$$. Với $$V(X,Y) = \tilde{u}(X+Y, X-Y)$$, quy tắc dây chuyền cho $$V_{XX} + V_{YY} = 2(\tilde{u}_{xx} + \tilde{u}_{yy}) = 0$$, nên $$V$$ vẫn điều hòa. Dữ liệu biên trở thành

$$
V(X,0) = X, \qquad V(0,Y) = Y, \qquad V(1,Y) = 0, \qquad V(X,1) = 0.
$$

**Bước 4: Tách biến (như bài 11.2).** Viết $$V = A + B$$, trong đó $$A$$ mang dữ liệu $$X$$ trên cạnh $$Y = 0$$ (ba cạnh còn lại bằng $$0$$) và $$B(X,Y) = A(Y,X)$$ do đối xứng. Tách biến cho

$$
A(X,Y) = \sum_{n=1}^{\infty} a_n \sin(n\pi X)\,\frac{\sinh\big(n\pi(1-Y)\big)}{\sinh(n\pi)}, \qquad a_n = 2\int_0^1 X\sin(n\pi X)\,dX = \frac{2(-1)^{n+1}}{n\pi}.
$$

Vậy

$$
V(X,Y) = \sum_{n=1}^{\infty} \frac{2(-1)^{n+1}}{n\pi\,\sinh(n\pi)}\Big[\sin(n\pi X)\sinh\big(n\pi(1-Y)\big) + \sin(n\pi Y)\sinh\big(n\pi(1-X)\big)\Big],
$$

và nghiệm của bài toán ban đầu là $$u(x,y) = V\!\left(\dfrac{x+y}{2}, \dfrac{x-y}{2}\right)$$ với $$(x,y)\in T$$.

**Kiểm tra.** Trên đáy $$y = 0$$ ta có $$X = Y$$, và $$u_y = \tfrac{1}{2}(V_X - V_Y) = 0$$ do $$V$$ đối xứng theo $$X \leftrightarrow Y$$ — đúng điều kiện Neumann. Tại tâm hình vuông, $$u(1,0) = V(\tfrac12,\tfrac12) = \tfrac14$$ (tính số từ chuỗi, cũng suy ra được từ tính đối xứng của độ đo điều hòa), nằm đúng trong khoảng $$(0,1)$$.

## Câu hỏi khái niệm

1. Vì sao tính chất giá trị trung bình phản ánh trực tiếp giả thiết không có nguồn bên trong miền?
2. Tại sao sự tồn tại của một cực đại chặt bên trong miền lại mâu thuẫn với tính chất giá trị trung bình?
3. Vì sao nguyên lý cực đại kéo theo tính duy nhất của nghiệm bài toán Dirichlet?

## Bài toán ứng dụng

1. Trong truyền nhiệt ổn định không nguồn, vì sao nếu nhiệt độ trên biên nằm trong đoạn $$ [m,M] $$ thì nhiệt độ bên trong miền cũng phải nằm trong đoạn đó?
2. Trong tĩnh điện, vì sao điện thế trong vùng không có điện tích không thể đạt cực đại chặt bên trong miền?
3. Trong mô phỏng số phương trình Laplace, vì sao nguyên lý cực đại là một tiêu chí kiểm tra chất lượng nghiệm hữu hiệu?

## Chiến lược giảng dạy tương tác

- Bắt đầu bằng câu hỏi: "Nếu bên trong miền không có nguồn, điều gì ngăn trường nghiệm tạo ra một đỉnh cực đại mới?"
- Cho sinh viên thử phản chứng bằng cách giả sử tồn tại cực đại chặt bên trong rồi đối chiếu với tính chất giá trị trung bình.
- Hỏi cả lớp: "Nếu hai nghiệm có cùng giá trị trên biên, tại sao hiệu của chúng phải bằng 0 trên toàn miền?"
- Khuyến khích sinh viên diễn giải nguyên lý cực đại bằng ngôn ngữ vật lý bên cạnh công thức toán học.

## Phân hóa học tập

### Hỗ trợ sinh viên còn gặp khó khăn

Nên bám vào trường hợp một chiều và tính chất trung bình trên đoạn thẳng trước. Khi ý tưởng này đã rõ ràng, công thức tích phân trên hình cầu và nguyên lý cực đại sẽ dễ tiếp cận hơn.

### Thử thách cho sinh viên khá giỏi

Có thể gợi ý sinh viên khá giỏi tìm hiểu nguyên lý cực đại mạnh, hoặc liên hệ tính chất giá trị trung bình với quá trình martingale và lý thuyết thế xác suất.

## Tóm tắt dễ nhớ

Hàm điều hòa có giá trị tại mỗi điểm bằng trung bình các giá trị xung quanh nó. Do đó, hàm điều hòa khác hằng không thể đạt cực trị chặt bên trong miền. Hệ quả trực tiếp là nghiệm bài toán Dirichlet cho phương trình Laplace có tính duy nhất và hoàn toàn bị chặn bởi dữ liệu biên.

## Video tham khảo

- xem trước: [Harmonic functions: Mean value theorem](https://www.youtube.com/watch?v=p60dU_62KcQ) — Dr Chris Tisdell, tiếng Anh. Chứng minh tính chất giá trị trung bình của hàm điều hòa.
- [Properties of harmonic functions part 2: the mean value property](https://www.youtube.com/watch?v=_bC91Xqirgs) — William Nesse, tiếng Anh. Phát biểu và áp dụng tính chất giá trị trung bình.
- [Qualitative Properties of Laplace's Equation - Partial Differential Equations &#124; Lecture 12](https://www.youtube.com/watch?v=Mi25YqpsxlM) — Jason Bramburger, tiếng Anh. Trình bày các tính chất định tính của phương trình Laplace, bao gồm nguyên lý cực đại.

## Tài liệu tham khảo

- Evans, *Partial Differential Equations* — trình bày chuẩn về hàm điều hòa, phương trình Poisson và hàm Green.
- Haberman, *Applied Partial Differential Equations* — trình bày trực quan về tĩnh điện, dòng chảy thế và phương pháp ảnh.

## Mở rộng: Ứng dụng, Trực giác và Trực quan hóa

### 1. Ứng dụng thực tế

#### Kiểm tra cảm biến nhiệt
- Bài toán: Nếu nhiệt độ trên biên nằm trong một khoảng cho trước và không có nguồn bên trong, nhiệt độ bên trong miền không thể vượt ra ngoài khoảng đó.
- Mô hình: Suy ra từ nguyên lý cực đại cho $$ \Delta u=0 $$.
- Giả thiết và giới hạn: Miền liên thông, bị chặn; nghiệm điều hòa liên tục trên bao đóng miền.
- Diễn giải: Cực trị của nghiệm điều hòa đạt được trên biên chứ không ở bên trong miền.

#### Điện thế tĩnh không có cực trị bên trong
- Bài toán: Trong miền không có điện tích, điện thế không thể có điểm cực đại hoặc cực tiểu chặt bên trong.
- Mô hình: Tính chất giá trị trung bình và nguyên lý cực đại cho hàm điều hòa.
- Giả thiết và giới hạn: Không có nguồn điện tích bên trong, nghiệm đủ trơn.
- Diễn giải: Đây là ràng buộc định tính chặt chẽ, thường hữu ích ngay cả khi không có công thức nghiệm tường minh.

### 2. Trực giác bổ sung và các kết nối

Tính chất giá trị trung bình khẳng định giá trị tại một điểm bằng trung bình trên các đường tròn nhỏ bao quanh điểm đó. Nếu điểm ấy là cực đại chặt bên trong, giá trị trung bình xung quanh phải nhỏ hơn nó — dẫn đến mâu thuẫn. Đó chính là lập luận gốc của nguyên lý cực đại.

### 3. Trực quan hóa bằng Python

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-1, 1, 200)
y = np.linspace(-1, 1, 200)
X, Y = np.meshgrid(x, y)
U = X**2 - Y**2

plt.contour(X, Y, U, levels=20)
plt.scatter([0], [0], color="red", label="u(0,0)=0 = trung binh dia phuong")
plt.axis("equal")
plt.legend()
plt.title("Duong muc cua mot ham dieu hoa")
plt.show()
```

### 4. Gợi ý tìm thêm mô phỏng

- search: maximum principle harmonic function visualization
- search: mean value property Laplace equation animation
- search: harmonic function no interior maxima

### 5. Bài toán mẫu có bối cảnh thực

Nếu $$ u $$ điều hòa trên một miền bị chặn, liên tục trên bao đóng và $$ u=0 $$ trên toàn bộ biên, thì theo nguyên lý cực đại cả giá trị lớn nhất lẫn nhỏ nhất trên miền đều bằng $$ 0 $$. Suy ra
$$ u\equiv 0. $$
Đây là cách ngắn gọn để chứng minh tính duy nhất mà không cần tìm công thức nghiệm.

### 6. Phân tầng độ khó

**Bậc đại học.** Vận dụng nguyên lý cực đại để suy ra chặn trên, chặn dưới và tính duy nhất của nghiệm.

**Bậc sau đại học.** Kết nối với bất đẳng thức Harnack, tính thác triển duy nhất (unique continuation) và nguyên lý cực đại yếu.
