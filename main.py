# main.py
# 두근두근 급식실 - 스트림릿 앱 (겨울 크리스마스 픽셀 학교 버전 2)
# 실행 방법(내 컴퓨터): streamlit run main.py

import base64
import math
import random

import streamlit as st

# ------------------------------------------------------------
# 1. 페이지 기본 설정
# ------------------------------------------------------------
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# ------------------------------------------------------------
# 2. 메뉴 이름과 그림 주소 (딕셔너리: "이름": "주소")
# ------------------------------------------------------------
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# ------------------------------------------------------------
# 3. 4등부터 보여 줄 응원 문구 (등수마다 다르게!)
#    {name} 자리에는 메뉴 이름이 들어가요.
# ------------------------------------------------------------
CHEERS = [
    "{name}, 아직 포기하긴 일러요! 다음엔 더 맛있게 분발하세요~! 💪",
    "조금만 더 힘내요! 정성 한 스푼, 소금 한 꼬집만 더 넣어 보세요 🧂",
    "{name}, 시상대가 코앞이에요! 다음 급식 땐 반전을 기대할게요 🔥",
    "학생들 입맛을 사로잡을 비밀 레시피가 필요해요 📖",
    "괜찮아요, 겨울밤은 길어요. 더 맛있게 돌아오세요 ❄️",
]
LAST_CHEER = "{name}, 꼴찌라니... 눈물이 나요 😭 다음엔 정말 더 맛있게 분발하세요~!!"


# ------------------------------------------------------------
# 4. 픽셀 그림 도구들
#    작은 사각형(rect)을 쌓아서 그림을 만들어요.
# ------------------------------------------------------------
def rect(x, y, w, h, color, opacity=None):
    """SVG 사각형 한 개(픽셀 한 덩어리)를 글자로 만들어 줍니다."""
    extra = f' opacity="{opacity}"' if opacity else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"{extra}/>'


def circle(cx, cy, r, color, opacity=None):
    """픽셀 느낌의 동그라미: 한 줄씩 사각형을 쌓아서 만들어요."""
    parts = []
    for dy in range(-r, r + 1):
        half = int(math.sqrt(r * r - dy * dy))
        parts.append(rect(cx - half, cy + dy, 2 * half + 1, 1, color, opacity))
    return "".join(parts)


def tri(cx, top, h, color, step=1):
    """픽셀 삼각형(산, 지붕): 아래로 갈수록 넓어져요."""
    return "".join(
        rect(cx - i * step, top + i, 2 * i * step + 1, 1, color) for i in range(h)
    )


