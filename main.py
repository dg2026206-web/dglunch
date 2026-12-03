# main.py
# 두근두근 급식실 - 스트림릿 앱 (겨울 크리스마스 픽셀 학교 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import base64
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
# 3. 픽셀 그림 만들기 도구들
# ------------------------------------------------------------
def rect(x, y, w, h, color):
    """SVG 사각형 한 개를 글자로 만들어 주는 함수 (픽셀 한 덩어리)"""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>'


def to_data_uri(svg_text):
    """SVG 글자를 브라우저가 바로 읽을 수 있는 주소(base64)로 바꿔 줍니다."""
    encoded = base64.b64encode(svg_text.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{encoded}"


def pixel_tree(cx, top):
    """크리스마스 트리를 픽셀로 그립니다. (cx: 가운데 x좌표, top: 맨 위 y좌표)"""
    parts = []
    # 트리 잎: 줄이 내려갈수록 점점 넓어져요.
    for i in range(8):
        w = 2 * i + 3
        color = "#1f7a3a" if i % 2 == 0 else "#2a9d4b"
        parts.append(rect(cx - w // 2, top + i * 2, w, 2, color))
    # 나무 기둥
    parts.append(rect(cx - 1, top + 16, 3, 4, "#6b3b2a"))
    # 꼭대기 별
    parts.append(rect(cx - 1, top - 3, 3, 3, "#ffd84d"))
    # 반짝이는 전구
    lights = [(0, 4, "#ff4d4d"), (-3, 8, "#ffd84d"), (3, 9, "#4da6ff"),
              (-1, 12, "#ff4d4d"), (-5, 14, "#4da6ff"), (4, 14, "#ffd84d")]
    for dx, dy, c in lights:
        parts.append(rect(cx + dx, top + dy, 1, 1, c))
    # 눈 쌓인 느낌
    parts.append(rect(cx - 1, top + 1, 2, 1, "#ffffff"))
    return "".join(parts)


def make_school_svg():
    """겨울 밤 크리스마스 학교 풍경을 픽셀 SVG로 만듭니다."""
    p = []
    # 밤하늘 (색이 다른 띠를 쌓아서 그라데이션 느낌)
    for y, h, c in [(0, 20, "#0b1d4d"), (20, 20, "#14306b"),
                    (40, 20, "#1f4a8a"), (60, 15, "#3a6ea5")]:
        p.append(rect(0, y, 160, h, c))
    # 별
    for x, y in [(10, 6), (30, 14), (55, 5), (75, 12), (100, 7),
                 (120, 16), (145, 8), (150, 25), (20, 30), (90, 24)]:
        p.append(rect(x, y, 1, 1, "#ffffff"))
    # 달
    p.append(rect(128, 10, 8, 8, "#fff3b0"))
    p.append(rect(126, 12, 12, 4, "#fff3b0"))
    p.append(rect(130, 10, 3, 3, "#ffe680"))
    # 땅 (눈 쌓인 운동장)
    p.append(rect(0, 72, 160, 18, "#f4f8ff"))
    p.append(rect(0, 80, 160, 10, "#dfe9f5"))

    # ----- 학교 건물 -----
    p.append(rect(35, 42, 90, 30, "#b5533c"))      # 벽돌 벽
    p.append(rect(30, 36, 100, 6, "#6b3b2a"))      # 지붕
    p.append(rect(30, 34, 100, 2, "#ffffff"))      # 지붕 위 눈
    p.append(rect(68, 26, 24, 16, "#b5533c"))      # 가운데 탑
    p.append(rect(66, 22, 28, 4, "#6b3b2a"))       # 탑 지붕
    p.append(rect(66, 20, 28, 2, "#ffffff"))       # 탑 지붕 눈
    p.append(rect(77, 28, 6, 6, "#fff3b0"))        # 시계
    p.append(rect(79, 29, 1, 3, "#333333"))
    p.append(rect(79, 31, 2, 1, "#333333"))
    # 창문 (불 켜진 노란 창)
    for x in [40, 52, 98, 110]:
        for y in [46, 58]:
            p.append(rect(x, y, 8, 6, "#ffe27a"))
            p.append(rect(x + 3, y, 1, 6, "#b5533c"))
            p.append(rect(x, y + 2, 8, 1, "#b5533c"))
            p.append(rect(x, y - 1, 8, 1, "#ffffff"))  # 창틀 눈
    # 현관문과 계단
    p.append(rect(74, 58, 12, 14, "#5a3422"))
    p.append(rect(80, 58, 1, 14, "#3b2114"))
    p.append(rect(72, 72, 16, 2, "#ffffff"))
    # 문 위 크리스마스 리스(화환)
    p.append(rect(78, 52, 4, 4, "#2a9d4b"))
    p.append(rect(79, 53, 2, 2, "#b5533c"))
    p.append(rect(79, 55, 2, 1, "#ff4d4d"))

    # ----- 크리스마스 트리 두 그루 -----
    p.append(pixel_tree(16, 50))
    p.append(pixel_tree(148, 50))

    # ----- 눈사람 -----
    p.append(rect(130, 62, 9, 10, "#ffffff"))      # 몸
    p.append(rect(131, 55, 7, 7, "#ffffff"))       # 머리
    p.append(rect(132, 57, 1, 1, "#222222"))       # 눈
    p.append(rect(136, 57, 1, 1, "#222222"))
    p.append(rect(134, 59, 3, 1, "#ff8c1a"))       # 당근 코
    p.append(rect(131, 52, 7, 3, "#222222"))       # 모자
    p.append(rect(130, 54, 9, 1, "#222222"))
    p.append(rect(131, 61, 7, 1, "#d62828"))       # 목도리
    p.append(rect(134, 64, 1, 1, "#222222"))       # 단추
    p.append(rect(134, 67, 1, 1, "#222222"))

    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 90" '
        'preserveAspectRatio="xMidYMax slice" shape-rendering="crispEdges">'
        + "".join(p) + "</svg>"
    )
    return svg


def make_crown_uri(main_color, dark_color):
    """픽셀 왕관 그림을 만듭니다. (main_color: 밝은 색, dark_color: 어두운 색)"""
    pattern = [
        "x....x....x",
        "xx..xxx..xx",
        "xxxxxxxxxxx",
        "xxxxxxxxxxx",
        "ddddddddddd",
    ]
    parts = []
    for row_index, row in enumerate(pattern):
        for col_index, ch in enumerate(row):
            if ch == "x":
                parts.append(rect(col_index, row_index, 1, 1, main_color))
            elif ch == "d":
                parts.append(rect(col_index, row_index, 1, 1, dark_color))
    # 가운데 보석
    parts.append(rect(5, 3, 1, 1, "#ff4d6d"))
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 11 5" '
        'shape-rendering="crispEdges">' + "".join(parts) + "</svg>"
    )
    return to_data_uri(svg)


# 금색, 은색, 동색 왕관 (1등, 2등, 3등)
CROWNS = {
    1: make_crown_uri("#ffd700", "#b8860b"),
    2: make_crown_uri("#e0e0e0", "#8a8a8a"),
    3: make_crown_uri("#cd7f32", "#7a4a1a"),
}

# ------------------------------------------------------------
# 4. 눈 내리는 효과 만들기 (작은 네모 눈송이를 여러 개 떨어뜨려요)
# ------------------------------------------------------------
rng = random.Random(7)  # 매번 같은 눈 모양이 나오도록 씨앗 값 고정
snow_html = ""
for _ in range(60):
    left = rng.randint(0, 100)            # 가로 위치(%)
    size = rng.choice([4, 6, 8])          # 눈송이 크기(px)
    duration = rng.randint(6, 14)         # 떨어지는 시간(초)
    delay = rng.randint(-14, 0)           # 시작 시간을 제각각으로
    snow_html += (
        f'<div class="snow" style="left:{left}%;width:{size}px;height:{size}px;'
        f'animation-duration:{duration}s;animation-delay:{delay}s;"></div>'
    )

# ------------------------------------------------------------
# 5. 전체 모양(CSS) 적용: 배경, 글꼴, 눈, 시상대
# ------------------------------------------------------------
school_uri = to_data_uri(make_school_svg())

st.markdown(
    f"""
<style>
@import url('https://cdn.jsdelivr.net/gh/quiple/galmuri@latest/dist/galmuri.css');

/* 전체 글꼴: 픽셀 느낌 한글 글꼴 (불러오지 못하면 기본 글꼴 사용) */
html, body, .stApp, .stApp * {{
    font-family: 'Galmuri11', 'Galmuri9', sans-serif;
}}

/* 배경: 픽셀 학교 그림을 화면 전체에 고정 */
.stApp {{
    background-image: url("{school_uri}");
    background-size: cover;
    background-position: center bottom;
    background-attachment: fixed;
    image-rendering: pixelated;
}}
header[data-testid="stHeader"] {{ background: transparent; }}

/* 글이 잘 보이도록 가운데 내용 영역은 반투명 흰색 */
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

/* 눈송이 */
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

/* 시상대 */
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
    border: 3px solid rgba(0,0,0,0.35);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    font-weight: bold;
}}
.gold   {{ background: linear-gradient(#ffe66d, #e0b400); height: 120px; }}
.silver {{ background: linear-gradient(#f2f2f2, #b5b5b5); height: 90px; }}
.bronze {{ background: linear-gradient(#e29a5a, #a8642a); height: 65px; }}
.podium-block .rank {{ font-size: 1.3rem; }}

/* 4등 이후 순위 카드 */
.rank-card {{
    background: #f3f6ff;
    border: 2px solid #9db4e0;
    border-radius: 8px;
    padding: 8px 12px;
    margin-bottom: 6px;
}}
.rank-card .cheer {{ font-size: 0.85rem; color: #555555; }}
</style>
<div>{snow_html}</div>
""",
    unsafe_allow_html=True,
)

# ------------------------------------------------------------
# 6. 제목
# ------------------------------------------------------------
st.title("🎄 두근두근 급식실 ❄️")
st.subheader("12월 3일(목) 점심 메뉴")

# ------------------------------------------------------------
# 7. 하트 수 저장하기
# session_state는 화면이 새로고침되어도 값을 기억해 주는 저장 공간이에요.
# ------------------------------------------------------------
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_images}


