# -*- coding: utf-8 -*-
"""Vietnamese narration script with timestamps for Reel 3:
Hàm xung Dirac delta(x): Chứa mọi tần số ngang nhau (adapted from Gilbert Strang 8.1).
Synthesized with VieNeu-TTS v3 Turbo (voice: Hải Đăng).
"""

VOICE = "Hải Đăng"
MODEL = "VieNeu-TTS v3 Turbo (48 kHz)"

SEGMENTS = [
    (
        "s01_hook",
        "Một mũi xung nhọn vô hạn ngay tại gốc tọa độ, được tạo nên từ những tần số sóng nào? Câu trả lời sẽ khiến bạn bất ngờ!",
        "Hook: narrowing unit-area pulse spiking at x = 0",
    ),
    (
        "s02_delta",
        "Đây là hàm xung Đi-rắc đenta ích trên đoạn từ trừ pi đến pi. Nó bằng không ở mọi nơi, nhọn vút lên tại không, nhưng tổng diện tích luôn bằng đúng một.",
        "Animate pulse narrowing while keeping area = 1.00 constant",
    ),
    (
        "s03_even",
        "Trước hết, hãy nhìn tính đối xứng. Đenta ích đối xứng qua trục tung nên nó là hàm chẵn. Vì mọi hàm sin đều lẻ, toàn bộ hệ số bê en lập tức bằng không!",
        "Highlight symmetry delta(-x)=delta(x) and strike out all b_n sin(nx) terms in red",
    ),
    (
        "s04_a0",
        "Bây giờ tính a không bằng công thức trung bình. Tích phân của đenta ích bằng một, nên a không bằng một chia hai pi.",
        "Compute a_0 = 1/(2pi) * 1 = 1/(2pi), drop first bar on spectrum chart",
    ),
    (
        "s05_ak",
        "Còn hệ số a ca thì sao? Khi nhân đenta ích với cốt ca ích rồi tích phân, mọi tác động chỉ xảy ra tại ích bằng không, nơi cốt không bằng một.",
        "Evaluate int delta(x) cos(kx) dx = cos(0) = 1 -> a_k = 1/pi",
    ),
    (
        "s06_spectrum",
        "Thật đáng kinh ngạc! Mọi hệ số a ca đều bằng đúng một chia pi. Không hề suy giảm! Hàm xung Đi-rắc chứa mọi tần số với cường độ ngang nhau!",
        "Equal-height gold spectrum bar chart for k = 1, 2, ..., 12 all at height 1/pi",
    ),
    (
        "s07_sum_low",
        "Hãy thử cộng ngược các sóng cốt lại xem chuyện gì xảy ra. Với một rồi ba sóng, đỉnh ở giữa đã bắt đầu nhô cao lên.",
        "Animate partial sum S_N(x) for N = 1 -> 3",
    ),
    (
        "s08_sum_high",
        "Tăng lên mười, ba mươi, rồi tám mươi sóng! Tại ích bằng không, mọi sóng đều đạt đỉnh và cộng hưởng dựng đứng. Còn ở hai bên, chúng giao thoa triệt tiêu về không!",
        "Animate S_N(x) smoothly from N = 10 -> 30 -> 80 showing towering spike at x=0",
    ),
    (
        "s09_puzzle",
        "Câu hỏi mở cho bạn: nếu ta dịch mũi xung Đi-rắc sang vị trí ích bằng một, chuỗi Phu-ri-ê của nó sẽ còn thuần túy chỉ có cốt nữa không?",
        "Closing puzzle: what happens if delta(x) shifts to delta(x - 1)?",
    ),
]

TIMESTAMPS = [
    ('s01_hook', 0.0, 5.975),
    ('s02_delta', 6.5, 14.092),
    ('s03_even', 14.633, 22.818),
    ('s04_a0', 23.367, 28.564),
    ('s05_ak', 29.1, 36.454),
    ('s06_spectrum', 37.0, 44.193),
    ('s07_sum_low', 44.733, 50.659),
    ('s08_sum_high', 51.2, 59.353),
    ('s09_puzzle', 59.9, 66.601),
]
