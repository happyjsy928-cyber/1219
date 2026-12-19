
import streamlit as st
import streamlit.components.v1 as components
import math

# ==========================================
# 1. 웹앱 기본 설정
# ==========================================

st.set_page_config(
    page_title="물리학 기반 놀이터 설계",
    page_icon="🛝",
    layout="wide"
)

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        180deg, #E5F4FF 0%, #F5FAF2 100%
    );
    color: #172B25;
}

/* 글자 색상 */

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp p,
.stApp label,
.stApp li,
.stApp span {
    color: #172B25;
}

[data-testid="stCaptionContainer"] p {
    color: #34483F !important;
    font-weight: 500;
}

/* 점수 표시 영역 */

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 24px;
    border-radius: 16px;
    border: 2px solid #B9D2C2;
}

[data-testid="stMetricValue"] {
    color: #142E24 !important;
    font-weight: 700;
}

[data-testid="stMetricLabel"] p {
    color: #243C32 !important;
}

/* 일반 버튼 */

.stButton > button {
    width: 100%;
    min-height: 55px;
    border-radius: 12px;
    border: 2px solid #638B75;
    background-color: #FFFFFF;
    color: #172B25;
    font-weight: 600;
}

/* 선택된 버튼 */

.stButton > button[kind="primary"] {
    background-color: #267354 !important;
    border: 2px solid #267354 !important;
    color: #FFFFFF !important;
}

.stButton > button[kind="primary"] p,
.stButton > button[kind="primary"] span {
    color: #FFFFFF !important;
}

/* 선택 버튼에 마우스를 올렸을 때 */

.stButton > button:hover {
    border-color: #267354;
    box-shadow: 0 3px 10px #26735430;
}

/* 큰 직사각형 선택 버튼 */

.st-key-angle_choices button {
    min-height: 110px !important;
    border-radius: 16px !important;
}

.st-key-material_choices button,
.st-key-floor_choices button {
    min-height: 140px !important;
    border-radius: 16px !important;
}

/* 펼치기 영역 */

[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #B9D2C2;
    border-radius: 12px;
}

[data-testid="stExpander"] summary {
    color: #172B25 !important;
}

/* 알림 영역 */