def add_heart(menu_name):
    """버튼을 누르면 해당 메뉴의 하트 수를 1 올립니다."""
    st.session_state["hearts"][menu_name] += 1


# ------------------------------------------------------------
# 8. 하트 순위 계산하기
# 하트가 많은 순서대로 정렬합니다. (하트 수가 같으면 원래 메뉴 순서 유지)
# ------------------------------------------------------------
ranking = sorted(st.session_state["hearts"].items(), key=lambda item: -item[1])
total_hearts = sum(st.session_state["hearts"].values())

# ------------------------------------------------------------
# 9. 시상대 (1~3등)
# 시상대는 보기 좋게 2등 - 1등 - 3등 순서로 배치합니다.
# ------------------------------------------------------------
st.markdown("### 🏆 하트 순위 시상대")

if total_hearts == 0:
    st.caption("아직 하트가 없어요. 아래에서 마음에 드는 메뉴에 하트를 눌러 주세요!")

podium_style = {1: "gold", 2: "silver", 3: "bronze"}
podium_html = '<div class="podium">'
for place in [2, 1, 3]:
    name, hearts = ranking[place - 1]
    podium_html += (
        '<div class="podium-col">'
        f'<img src="{CROWNS[place]}" style="width:50px;image-rendering:pixelated;">'
        f'<img class="food" src="{menu_images[name]}">'
        f'<div class="podium-name">{name}</div>'
        f'<div class="podium-block {podium_style[place]}">'
        f'<span class="rank">{place}등</span>'
        f'<span>❤️ {hearts}</span>'
        '</div></div>'
    )
