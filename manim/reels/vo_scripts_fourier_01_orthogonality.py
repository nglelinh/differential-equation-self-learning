# -*- coding: utf-8 -*-
"""Vietnamese narration script with timestamps for Reel 1:
Trực giao của sin, cos qua tích vô hướng hàm số (adapted from Gilbert Strang 8.1).
Synthesized with VieNeu-TTS v3 Turbo (voice: Hải Đăng).
"""

VOICE = "Hải Đăng"
MODEL = "VieNeu-TTS v3 Turbo (48 kHz)"

# List of (segment_id, spoken_vietnamese_text, target_scene_note)
SEGMENTS = [
    (
        "s01_hook",
        "Nhìn hai sóng cốt bảy ích và cốt mười hai ích này. Chúng dao động liên tục, nhưng khi nhân lại và lấy tích phân từ trừ pi đến pi, kết quả lại bằng đúng không!",
        "Hook: cos(7x) and cos(12x) oscillating, product curve flashing to 0.00",
    ),
    (
        "s02_vec",
        "Để hiểu vì sao, hãy nhớ lại hai vectơ vuông góc trong hình học. Tích vô hướng của chúng bằng không, nghĩa là chúng hoàn toàn độc lập với nhau.",
        "2D perpendicular vectors u, v with 90-degree mark and u·v = 0",
    ),
    (
        "s03_morph",
        "Với hàm số cũng y hệt như vậy. Ta thay tổng các thành phần bằng tích phân của tích hai hàm từ trừ pi đến pi.",
        "Morph dot product sum into continuous integral inner product <f, g>",
    ),
    (
        "s04_freq",
        "Các sóng cốt ca ích và sin ca ích chính là các tần số thuần khiết. Tần số thấp biến đổi chậm, còn tần số cao dao động rất nhanh.",
        "Show cos(7x) and cos(12x) stacked with moving glow pens",
    ),
    (
        "s05_prod",
        "Bây giờ hãy nhân trực tiếp cốt bảy ích với cốt mười hai ích. Phần dương màu xanh lam và phần âm màu hồng xuất hiện xen kẽ nhau.",
        "Plot product cos(7x)*cos(12x) shading positive cyan and negative rose",
    ),
    (
        "s06_sweep",
        "Khi vạch quét chạy từ trừ pi đến pi, bạn hãy nhìn giá trị tích phân tích lũy. Diện tích dương và diện tích âm bù trừ nhau vừa khít, đưa tổng về đúng không!",
        "Sweeping vertical bar integrating cos(7x)*cos(12x) live to 0.00",
    ),
    (
        "s07_same",
        "Nhưng nếu nhân cốt bảy ích với chính nó thì sao? Bình phương luôn không âm, nên toàn bộ diện tích nằm phía trên trục hoành và cộng dồn lên đúng bằng pi!",
        "Switch to cos^2(7x): all positive gold/cyan area, running integral climbs to pi = 3.14",
    ),
    (
        "s08_summary",
        "Đó chính là tính trực giao của hệ sin và cốt. Hai tần số khác nhau luôn triệt tiêu về không, chỉ khi trùng tần số mới giữ lại giá trị pi.",
        "Compact summary card: orthogonal = 0, same frequency = pi",
    ),
    (
        "s09_puzzle",
        "Câu đố cho bạn: tích phân từ trừ pi đến pi của sin ba ích nhân cốt ba ích bằng bao nhiêu? Hãy bình luận đáp án của bạn nhé!",
        "Closing puzzle card: integral of sin(3x)cos(3x) dx = ?",
    ),
]

# Populated after rendering with exact scene timestamps (seconds)
TIMESTAMPS = [
    ('s01_hook', 0.0, 7.564),
    ('s02_vec', 8.1, 14.984),
    ('s03_morph', 15.533, 20.875),
    ('s04_freq', 21.4, 28.386),
    ('s05_prod', 28.933, 34.852),
    ('s06_sweep', 35.4, 43.266),
    ('s07_same', 43.8, 51.287),
    ('s08_summary', 51.833, 59.228),
    ('s09_puzzle', 59.767, 66.018),
]