[data-testid="stAlert"] p {
    color: #172B25 !important;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. 미끄럼틀 데이터
# ==========================================
# 순서:
# 하강 가속도, 구심가속도,
# 안전성, 경제성, 종합점수

slide_data = {
    (20, "HDPE"):       [1.51, 15.11, 88, 92, 90.0],
    (20, "스테인리스"): [1.97, 19.72, 85, 65, 77.0],
    (20, "FRP"):        [1.05, 10.50, 87, 78, 83.4],

    (25, "HDPE"):       [2.37, 23.68, 83, 92, 86.6],
    (25, "스테인리스"): [2.81, 28.12, 81, 65, 74.6],
    (25, "FRP"):        [1.92, 19.24, 82, 78, 80.4],

    (30, "HDPE"):       [3.21, 32.06, 73, 92, 80.6],
    (30, "스테인리스"): [3.63, 36.30, 71, 65, 68.6],
    (30, "FRP"):        [2.78, 27.81, 73, 78, 75.0],

    (35, "HDPE"):       [4.02, 40.19, 62, 92, 74.0],
    (35, "스테인리스"): [4.42, 44.21, 60, 65, 62.0],
    (35, "FRP"):        [3.62, 36.18, 62, 78, 68.4],

    (40, "HDPE"):       [4.80, 48.02, 48, 92, 65.6],
    (40, "스테인리스"): [5.18, 51.78, 46, 65, 53.6],
    (40, "FRP"):        [4.43, 44.27, 48, 78, 60.0]
}

# ==========================================
# 3. 바닥 소재 데이터
# ==========================================

floor_data = {
    "탄성 고무": [94, 75, 86.4],
    "모래": [68, 90, 76.8],
    "콘크리트": [30, 95, 56.0]
}

friction = {
    "HDPE": 0.20,
    "스테인리스": 0.15,
    "FRP": 0.25
}

material_names = {
    "HDPE": "고밀도 폴리에틸렌",
    "스테인리스": "금속 소재",
    "FRP": "섬유 강화 플라스틱"
}

# ==========================================
# 4. 사용자 선택 저장
# ==========================================

defaults = {
    "step": 0,
    "angle": None,
    "material": None,
    "floor": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def select_option(key, value):
    st.session_state[key] = value


def next_step():
    st.session_state.step += 1


def previous_step():
    st.session_state.step -= 1


def restart():
    for key, value in defaults.items():
        st.session_state[key] = value


step = st.session_state.step

# ==========================================
# 5. 놀이터 그림 생성
# ==========================================

def draw_playground(
    angle=None,
    material=None,
    floor=None,
    show_slide=True
):

    slide_colors = {
        "HDPE": "#F5AD42",
        "스테인리스": "#A7B2BC",
        "FRP": "#5599CC"
    }

    floor_colors = {
        "탄성 고무": "#78AD83",
        "모래": "#DCC18B",
        "콘크리트": "#A6A6A6"
    }

    slide_color = slide_colors.get(
        material, "#B0B8BF"
    )

    floor_color = floor_colors.get(
        floor, "#A6C58A"
    )

    display_angle = angle if angle else 20

    height = 235 - 210 * math.tan(
        math.radians(display_angle)
    )

    slide_svg = ""

    if show_slide:

        ladder = ""

        for i in range(1, 7):

            y = 240 - (240 - height) * i / 7

            ladder += f"""
            <line x1="190" y1="{y}"
                  x2="230" y2="{y}"
                  stroke="#80684E"
                  stroke-width="5"/>
            """

        angle_label = (
            f"{angle}°" if angle else "?"
        )

        slide_svg = f"""
        <line x1="190" y1="{height}"
              x2="190" y2="240"
              stroke="#80684E" stroke-width="9"/>

        <line x1="230" y1="{height}"
              x2="230" y2="240"
              stroke="#80684E" stroke-width="9"/>

        {ladder}

        <path d="M185 {height}
                 L230 {height}
                 L440 235
                 Q455 240 480 235"
              stroke="{slide_color}"
              stroke-width="18"
              stroke-linecap="round"
              stroke-linejoin="round"
              fill="none"/>

        <text x="460" y="215"
              font-size="20"
              font-weight="bold"
              fill="#172B25">
            {angle_label}
        </text>
        """

    floor_label = floor if floor else "미선택"

    svg = f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                margin: 0;
                padding: 0;
                background: transparent;
            }}
            svg {{
                display: block;
                width: 100%;
                height: 340px;
                border-radius: 15px;
                font-family: sans-serif;
            }}
        </style>
    </head>
    <body>

    <svg viewBox="0 0 700 300"
         xmlns="http://www.w3.org/2000/svg">

        <rect width="700" height="300"
              rx="15" fill="#DFF2FF"/>

        <circle cx="610" cy="45" r="27"
                fill="#FFD66B"/>

        <ellipse cx="120" cy="45"
                 rx="50" ry="20" fill="white"/>

        <ellipse cx="150" cy="35"
                 rx="35" ry="23" fill="white"/>

        <rect x="60" y="140"
              width="15" height="100"
              fill="#967453"/>

        <circle cx="67" cy="120" r="45"
                fill="#79B67A"/>

        <rect x="610" y="140"
              width="15" height="100"
              fill="#967453"/>

        <circle cx="617" cy="120" r="45"
                fill="#79B67A"/>

        <rect y="240" width="700" height="60"
              fill="{floor_color}"/>

        {slide_svg}

        <text x="350" y="280"
              font-size="19"
              font-weight="bold"
              text-anchor="middle"
              fill="#172B25">
            바닥 소재 : {floor_label}
        </text>

    </svg>
    </body>
    </html>
    """

    components.html(
        svg,
        height=350,
        scrolling=False
    )

# ==========================================
# 6. 공통 함수
# ==========================================

def navigation_buttons(selected, last=False):

    left, right = st.columns(2)

    left.button(
        "← 이전 단계",
        on_click=previous_step,
        use_container_width=True,
        key=f"back_{step}"
    )

    next_label = (
        "설계 완료 및 결과 확인 →"
        if last else "다음 단계 →"
    )

    right.button(
        next_label,
        on_click=next_step,
        type="primary",
        disabled=selected is None,
        use_container_width=True,
        key=f"next_{step}"
    )


def score_metrics(safety, economy, total):

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "안전성",
        f"{safety:.1f}점"
    )

    col2.metric(
        "경제성",
        f"{economy:.1f}점"
    )

    col3.metric(
        "종합점수",
        f"{total:.1f}점"
    )

# ==========================================
# 7. 공통 제목 및 진행률
# ==========================================

st.title("🛝 나만의 놀이터 설계하기")

st.caption("PLAYGROUND PHYSICS LAB")

if step in [1, 2, 3]:

    st.progress(step / 3)

    st.caption(
        f"설계 진행 단계 : {step} / 3"
    )

elif step == 4:

    st.progress(1.0)

    st.caption("놀이터 설계 완료!")

# ==========================================
# 8. 시작 화면
# ==========================================

if step == 0:

    draw_playground(show_slide=False)

    st.header("물리학으로 설계하는 놀이터")

    st.write(
        "미끄럼틀의 경사각과 소재, "
        "놀이터의 바닥 소재를 직접 선택해 보세요."
    )

    st.write(
        "모든 설계가 완료되면 물리학적 분석과 함께 "
        "안전성, 경제성, 종합점수 및 "
        "놀이터 평가 등급을 확인할 수 있습니다."
    )

    st.button(
        "놀이터 설계 시작하기 →",
        on_click=next_step,
        type="primary",
        use_container_width=True
    )

# ==========================================
# 9. STEP 1 : 경사각 선택
# ==========================================

elif step == 1:

    st.header("STEP 1. 미끄럼틀 경사각 선택")

    st.write(
        "미끄럼틀의 경사각을 선택하세요."
    )

    draw_playground(
        angle=st.session_state.angle
    )

    angles = [20, 25, 30, 35, 40]

    with st.container(key="angle_choices"):

        cols = st.columns(5)

        for col, angle in zip(cols, angles):

            selected = (
                st.session_state.angle == angle
            )

            label = (
                f"✓ {angle}°"
                if selected else f"{angle}°"
            )

            col.button(
                label,
                key=f"angle_{angle}",
                type="primary" if selected else "secondary",
                on_click=select_option,
                args=("angle", angle),
                use_container_width=True
            )

    if st.session_state.angle is not None:

        st.write(
            f"**선택한 경사각 : "
            f"{st.session_state.angle}°**"
        )

    navigation_buttons(
        st.session_state.angle
    )

# ==========================================
# 10. STEP 2 : 미끄럼틀 소재 선택
# ==========================================

elif step == 2:

    st.header("STEP 2. 미끄럼틀 소재 선택")

    st.write(
        "미끄럼틀을 어떤 소재로 제작하시겠습니까?"
    )

    st.caption(
        f"선택한 경사각 : {st.session_state.angle}°"
    )

    draw_playground(
        angle=st.session_state.angle,
        material=st.session_state.material
    )

    materials = ["HDPE", "스테인리스", "FRP"]

    with st.container(key="material_choices"):

        cols = st.columns(3)

        for col, material in zip(cols, materials):

            selected = (
                st.session_state.material == material
            )

            label = (
                f"✓ {material}"
                if selected else material
            )

            col.button(
                label,
                key=f"material_{material}",
                type="primary" if selected else "secondary",
                on_click=select_option,
                args=("material", material),
                use_container_width=True
            )

            col.caption(
                material_names[material]
            )

    if st.session_state.material:

        st.write(
            f"**선택한 소재 : "
            f"{st.session_state.material}**"
        )

    navigation_buttons(
        st.session_state.material
    )

# ==========================================
# 11. STEP 3 : 바닥 소재 선택
# ==========================================

elif step == 3:

    st.header("STEP 3. 바닥 소재 선택")

    st.write(
        "놀이터의 바닥 소재를 선택하세요."
    )

    st.caption(
        f"미끄럼틀 : {st.session_state.angle}°"
        f" / {st.session_state.material}"
    )

    draw_playground(
        angle=st.session_state.angle,
        material=st.session_state.material,
        floor=st.session_state.floor
    )

    floors = ["탄성 고무", "모래", "콘크리트"]

    with st.container(key="floor_choices"):

        cols = st.columns(3)

        for col, floor in zip(cols, floors):

            selected = (
                st.session_state.floor == floor
            )

            label = (
                f"✓ {floor}"
                if selected else floor
            )

            col.button(
                label,
                key=f"floor_{floor}",
                type="primary" if selected else "secondary",
                on_click=select_option,
                args=("floor", floor),
                use_container_width=True
            )

    if st.session_state.floor:

        st.write(
            f"**선택한 바닥 소재 : "
            f"{st.session_state.floor}**"
        )

    navigation_buttons(
        st.session_state.floor,
        last=True
    )

# ==========================================
# 12. 최종 결과 화면
# ==========================================

elif step == 4:

    angle = st.session_state.angle
    material = st.session_state.material
    floor = st.session_state.floor

    (
        acceleration,
        centripetal,
        slide_safety,
        slide_economy,
        slide_total
    ) = slide_data[(angle, material)]

    (
        floor_safety,
        floor_economy,
        floor_total
    ) = floor_data[floor]

    # 전체 점수 계산

    total_safety = (
        slide_safety + floor_safety
    ) / 2

    total_economy = (
        slide_economy + floor_economy
    ) / 2

    final_score = (
        total_safety * 0.6
        + total_economy * 0.4
    )

    # 평가 등급

    if total_safety < 60:

        grade = "D"
        message = "안전성을 우선적으로 개선해야 합니다."

    elif final_score >= 85 and total_safety >= 85:

        grade = "A"
        message = "모의 평가 기준에서 우수한 설계입니다."

    elif final_score >= 75 and total_safety >= 75:

        grade = "B"
        message = "비교적 균형 잡힌 설계입니다."

    else:

        grade = "C"
        message = "설계 조건의 개선이 필요합니다."

    # ======================================
    # 12-1. 완성된 놀이터
    # ======================================

    st.header("🎉 놀이터 설계 완료!")

    draw_playground(
        angle=angle,
        material=material,
        floor=floor
    )

    st.write(f"**미끄럼틀 경사각 :** {angle}°")
    st.write(f"**미끄럼틀 소재 :** {material}")
    st.write(f"**바닥 소재 :** {floor}")

    # ======================================
    # 12-2. 전체 평가
    # ======================================

    st.divider()

    st.header("1. 놀이터 종합 평가")

    score_metrics(
        total_safety,
        total_economy,
        final_score
    )

    st.write(
        f"안전성 : {total_safety:.1f} / 100"
    )
    st.progress(total_safety / 100)

    st.write(
        f"경제성 : {total_economy:.1f} / 100"
    )
    st.progress(total_economy / 100)

    st.write(
        f"종합점수 : {final_score:.1f} / 100"
    )
    st.progress(final_score / 100)

    st.subheader(
        f"모의 설계 평가 등급 : {grade} 등급"
    )

    if grade == "A":
        st.success(message)

    elif grade == "B":
        st.info(message)

    elif grade == "C":
        st.warning(message)

    else:
        st.error(message)

    st.caption(
        "탐구용 가상 평가 결과이며 "
        "실제 시설의 안전 인증이 아닙니다."
    )

    # ======================================
    # 12-3. 미끄럼틀 상세 평가
    # ======================================

    st.divider()

    st.header("2. 미끄럼틀 상세 평가")

    score_metrics(
        slide_safety,
        slide_economy,
        slide_total
    )

    st.subheader("미끄럼틀의 물리량")

    col1, col2 = st.columns(2)

    col1.metric(
        "하강 가속도",
        f"{acceleration:.2f} m/s²"
    )

    col2.metric(
        "구심가속도",
        f"{centripetal:.2f} m/s²"
    )

    # ======================================
    # 하강 가속도 분석
    # ======================================

    st.subheader("① 하강 가속도가 결정되는 원리")

    st.latex(
        r"a=g(\sin\theta-\mu\cos\theta)"
    )

    st.write(
        "미끄럼틀의 하강 가속도는 중력가속도, "
        "경사각, 운동마찰계수에 의해 결정됩니다."
    )

    st.markdown("**경사각의 영향**")

    st.write(
        "경사각이 커지면 경사면과 나란한 "
        "중력 성분이 증가합니다. 동시에 "
        "수직항력이 감소하여 운동마찰력도 "
        "작아집니다. 따라서 다른 조건이 같다면 "
        "경사각이 커질수록 하강 가속도가 증가합니다."
    )

    st.latex(r"F_{\parallel}=mg\sin\theta")

    st.latex(r"N=mg\cos\theta")

    st.markdown("**미끄럼틀 소재의 영향**")

    st.latex(r"f_k=\mu_k mg\cos\theta")

    st.write(
        "미끄럼틀 소재에 따라 이용자와 "
        "미끄럼틀 사이의 마찰 특성이 달라집니다. "
        "운동마찰계수가 클수록 운동을 방해하는 "
        "마찰력이 증가하여 하강 가속도가 감소합니다."
    )

    st.table({
        "미끄럼틀 소재": [
            "스테인리스",
            "HDPE",
            "FRP"
        ],
        "가정된 운동마찰계수": [
            0.15,
            0.20,
            0.25
        ]
    })

    st.markdown("**선택한 미끄럼틀의 분석**")

    st.write(
        f"선택한 경사각은 {angle}°이고, "
        f"{material}의 가정된 운동마찰계수는 "
        f"{friction[material]:.2f}입니다."
    )

    st.write(
        f"제공된 자료에서 이 조건의 하강 가속도는 "
        f"{acceleration:.2f} m/s²입니다."
    )

    if material == "스테인리스":

        st.write(
            "스테인리스는 세 소재 중 가장 작은 "
            "마찰계수를 갖는 것으로 가정했습니다. "
            "따라서 동일한 경사각에서 마찰력의 "
            "영향이 상대적으로 작습니다."
        )

    elif material == "HDPE":

        st.write(
            "HDPE는 세 소재 중 중간 크기의 "
            "마찰계수를 갖는 것으로 가정했습니다. "
            "동일한 경사각에서 하강 가속도 역시 "
            "다른 두 소재의 중간 수준으로 나타납니다."
        )

    else:

        st.write(
            "FRP는 세 소재 중 가장 큰 "
            "마찰계수를 갖는 것으로 가정했습니다. "
            "따라서 동일한 경사각에서 마찰력의 "
            "영향이 상대적으로 큽니다."
        )

    st.caption(
        "마찰계수는 실제 측정값이 아닌 "
        "탐구 모델의 가정값입니다."
    )

    # ======================================
    # 구심가속도 분석
    # ======================================

    st.subheader("② 구심가속도가 결정되는 원리")

    st.latex(r"a_c=\frac{v^2}{r}")

    st.write(
        "미끄럼틀의 곡선 구간에서는 "
        "이용자의 운동 방향이 변화합니다. "
        "이때 곡률 중심 방향의 구심가속도가 "
        "발생합니다."
    )

    st.markdown("**속력의 영향**")

    st.write(
        "곡률반경이 일정할 때 구심가속도는 "
        "속력의 제곱에 비례합니다. "
        "하강 과정에서 속력이 증가하면 "
        "곡선 구간에서 운동 방향을 변화시키는 데 "
        "필요한 구심가속도도 증가합니다."
    )

    st.markdown("**곡률반경의 영향**")

    st.write(
        "속력이 일정할 때 곡률반경이 작을수록 "
        "구심가속도가 커집니다. "
        "반대로 곡률반경이 클수록 "
        "운동 방향의 변화가 완만해집니다."
    )

    st.markdown("**하강 가속도와 구심가속도의 관계**")

    st.write(
        "정지 상태에서 일정한 가속도로 "
        "경사면을 이동한다고 가정하면 "
        "다음 관계가 성립합니다."
    )

    st.latex(r"v^2=2aL")

    st.write(
        "이를 구심가속도 공식에 대입하면 "
        "다음과 같이 나타낼 수 있습니다."
    )

    st.latex(r"a_c=\frac{2aL}{r}")

    st.write(
        "따라서 이동 거리와 곡률반경이 일정한 "
        "단순화된 모델에서는 하강 가속도가 "
        "커질수록 구심가속도도 커집니다."
    )

    st.markdown("**선택한 미끄럼틀의 분석**")

    st.write(
        "제공된 탐구 모델은 미끄럼틀의 "
        "이동 거리 15m, 곡률반경 3m를 "
        "가정하고 있습니다."
    )

    st.write(
        f"선택한 조건에서 제공된 하강 가속도는 "
        f"{acceleration:.2f} m/s²이며, "
        f"구심가속도는 {centripetal:.2f} m/s²입니다."
    )

    st.write(
        "경사각과 마찰계수는 하강 가속도에 "
        "영향을 주고, 하강 가속도는 속력의 "
        "변화를 통해 구심가속도에도 "
        "간접적으로 영향을 줍니다."
    )

    st.caption(
        "물리량은 제공된 표의 값을 사용하며 "
        "별도로 점수에 중복 반영하지 않습니다. "
        "실제 곡선 구간의 속력 변화 등은 "
        "이 단순화된 모델에 포함되지 않습니다."
    )

    # ======================================
    # 12-4. 바닥 소재 상세 평가
    # ======================================

    st.divider()

    st.header("3. 바닥 소재 상세 평가")

    score_metrics(
        floor_safety,
        floor_economy,
        floor_total
    )

    st.write(
        "바닥 소재의 안전성은 마찰력, "
        "관성과 관련된 운동 상태 변화, "
        "충격 흡수 정도를 종합적으로 "
        "고려하여 평가하였습니다."
    )

    # ======================================
    # 마찰력
    # ======================================

    st.subheader("① 마찰력")

    st.latex(r"f_k=\mu_k N")

    st.write(
        "마찰력은 두 물체의 접촉면에서 "
        "상대적인 운동을 방해하는 힘입니다. "
        "운동마찰력의 크기는 운동마찰계수와 "
        "수직항력에 의해 결정됩니다."
    )

    st.write(
        "놀이터에서는 바닥과 신발 사이의 "
        "정지마찰력이 미끄러짐을 방지하고, "
        "미끄러지는 상황에서는 운동마찰력이 "
        "운동 상태를 변화시키는 역할을 합니다."
    )

    st.write(
        "적절한 마찰은 미끄러짐을 줄이는 데 "
        "도움이 되지만, 마찰계수는 소재뿐 아니라 "
        "표면의 거칠기, 습기, 신발의 종류 등에 "
        "따라 달라질 수 있습니다."
    )

    # ======================================
    # 관성
    # ======================================

    st.subheader("② 관성과 운동 상태의 변화")

    st.write(
        "관성은 물체가 기존의 운동 상태를 "
        "유지하려는 성질입니다. "
        "운동 중인 물체는 외부의 알짜힘이 "
        "작용하지 않으면 기존의 속도를 유지합니다."
    )

    st.latex(r"F_{\mathrm{net}}=ma")

    st.write(
        "이용자가 이동하거나 바닥에 접촉할 때 "
        "마찰력과 바닥의 접촉력이 작용하여 "
        "운동 상태가 변화합니다."
    )

    st.write(
        "바닥 소재에 따라 이러한 힘이 작용하는 "
        "방식과 운동 상태가 변화하는 과정이 "
        "달라질 수 있습니다."
    )

    st.caption(
        "관성 자체는 물체의 질량에 의해 "
        "결정되므로 바닥 소재가 관성의 크기를 "
        "변화시키는 것은 아닙니다."
    )

    # ======================================
    # 충격 흡수
    # ======================================

    st.subheader("③ 충격 흡수 정도")

    st.latex(
        r"I=\Delta p=F_{\mathrm{avg}}\Delta t"
    )

    st.latex(
        r"F_{\mathrm{avg}}=\frac{\Delta p}{\Delta t}"
    )

    st.write(
        "운동량의 변화량이 일정하다면 "
        "충돌 시간이 길어질수록 "
        "평균 충격력은 작아집니다."
    )

    st.write(
        "변형이 가능한 바닥 소재는 충돌 과정에서 "
        "변형되며 충돌 시간을 늘릴 수 있습니다. "
        "또한 운동에너지의 일부를 내부 변형, "
        "열 등의 형태로 소산할 수 있습니다."
    )

    st.write(
        "충격 완화 성능은 단순히 탄성의 크기만으로 "
        "결정되지 않으며 소재의 두께, 변형 특성, "
        "에너지 소산 능력 등에도 영향을 받습니다."
    )

    # ======================================
    # 선택한 바닥 소재의 물리적 분석
    # ======================================

    st.subheader(
        f"④ 선택한 바닥 소재 분석 : {floor}"
    )

    if floor == "탄성 고무":

        st.markdown("**마찰력**")

        st.write(
            "고무 표면은 신발과의 접촉 과정에서 "
            "마찰을 제공하여 미끄러짐을 줄이는 데 "
            "도움이 될 수 있습니다."
        )

        st.markdown("**관성과 운동 상태 변화**")

        st.write(
            "바닥과의 접촉 과정에서 마찰력과 "
            "고무의 변형에 따른 접촉력이 작용하여 "
            "이용자의 운동 상태를 변화시킵니다."
        )

        st.markdown("**충격 흡수**")

        st.write(
            "탄성 고무는 외부 힘에 의해 변형되며 "
            "충돌 시간을 늘릴 수 있습니다. "
            "점탄성에 의해 충격 에너지의 일부가 "
            "소산되어 충격 완화에 기여합니다."
        )

        st.markdown("**종합 분석**")

        st.write(
            "제공된 평가 모델에서는 이러한 특성을 "
            "종합적으로 고려하여 탄성 고무에 "
            "94점의 안전성 점수를 부여했습니다."
        )

    elif floor == "모래":

        st.markdown("**마찰력**")

        st.write(
            "모래는 입자로 구성되어 있으며 "
            "입자 사이의 마찰과 입자의 이동이 "
            "이용자의 운동에 영향을 줍니다. "
            "다만 모래의 상태에 따라 발이 "
            "미끄러지거나 불안정해질 수 있습니다."
        )

        st.markdown("**관성과 운동 상태 변화**")

        st.write(
            "운동 중인 이용자가 모래에 접촉하면 "
            "모래 입자의 이동과 재배열 과정에서 "
            "저항력이 작용하여 운동 상태가 "
            "변화할 수 있습니다."
        )

        st.markdown("**충격 흡수**")

        st.write(
            "모래는 충돌 과정에서 입자가 이동하고 "
            "재배열되면서 에너지를 분산하고 "
            "소산할 수 있습니다."
        )

        st.write(
            "그러나 충격 완화 성능은 모래의 깊이, "
            "다짐 정도, 수분 상태에 따라 달라집니다."
        )

        st.markdown("**종합 분석**")

        st.write(
            "제공된 평가 모델에서는 충격 완화 "
            "가능성과 표면의 불안정성 등을 고려하여 "
            "모래에 68점의 안전성 점수를 부여했습니다."
        )

    else:

        st.markdown("**마찰력**")

        st.write(
            "콘크리트와 신발 사이의 마찰은 "
            "표면의 거칠기와 습기 등에 따라 "
            "달라집니다. 콘크리트라고 해서 "
            "항상 마찰력이 작은 것은 아닙니다."
        )

        st.markdown("**관성과 운동 상태 변화**")

        st.write(
            "콘크리트는 변형이 적은 단단한 소재로, "
            "충돌 과정에서 운동 상태가 짧은 시간에 "
            "변화할 수 있습니다."
        )

        st.markdown("**충격 흡수**")

        st.write(
            "콘크리트는 일반적으로 충돌 과정에서 "
            "변형이 적고 충격 에너지의 흡수 및 "
            "소산에 불리한 특성을 보입니다."
        )

        st.write(
            "같은 운동량 변화가 짧은 시간 동안 "
            "일어나면 평균 충격력이 증가합니다."
        )

        st.markdown("**종합 분석**")

        st.write(
            "제공된 평가 모델에서는 충격 완화에 "
            "불리한 특성을 고려하여 콘크리트에 "
            "30점의 안전성 점수를 부여했습니다."
        )

    st.caption(
        "바닥 소재별 안전성 점수는 "
        "제공된 가상 평가값이며, "
        "각 물리적 요소의 실측 결과를 "
        "합산한 점수는 아닙니다."
    )

    # ======================================
    # 12-5. 개선 방안
    # ======================================

    st.divider()

    st.header("4. 설계 개선 방안")

    improvements = []

    if angle >= 30:

        improvements.append(
            "경사각이 작은 조건과 비교하여 "
            "하강 가속도와 구심가속도의 "
            "변화를 확인해 보세요."
        )

    if material == "스테인리스":

        improvements.append(
            "HDPE 또는 FRP와 비교하여 "
            "마찰계수와 하강 가속도의 "
            "관계를 확인해 보세요."
        )

    if floor == "콘크리트":

        improvements.append(
            "충격 완화 특성이 다른 "
            "탄성 고무 또는 모래와 "
            "평가 결과를 비교해 보세요."
        )

    elif floor == "모래":

        improvements.append(
            "탄성 고무와 비교하여 "
            "충격 흡수 특성과 경제성의 "
            "차이를 확인해 보세요."
        )

    if improvements:

        for item in improvements:
            st.write("• " + item)

    else:

        st.write(
            "현재 가상 평가 모델에서 "
            "별도의 개선 항목이 제시되지 않습니다."
        )

    # ======================================
    # 12-6. 평가 기준
    # ======================================

    with st.expander(
        "점수 산출 기준 및 평가의 한계"
    ):

        st.latex(
            r"S=\frac{S_{slide}+S_{floor}}{2}"
        )

        st.latex(
            r"E=\frac{E_{slide}+E_{floor}}{2}"
        )

        st.latex(r"T=0.6S+0.4E")

        st.write(
            "S는 전체 안전성, E는 전체 경제성, "
            "T는 최종 종합점수입니다."
        )

        st.table({
            "등급": ["A", "B", "C", "D"],
            "평가 기준": [
                "안전성 85 이상, 총점 85 이상",
                "안전성 75 이상, 총점 75 이상 (A 제외)",
                "A, B, D에 해당하지 않는 경우",
                "안전성 60 미만"
            ]
        })

        st.write(
            "안전성 및 경제성 점수는 "
            "제공된 가상 평가표를 사용합니다."
        )

        st.warning(
            "본 웹앱은 물리학 탐구를 위한 "
            "가상 평가 프로그램입니다. "
            "실제 놀이터의 안전성을 인증하지 않으며 "
            "실제 시설의 안전성은 관련 안전기준과 "
            "전문적인 검사를 통해 판단해야 합니다."
        )

    # ======================================
    # 12-7. 다시 설계하기
    # ======================================

    st.divider()

    col1, col2 = st.columns(2)

    col1.button(
        "← 이전 단계로 돌아가기",
        on_click=previous_step,
        use_container_width=True
    )

    col2.button(
        "🔄 처음부터 다시 설계하기",
        on_click=restart,
        type="primary",
        use_container_width=True
    )

# ==========================================
# 13. 하단 문구
# ==========================================

st.divider()

st.caption(
    "PLAYGROUND PHYSICS LAB | "
    "물리학 기반 놀이터 설계"
)
