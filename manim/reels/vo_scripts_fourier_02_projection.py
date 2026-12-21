# -*- coding: utf-8 -*-
"""Vietnamese narration script with timestamps for Reel 2:
Chiếu hàm lên từng tần số: Tìm a_k, b_k, a_0 (adapted from Gilbert Strang 8.1).
Synthesized with VieNeu-TTS v3 Turbo (voice: Hải Đăng).
"""

VOICE = "Hải Đăng"
MODEL = "VieNeu-TTS v3 Turbo (48 kHz)"

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao tách một sóng phức tạp thành từng sóng đơn cốt ca ích và sin ca ích, mà không cần giải cả một hệ vô hạn phương trình?",
        "Hook: complex periodic wave f(x) splitting into pure cosine/sine harmonics",
    ),
    (
        "s02_goal",
        "Mục tiêu của ta là tìm các hệ số a không, a ca và bê ca. Mỗi hệ số cho biết sóng tần số ca góp mặt bao nhiêu trong hàm ép ích.",
        "Show Fourier expansion f(x) = a0 + sum(a_n cos nx + b_n sin nx) with animated waves",
    ),
    (
        "s03_probe",
        "Bí quyết rất gọn: nhân hai vế với một sóng dò cốt ca ích rồi lấy tích phân từ trừ pi đến pi.",
        "Multiply f(x) by test probe cos(kx) and sweep frequency k",
    ),
    (
        "s04_filter",
        "Nhờ tính trực giao, mọi tần số khác ca đều bị triệt tiêu về không. Kể cả toàn bộ các sóng sin cũng biến mất hoàn toàn!",
        "Animate frequency sweep k=1,2,3: mismatched harmonics drop to 0",
    ),
    (
        "s05_resonate",
        "Duy nhất sóng trùng tần số ca sống sót, và tích phân của nó bật vọt lên đúng bằng pi nhân a ca!",
        "Matching frequency k resonates, live integral spikes to pi * a_k",
    ),
    (
        "s06_ak_bk",
        "Chia hai vế cho pi, ta có ngay công thức tính a ca. Muốn tìm bê ca, chỉ việc thay sóng dò cốt bằng sin ca ích.",
        "Derive a_k and b_k formulas cleanly alongside live bar readout",
    ),
    (
        "s07_a0",
        "Còn với a không, sóng cơ sở chỉ là hằng số một. Tích phân của một trên đoạn hai pi bằng hai pi, nên a không chính là giá trị trung bình của hàm số!",
        "Show horizontal mean/balance line y = a_0 balancing areas above and below f(x)",
    ),
    (
        "s08_complex",
        "Và nếu dùng công thức Ơ-le, cả hai công thức trên gộp lại thành một dạng phức duy nhất cho hệ số xê ca, với e mũ trừ i ca ích.",
        "Show complex form c_k = 1/(2pi) int f(x) e^{-ikx} dx with rotating phasor",
    ),
    (
        "s09_puzzle",
        "Đố bạn: nếu dịch cả đồ thị ép ích lên thêm hai đơn vị, thì hệ số Phu-ri-ê nào thay đổi và thay đổi bao nhiêu?",
        "Closing puzzle: shifting f(x) up by +2 changes which coefficient?",
    ),
]

TIMESTAMPS = [
    ('s01_hook', 0.0, 6.293),
    ('s02_goal', 6.843, 14.061),
    ('s03_probe', 14.593, 19.232),
    ('s04_filter', 19.776, 26.168),
    ('s05_resonate', 26.71, 31.548),
    ('s06_ak_bk', 32.076, 37.899),
    ('s07_a0', 38.443, 45.554),
    ('s08_complex', 46.093, 52.746),
    ('s09_puzzle', 53.293, 58.863),
]