podium_html += "</div>"
st.markdown(podium_html, unsafe_allow_html=True)

# ------------------------------------------------------------
# 10. 4등부터 나머지 순위 (왕관 없이 표시 + 응원 문구)
# ------------------------------------------------------------
st.markdown("### 📋 나머지 순위")
for rank_number, (name, hearts) in enumerate(ranking[3:], start=4):
    st.markdown(
        '<div class="rank-card">'
        f'<b>{rank_number}등</b> · {name} · ❤️ {hearts}<br>'
        '<span class="cheer">다음엔 더 맛있게 분발하세요~!</span>'
        '</div>',
        unsafe_allow_html=True,
    )

st.divider()

# ------------------------------------------------------------
# 11. 메뉴 목록과 하트 버튼 (그림 / 이름 / 하트 버튼)
# ------------------------------------------------------------
st.markdown("### 💌 마음에 드는 메뉴에 하트를 눌러 주세요")

for menu, image_url in menu_images.items():
    col_img, col_name, col_btn = st.columns([2, 3, 2], vertical_alignment="center")

    with col_img:
        st.image(image_url, use_container_width=True)

    with col_name:
        st.write(f"**{menu}**")

    with col_btn:
        count = st.session_state["hearts"][menu]
        st.button(
            f"❤️ {count}",
            key=f"heart_{menu}",      # 버튼마다 서로 다른 이름표(key)
            on_click=add_heart,       # 누르면 add_heart 함수 실행
            args=(menu,),             # 함수에 메뉴 이름 전달
        )