def to_data_uri(svg_text):
    """SVG 글자를 브라우저가 바로 읽을 수 있는 주소(base64)로 바꿔 줍니다."""
    encoded = base64.b64encode(svg_text.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{encoded}"


def pine(cx, base, n, rng):
    """눈 쌓인 크리스마스 트리 (cx: 가운데 x, base: 바닥 y, n: 층 수)"""
    p = []
    trunk_h = 5
    top = base - trunk_h - n * 4 - 1
    colors = ["#ff4d4d", "#ffd84d", "#4da6ff", "#ff8cf0", "#ffffff"]
    for i in range(n):
        w = 4 * i + 5
        x = cx - w // 2
        y = top + i * 4
        p.append(rect(x, y, w, 5, "#1c6b35"))             # 잎 본체
        p.append(rect(x, y + 3, w, 2, "#14502a"))         # 아래쪽 그림자
        p.append(rect(x + 1, y, w - 2, 1, "#ffffff"))     # 잎 위에 쌓인 눈
        p.append(rect(x, y + 4, 2, 1, "#ffffff"))         # 가장자리 눈
        p.append(rect(x + w - 2, y + 4, 2, 1, "#ffffff"))
        # 장식 전구
        for _ in range(1 + i // 2):
            ox = rng.randint(x + 1, x + w - 3)
            p.append(rect(ox, y + rng.randint(1, 3), 2, 2, rng.choice(colors)))
    p.append(rect(cx - 1, top + n * 4 + 1, 3, trunk_h, "#5a3422"))  # 기둥
    # 꼭대기 별
    p.append(rect(cx - 2, top - 3, 5, 1, "#ffd84d"))
    p.append(rect(cx - 1, top - 4, 3, 3, "#ffe680"))
    p.append(rect(cx, top - 6, 1, 6, "#ffd84d"))
    return "".join(p)


def gift(x, y, w, h, color, ribbon):
    """선물 상자 (리본과 매듭 포함)"""
    return (
        rect(x, y, w, h, color)
        + rect(x, y, w, 1, "#ffffff", 0.35)
        + rect(x + w // 2 - 1, y, 2, h, ribbon)
        + rect(x, y + h // 2 - 1, w, 2, ribbon)
        + rect(x + w // 2 - 3, y - 2, 3, 2, ribbon)
        + rect(x + w // 2, y - 2, 3, 2, ribbon)
    )


def lamp(x, base):
    """따뜻한 불빛이 나오는 가로등"""
    return (
        circle(x + 1, base - 34, 11, "#ffe680", 0.18)
        + rect(x, base - 28, 2, 28, "#2b2b3a")
        + rect(x - 1, base - 31, 4, 3, "#2b2b3a")
        + rect(x - 2, base - 37, 6, 6, "#fff3b0")
        + rect(x - 3, base - 38, 8, 1, "#2b2b3a")
        + rect(x - 3, base - 39, 8, 1, "#ffffff")
    )


def make_school_svg():
    """겨울 밤 크리스마스 학교 풍경 (320 x 180 픽셀)"""
    rng = random.Random(11)
    p = []

    # ----- 밤하늘 (띠를 12겹 쌓아서 부드러운 그라데이션) -----
    sky = ["#070f2e", "#0b1840", "#0f2150", "#142a60", "#193370", "#1f3d80",
           "#274a90", "#2f559b", "#3a64a8", "#4673b3", "#5483bd", "#6393c6"]
    for i, c in enumerate(sky):
        p.append(rect(0, i * 10, 320, 10, c))

    # ----- 별 (작은 점 + 반짝이는 십자 별) -----
    for _ in range(55):
        p.append(rect(rng.randint(0, 319), rng.randint(0, 80), 1, 1, "#ffffff"))
    for x, y in [(30, 12), (90, 30), (200, 10), (240, 40), (130, 8), (300, 55)]:
        p.append(rect(x - 1, y, 3, 1, "#fff6c8"))
        p.append(rect(x, y - 1, 1, 3, "#fff6c8"))

    # ----- 달 (크레이터 포함) -----
    p.append(circle(265, 24, 14, "#fff3b0", 0.25))   # 달빛 번짐
    p.append(circle(265, 24, 10, "#fff3b0"))
    p.append(circle(268, 27, 8, "#ffe680", 0.55))     # 그림자 쪽
    for dx, dy, r in [(-4, -3, 2), (3, -5, 1), (-2, 4, 1)]:
        p.append(circle(265 + dx, 24 + dy, r, "#e8cf7a"))

    # ----- 멀리 보이는 눈 덮인 산 -----
    for cx, top, h in [(40, 76, 42), (150, 86, 32), (270, 70, 48), (215, 92, 26)]:
        p.append(tri(cx, top, h, "#4b6a9b", 2))
        p.append(tri(cx, top, h // 3 + 2, "#e8f1ff", 2))
        p.append(tri(cx + 6, top + 6, h // 2, "#3d5a8a", 2) if False else "")

    # ----- 눈 쌓인 땅 -----
    p.append(rect(0, 118, 320, 62, "#eef4fc"))
    p.append(rect(0, 132, 320, 48, "#e1ebf7"))
    p.append(rect(0, 150, 320, 30, "#d3e1f2"))
    for _ in range(90):  # 눈 반짝이
        p.append(rect(rng.randint(0, 319), rng.randint(120, 178), 1, 1, "#ffffff"))
    # 학교 입구로 이어지는 길
    for y in range(138, 180):
        w = 30 + (y - 138) * 2
        p.append(rect(160 - w // 2, y, w, 1, "#f8fbff"))

    # ----- 학교 본관: 벽돌 벽 -----
    p.append(rect(70, 76, 180, 58, "#a64b36"))
    for row, y in enumerate(range(76, 134, 4)):
        p.append(rect(70, y + 3, 180, 1, "#8c3d2b"))            # 가로 줄눈
        start = 70 + (4 if row % 2 else 0)
        for x in range(start, 250, 8):
            p.append(rect(x, y, 1, 3, "#8c3d2b"))               # 세로 줄눈
    p.append(rect(70, 130, 180, 4, "#7b7f8c"))                  # 건물 아래 돌 기단
    p.append(rect(70, 130, 180, 1, "#a3a8b5"))

    # ----- 지붕 + 눈 + 고드름 + 크리스마스 전구 -----
    p.append(rect(64, 66, 192, 10, "#4a2a22"))
    p.append(rect(64, 76, 192, 1, "#2e1a15"))
    p.append(rect(62, 62, 196, 4, "#ffffff"))
    p.append(rect(66, 60, 188, 2, "#f0f6ff"))
    for x in range(64, 256, 6):
        p.append(rect(x, 66, 4, 1, "#e8f1ff"))
        p.append(rect(x + 1, 77, 1, 3 + (x // 6) % 3, "#bfe3ff"))   # 고드름
    bulbs = ["#ff4d4d", "#ffd84d", "#4da6ff", "#5be37d"]
    for i, x in enumerate(range(68, 252, 6)):
        p.append(rect(x, 70, 2, 2, bulbs[i % 4]))                   # 전구
        p.append(rect(x - 1, 69, 4, 4, bulbs[i % 4], 0.25))         # 전구 빛

    # ----- 가운데 시계탑 -----
    p.append(rect(138, 40, 44, 22, "#a64b36"))
    for y in range(40, 62, 4):
        p.append(rect(138, y + 3, 44, 1, "#8c3d2b"))
    p.append(tri(160, 18, 22, "#4a2a22", 2))
    p.append(tri(160, 18, 6, "#ffffff", 2))
    p.append(rect(160, 6, 1, 13, "#cccccc"))                        # 깃대
    p.append(rect(161, 6, 9, 5, "#d62828"))                         # 깃발
    p.append(rect(161, 9, 9, 1, "#a31c1c"))
    p.append(circle(160, 49, 9, "#4a2a22"))                         # 시계 테두리
    p.append(circle(160, 49, 8, "#fff3d0"))
    p.append(rect(160, 43, 1, 7, "#2b2b3a"))                        # 시곗바늘
    p.append(rect(160, 49, 5, 1, "#2b2b3a"))
    for dx, dy in [(0, -6), (6, 0), (0, 6), (-6, 0)]:
        p.append(rect(160 + dx, 49 + dy, 1, 1, "#2b2b3a"))          # 시각 표시

    # ----- 창문 (2층, 양쪽 3개씩) -----
    for wx in [80, 98, 116, 196, 214, 232]:
        for wy, glass in [(84, "#ffd86b"), (106, "#ffb347")]:
            p.append(rect(wx - 1, wy - 1, 14, 16, "#efe6d2"))       # 창틀
            p.append(rect(wx, wy, 12, 14, glass))                   # 유리
            p.append(rect(wx, wy, 12, 3, "#fff2b8"))                # 불빛 반짝
            p.append(rect(wx + 5, wy, 2, 14, "#efe6d2"))            # 세로 창살
            p.append(rect(wx, wy + 6, 12, 2, "#efe6d2"))            # 가로 창살
            p.append(rect(wx - 2, wy + 14, 16, 2, "#ffffff"))       # 창턱 눈
            p.append(rect(wx - 1, wy - 2, 14, 1, "#ffffff"))        # 창 위 눈

    # ----- 현관 (지붕, 문, 리스, 계단) -----
    p.append(rect(140, 94, 40, 5, "#4a2a22"))
    p.append(rect(138, 91, 44, 3, "#ffffff"))
    for x in range(140, 180, 5):
        p.append(rect(x, 99, 1, 3, "#bfe3ff"))
    p.append(rect(144, 99, 4, 35, "#efe6d2"))                       # 기둥
    p.append(rect(172, 99, 4, 35, "#efe6d2"))
    p.append(rect(148, 102, 24, 32, "#5a3422"))                     # 문
    p.append(rect(159, 102, 2, 32, "#3b2114"))
    p.append(rect(150, 105, 8, 10, "#ffd86b"))                      # 문 유리
    p.append(rect(162, 105, 8, 10, "#ffd86b"))
    p.append(circle(160, 119, 5, "#1c6b35"))                        # 크리스마스 리스
    p.append(circle(160, 119, 2, "#5a3422"))
    p.append(rect(158, 114, 4, 2, "#ff4d4d"))                       # 리본
    p.append(rect(156, 118, 1, 1, "#ff4d4d"))
    p.append(rect(164, 120, 1, 1, "#ffd84d"))
    for i, y in enumerate(range(134, 140, 2)):                      # 계단
        p.append(rect(142 - i * 2, y, 36 + i * 4, 2, "#f4f8ff" if i % 2 == 0 else "#c9d5e6"))

    # ----- 나무와 가로등, 눈사람, 선물 -----
    p.append(pine(30, 142, 7, rng))
    p.append(pine(54, 138, 5, rng))
    p.append(pine(290, 142, 7, rng))
    p.append(pine(266, 138, 5, rng))
    p.append(lamp(120, 146))
    p.append(lamp(198, 146))

    # 눈사람 (몸, 머리, 모자, 목도리, 팔)
    sx, sy = 96, 150
    p.append(rect(sx - 14, sy - 14, 8, 1, "#5a3422"))               # 왼팔
    p.append(rect(sx + 7, sy - 20, 9, 1, "#5a3422"))                # 오른팔
    p.append(rect(sx + 14, sy - 23, 1, 4, "#5a3422"))
    p.append(circle(sx, sy - 9, 10, "#ffffff"))
    p.append(circle(sx, sy - 9, 10, "#cfe0f5", 0.0) if False else "")
    p.append(circle(sx, sy - 24, 8, "#ffffff"))
    p.append(circle(sx, sy - 37, 6, "#ffffff"))
    p.append(rect(sx - 4, sy - 28, 8, 1, "#d62828"))                # 목도리
    p.append(rect(sx - 4, sy - 28, 2, 6, "#d62828"))
    p.append(rect(sx - 2, sy - 40, 1, 1, "#222222"))                # 눈
    p.append(rect(sx + 2, sy - 40, 1, 1, "#222222"))
    p.append(rect(sx, sy - 38, 4, 1, "#ff8c1a"))                    # 당근 코
    p.append(rect(sx - 3, sy - 35, 1, 1, "#222222"))                # 웃는 입
    p.append(rect(sx - 1, sy - 34, 3, 1, "#222222"))
    p.append(rect(sx + 3, sy - 35, 1, 1, "#222222"))
    p.append(rect(sx - 5, sy - 46, 10, 6, "#222222"))               # 모자
    p.append(rect(sx - 7, sy - 41, 14, 2, "#222222"))
    p.append(rect(sx - 5, sy - 42, 10, 1, "#d62828"))
    for by in [-14, -9, -4]:                                        # 단추
        p.append(rect(sx, sy + by, 2, 2, "#222222"))

    # 선물 상자들
    p.append(gift(40, 140, 12, 9, "#d62828", "#ffd84d"))
    p.append(gift(55, 143, 9, 7, "#2a7de1", "#ffffff"))
    p.append(gift(70, 142, 10, 8, "#5be37d", "#d62828"))
    p.append(gift(254, 141, 12, 9, "#9b59b6", "#ffd84d"))
    p.append(gift(270, 143, 9, 7, "#ffd84d", "#d62828"))
    p.append(gift(283, 141, 11, 9, "#d62828", "#ffffff"))

    # ----- 맨 앞 눈 더미 -----
    for x in range(0, 320, 16):
        p.append(rect(x, 170 + (x // 16 % 3) * 2, 16, 12, "#ffffff"))
        p.append(rect(x, 176 + (x // 16 % 2) * 2, 16, 6, "#e9f1fb"))

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" '
        'preserveAspectRatio="xMidYMax slice" shape-rendering="crispEdges">'
        + "".join(p)
        + "</svg>"
    )


def make_crown_uri(colors):
    """사실감 있는 픽셀 왕관 (윤곽선 + 밝은 면 + 그림자 + 보석)
    글자 하나가 픽셀 한 칸이에요.
      o: 윤곽선, h: 하이라이트, m: 기본 색, s: 그림자, j: 보석, .: 빈 칸
    """
    pattern = [
        "ooo....ooo....ooo",
        "ohm....ohm....ohm",
        "omo...oomoo...omo",
        "omsoo.omhmo.oosmo",
        "ohhmmmmmmmmmmmmso",
        "ohmjmmmmjmmmmjmso",
        "ohmmmmmmmmmmmmsso",
        "osssssssssssssssso"[:16] + "o",
        "ooooooooooooooooo",
    ]
    parts = []
    for y, row in enumerate(pattern):
        for x, ch in enumerate(row):
            if ch in colors:
                parts.append(rect(x, y, 1, 1, colors[ch]))
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 17 9" '
        'shape-rendering="crispEdges">' + "".join(parts) + "</svg>"
    )
    return to_data_uri(svg)


# 금색, 은색, 동색 왕관 (1등, 2등, 3등)
CROWNS = {
    1: make_crown_uri({"o": "#5c3a00", "h": "#fff3a0", "m": "#ffd700",
                       "s": "#c99700", "j": "#e0203c"}),
    2: make_crown_uri({"o": "#2f3440", "h": "#ffffff", "m": "#cfd6e0",
                       "s": "#8b94a3", "j": "#3b82f6"}),
    3: make_crown_uri({"o": "#3b1f0b", "h": "#f0b07a", "m": "#cd7f32",
                       "s": "#8a5222", "j": "#2ecc71"}),
}

# ------------------------------------------------------------
# 5. 눈 내리는 효과 (작은 네모 눈송이를 떨어뜨려요)
# ------------------------------------------------------------
snow_rng = random.Random(7)
snow_html = ""
for _ in range(70):
    left = snow_rng.randint(0, 100)
    size = snow_rng.choice([4, 6, 8])
    duration = snow_rng.randint(6, 14)
    delay = snow_rng.randint(-14, 0)
    snow_html += (
        f'<div class="snow" style="left:{left}%;width:{size}px;height:{size}px;'
        f'animation-duration:{duration}s;animation-delay:{delay}s;"></div>'
    )

# ------------------------------------------------------------
# 6. 전체 모양(CSS): 배경, 글꼴, 눈, 시상대
# ------------------------------------------------------------
school_uri = to_data_uri(make_school_svg())

st.markdown(
    f"""
<style>
@import url('https://cdn.jsdelivr.net/gh/quiple/galmuri@latest/dist/galmuri.css');

html, body, .stApp, .stApp * {{
    font-family: 'Galmuri11', 'Galmuri9', sans-serif;
}}

.stApp {{
    background-image: url("{school_uri}");
    background-size: cover;
    background-position: center bottom;
    background-attachment: fixed;
    image-rendering: pixelated;
}}
header[data-testid="stHeader"] {{ background: transparent; }}

.block-container {{
    background: rgba(255, 255, 255, 0.88);
    border-radius: 16px;
    border: 4px solid #8b1e1e;
    padding: 2rem 1.5rem 2rem 1.5rem;
    margin-top: 1rem;
    color: #1b1b2f;
}}
.block-container h1, .block-container h2, .block-container h3,
.block-container p, .block-container span, .block-container div {{
    color: #1b1b2f;
}}
.block-container img {{ image-rendering: auto; }}

.snow {{
    position: fixed;
    top: -10px;
    background: #ffffff;
    opacity: 0.9;
    z-index: 9999;
    pointer-events: none;
    animation-name: snowfall;
    animation-timing-function: linear;
    animation-iteration-count: infinite;
}}
@keyframes snowfall {{
    0%   {{ transform: translate(0, -5vh); }}
    50%  {{ transform: translate(20px, 50vh); }}
    100% {{ transform: translate(-10px, 105vh); }}
}}

.podium {{
    display: flex;
    justify-content: center;
    align-items: flex-end;
    gap: 8px;
    margin: 10px 0 20px 0;
}}
.podium-col {{
    display: flex;
    flex-direction: column;
    align-items: center;
    width: 31%;
    text-align: center;
}}
.podium-col img.crown {{
    width: 64px;
    margin-bottom: -6px;
    z-index: 2;
    image-rendering: pixelated;
    filter: drop-shadow(0 2px 2px rgba(0,0,0,0.35));
}}
.podium-col img.food {{
    width: 90%;
    max-width: 110px;
    border-radius: 8px;
    border: 3px solid #ffffff;
    box-shadow: 0 2px 6px rgba(0,0,0,0.3);
}}
.podium-name {{
    font-weight: bold;
    font-size: 0.95rem;
    margin: 4px 0;
    word-break: keep-all;
}}
.podium-block {{
    width: 100%;
    border-radius: 6px 6px 0 0;
    border: 3px solid r
