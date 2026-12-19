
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
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #D5E5D5;
}

h1, h2, h3, p, label {
    color: #294536;
}

.stButton > button {
    width: 100%;
    min-height: 50px;
    border-radius: 12px;
    font-weight: bold;
}

[data-testid="stRadio"] {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. 미끄럼틀 데이터
# ==========================================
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

# ==========================================
# 4. 사용자 선택 및 진행 단계 저장
# ==========================================

defaults = {
    "step": 0,
    "angle": 20,
    "material": "HDPE",
    "floor": "탄성 고무"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def next_step():
    st.session_state.step += 1


def previous_step():
    st.session_state.step -= 1


def restart():
    for key, value in defaults.items():
        st.session_state[key] = value

    for key in [
        "angle_widget",
        "material_widget",
        "floor_widget"
    ]:
        if key in st.session_state:
            del st.session_state[key]


step = st.session_state.step

# ==========================================
# 5. 놀이터 그림 생성 함수
# SVG 출력 오류 수정
# ==========================================

def draw_playground(
    angle=20,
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

    height = 235 - 210 * math.tan(
        math.radians(angle)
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

        slide_svg = f"""
        <line x1="190" y1="{height}"
              x2="190" y2="240"
              stroke="#80684E" stroke-width="9"/>

        <line x1="230" y1="{height}"
              x2="230" y2="240"
              stroke="#80684E" stroke-width="9"/>

        {ladder}

        <path d="M 185 {height}
                 L 230 {height}
                 L 440 235
                 Q 455 240 480 235"
              stroke="{slide_color}"
              stroke-width="18"
              stroke-linecap="round"
              stroke-linejoin="round"
              fill="none"/>

        <text x="460" y="215"
              font-size="19"
              fill="#294536">
            {angle}°
        </text>
        """

    floor_label = floor if floor else "설계 중"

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
         xmlns="http://www.w3.org/2000/svg"
         preserveAspectRatio="xMidYMid meet">

        <!-- 하늘 -->
        <rect width="700" height="300"
              rx="15" fill="#DFF2FF"/>

        <!-- 태양 -->
        <circle cx="610" cy="45" r="27"
                fill="#FFD66B"/>

        <!-- 구름 -->
        <ellipse cx="120" cy="45"
                 rx="50" ry="20" fill="white"/>

        <ellipse cx="150" cy="35"
                 rx="35" ry="23" fill="white"/>

        <!-- 왼쪽 나무 -->
        <rect x="60" y="140"
              width="15" height="100"
              fill="#967453"/>

        <circle cx="67" cy="120" r="45"
                fill="#79B67A"/>

        <!-- 오른쪽 나무 -->
        <rect x="610" y="140"
              width="15" height="100"
              fill="#967453"/>

        <circle cx="617" cy="120" r="45"
                fill="#79B67A"/>

        <!-- 바닥 -->
        <rect y="240" width="700" height="60"
              fill="{floor_color}"/>

        <!-- 미끄럼틀 -->
        {slide_svg}

        <!-- 바닥 소재 표시 -->
        <text x="350" y="280"
              font-size="19"
              text-anchor="middle"
              fill="#294536">
            바닥 소재 : {floor_label}
        </text>

    </svg>

    </body>
    </html>
    """

    # SVG가 코드로 노출되지 않도록
    # HTML 컴포넌트로 직접 출력

    components.html(
        svg,
        height=350,
        scrolling=False
    )


# ==========================================
# 6. 공통 제목 및 진행 상황
# ==========================================

st.title("🛝 나만의 놀이터 설계하기")

st.caption("PLAYGROUND PHYSICS LAB")

if step in [1, 2, 3]:

    st.progress(step / 3)

    st.caption(f"설계 진행 단계 : {step} / 3")

elif step == 4:

    st.progress(1.0)

    st.caption("놀이터 설계 완료!")

# ==========================================
# 7. 시작 화면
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
# 8. STEP 1 : 미끄럼틀 경사각 선택
# ==========================================

elif step == 1:

    st.header("STEP 1. 미끄럼틀 경사각 선택")

    st.write(
        "어떤 경사각의 미끄럼틀을 설치하시겠습니까?"
    )

    angles = [20, 25, 30, 35, 40]

    angle = st.radio(
        "경사각을 선택하세요.",
        angles,
        index=angles.index(st.session_state.angle),
        format_func=lambda x: f"{x}°",
        horizontal=True,
        key="angle_widget"
    )

    st.session_state.angle = angle

    draw_playground(angle=angle)

    col1, col2 = st.columns(2)

    col1.button(
        "← 이전",
        on_click=previous_step,
        use_container_width=True
    )

    col2.button(
        "다음 단계 →",
        on_click=next_step,
        type="primary",
        use_container_width=True
    )

# ==========================================
# 9. STEP 2 : 미끄럼틀 소재 선택
# ==========================================

elif step == 2:

    st.header("STEP 2. 미끄럼틀 소재 선택")

    st.write(
        "미끄럼틀을 어떤 소재로 제작하시겠습니까?"
    )

    st.caption(
        f"선택한 경사각 : {st.session_state.angle}°"
    )

    materials = ["HDPE", "스테인리스", "FRP"]

    material_labels = {
        "HDPE": "HDPE (고밀도 폴리에틸렌)",
        "스테인리스": "스테인리스 (금속 소재)",
        "FRP": "FRP (섬유 강화 플라스틱)"
    }

    material = st.radio(
        "미끄럼틀 소재를 선택하세요.",
        materials,
        index=materials.index(
            st.session_state.material
        ),
        format_func=lambda x: material_labels[x],
        key="material_widget"
    )

    st.session_state.material = material

    draw_playground(
        angle=st.session_state.angle,
        material=material
    )

    col1, col2 = st.columns(2)

    col1.button(
        "← 이전 단계",
        on_click=previous_step,
        use_container_width=True
    )

    col2.button(
        "다음 단계 →",
        on_click=next_step,
        type="primary",
        use_container_width=True
    )

# ==========================================
# 10. STEP 3 : 바닥 소재 선택
# ==========================================

elif step == 3:

    st.header("STEP 3. 바닥 소재 선택")

    st.write(
        "놀이터의 바닥을 어떤 소재로 구성하시겠습니까?"
    )

    st.caption(
        f"미끄럼틀 : {st.session_state.angle}°"
        f" / {st.session_state.material}"
    )

    floors = ["탄성 고무", "모래", "콘크리트"]

    floor = st.radio(
        "바닥 소재를 선택하세요.",
        floors,
        index=floors.index(st.session_state.floor),
        key="floor_widget"
    )

    st.session_state.floor = floor

    draw_playground(
        angle=st.session_state.angle,
        material=st.session_state.material,
        floor=floor
    )

    col1, col2 = st.columns(2)

    col1.button(
        "← 이전 단계",
        on_click=previous_step,
        use_container_width=True
    )

    col2.button(
        "설계 완료 및 결과 확인 →",
        on_click=next_step,
        type="primary",
        use_container_width=True
    )

# ==========================================
# 11. 최종 결과 화면
# ==========================================

elif step == 4:

    angle = st.session_state.angle
    material = st.session_state.material
    floor = st.session_state.floor

    # 선택한 데이터 불러오기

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

    # 평가 등급 결정

    if total_safety < 60:

        grade = "D"
        message = "안전성을 우선적으로 개선해야 합니다."

    elif final_score >= 85 and total_safety >= 85:

        grade = "A"
        message = "안전성과 경제성이 모두 우수합니다."

    elif final_score >= 75 and total_safety >= 75:

        grade = "B"
        message = "비교적 균형 잡힌 설계입니다."

    else:

        grade = "C"
        message = "설계 조건의 개선이 필요합니다."

    # ======================================
    # 11-1. 완성된 놀이터
    # ======================================

    st.header("🎉 놀이터 설계가 완료되었습니다!")

    draw_playground(
        angle=angle,
        material=material,
        floor=floor
    )

    st.write(
        f"**미끄럼틀 경사각:** {angle}°"
    )

    st.write(
        f"**미끄럼틀 소재:** {material}"
    )

    st.write(
        f"**바닥 소재:** {floor}"
    )

    # ======================================
    # 11-2. 최종 종합 평가
    # ======================================

    st.divider()

    st.header("1. 놀이터 종합 평가")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "전체 안전성",
        f"{total_safety:.1f}점"
    )

    col2.metric(
        "전체 경제성",
        f"{total_economy:.1f}점"
    )

    col3.metric(
        "최종 종합점수",
        f"{final_score:.1f}점"
    )

    st.write(f"안전성 : {total_safety:.1f} / 100")
    st.progress(total_safety / 100)

    st.write(f"경제성 : {total_economy:.1f} / 100")
    st.progress(total_economy / 100)

    st.write(f"종합점수 : {final_score:.1f} / 100")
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

    # ======================================
    # 11-3. 미끄럼틀 상세 평가
    # ======================================

    st.divider()

    st.header("2. 미끄럼틀 상세 평가")

    col1, col2, col3 = st.columns(3)

    col1.metric("안전성", f"{slide_safety}점")

    col2.metric("경제성", f"{slide_economy}점")

    col3.metric(
        "종합점수",
        f"{slide_total:.1f}점"
    )

    st.subheader("물리량 분석")

    col1, col2 = st.columns(2)

    col1.metric(
        "하강 가속도",
        f"{acceleration:.2f} m/s²"
    )

    col2.metric(
        "구심가속도",
        f"{centripetal:.2f} m/s²"
    )

    with st.expander(
        "미끄럼틀에 적용되는 물리법칙",
        expanded=True
    ):

        st.markdown("#### ① 중력과 마찰력")

        st.latex(
            r"a=g(\sin\theta-\mu\cos\theta)"
        )

        st.write(
            "미끄럼틀에서는 경사면 방향의 "
            "중력 성분이 이용자를 아래로 이동시키고, "
            "마찰력은 운동 방향의 반대로 작용합니다."
        )

        st.write(
            f"선택한 경사각은 {angle}°이며, "
            f"소재의 가정된 마찰계수는 "
            f"{friction[material]:.2f}입니다."
        )

        st.write(
            f"표에 제시된 하강 가속도는 "
            f"{acceleration:.2f} m/s²입니다."
        )

        st.write(
            "다른 조건이 동일할 때 경사각이 "
            "커지거나 마찰계수가 작아지면 "
            "하강 가속도가 증가합니다."
        )

        st.markdown("#### ② 구심가속도")

        st.latex(r"a_c=\frac{v^2}{r}")

        st.write(
            "미끄럼틀의 곡선 구간에서는 "
            "운동 방향이 변화하므로 "
            "구심가속도가 발생합니다."
        )

        st.write(
            f"선택한 조건의 구심가속도는 "
            f"{centripetal:.2f} m/s²입니다."
        )

        st.write(
            "곡률반경이 일정할 때 속력이 증가하면 "
            "구심가속도는 속력의 제곱에 "
            "비례하여 증가합니다."
        )

        st.caption(
            "물리량은 제공된 표의 값을 사용합니다. "
            "점수에 별도로 중복 반영하지 않습니다."
        )

    # ======================================
    # 11-4. 바닥 소재 상세 평가
    # ======================================

    st.divider()

    st.header("3. 바닥 소재 상세 평가")

    col1, col2, col3 = st.columns(3)

    col1.metric("안전성", f"{floor_safety}점")

    col2.metric("경제성", f"{floor_economy}점")

    col3.metric(
        "종합점수",
        f"{floor_total:.1f}점"
    )

    with st.expander(
        "바닥 소재에 적용되는 물리법칙",
        expanded=True
    ):

        st.markdown("#### ① 충격량과 운동량")

        st.latex(
            r"I=\Delta p=F_{\mathrm{avg}}\Delta t"
        )

        st.write(
            "운동량의 변화량이 같을 때 "
            "충돌 시간이 길어지면 "
            "평균 충격력이 감소합니다."
        )

        st.markdown("#### ② 탄성과 에너지 흡수")

        st.write(
            "바닥 소재의 변형과 에너지 소산 특성은 "
            "충돌 과정에서 전달되는 충격력에 "
            "영향을 줍니다."
        )

        st.markdown("#### ③ 마찰력")

        st.latex(r"f_k=\mu_k N")

        st.write(
            "바닥과 신발 사이의 마찰은 "
            "미끄러짐에 영향을 줍니다. "
            "실제 마찰 특성은 표면 상태와 "
            "습기 등의 조건에 따라 달라집니다."
        )

        st.markdown("#### 선택한 바닥 소재의 특징")

        if floor == "탄성 고무":

            st.write(
                "탄성 고무는 변형을 통해 "
                "충돌 시간을 늘리고 충격 에너지의 "
                "일부를 소산할 수 있습니다. "
                "다만 시공 및 유지 비용을 "
                "고려해야 합니다."
            )

        elif floor == "모래":

            st.write(
                "모래는 입자의 이동과 재배열을 통해 "
                "충격 에너지를 분산할 수 있습니다. "
                "깊이, 다짐 정도, 수분 상태에 따라 "
                "충격 완화 성능이 달라집니다."
            )

        else:

            st.write(
                "콘크리트는 단단하고 변형이 적어 "
                "충격 완화에 불리합니다. "
                "제공된 평가표에서는 경제성이 높지만 "
                "안전성이 낮게 평가됩니다."
            )

    # ======================================
    # 11-5. 설계 개선 방안
    # ======================================

    st.divider()

    st.header("4. 설계 개선 방안")

    improvements = []

    if angle >= 30:

        improvements.append(
            "경사각이 더 작은 조건과 비교하여 "
            "하강 가속도와 구심가속도의 "
            "변화를 확인해 보세요."
        )

    if floor == "콘크리트":

        improvements.append(
            "충격 완화 성능을 고려하여 "
            "탄성 고무 등 다른 바닥 소재와 "
            "비교해 보세요."
        )

    elif floor == "모래":

        improvements.append(
            "탄성 고무를 선택했을 때 "
            "안전성과 경제성이 어떻게 "
            "변화하는지 비교해 보세요."
        )

    if material == "스테인리스":

        improvements.append(
            "HDPE 또는 FRP와 비교하여 "
            "마찰 특성과 경제성의 차이를 "
            "확인해 보세요."
        )

    if improvements:

        for improvement in improvements:
            st.write("• " + improvement)

    else:

        st.write(
            "현재 모의 평가 기준에서는 "
            "별도의 개선 항목이 제시되지 않습니다."
        )

    # ======================================
    # 11-6. 평가 기준 및 한계
    # ======================================

    with st.expander("점수 산출 기준 및 평가의 한계"):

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

        st.write(
            "A 등급: 종합점수 85점 이상, "
            "안전성 85점 이상"
        )

        st.write(
            "B 등급: 종합점수 75점 이상, "
            "안전성 75점 이상이며 A 등급이 아닌 경우"
        )

        st.write(
            "C 등급: A, B, D에 해당하지 않는 경우"
        )

        st.write(
            "D 등급: 안전성 60점 미만"
        )

        st.write(
            "물리량과 점수는 제공된 자료를 "
            "그대로 사용한 것으로, "
            "실측 및 검증된 안전성 자료가 아닙니다."
        )

        st.warning(
            "본 웹앱은 탐구 활동을 위한 "
            "가상 평가 프로그램입니다. "
            "실제 놀이터의 안전성을 인증하지 않으며, "
            "실제 시설은 관련 안전기준과 "
            "전문적인 검사를 통해 평가해야 합니다."
        )

    # ======================================
    # 11-7. 다시 설계하기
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
# 12. 하단 문구
# ==========================================

st.divider()

st.caption(
    "PLAYGROUND PHYSICS LAB | "
    "물리학 기반 놀이터 설계"
)
