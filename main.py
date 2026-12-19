
import math
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="물리학으로 설계하는 놀이터", page_icon="🛝", layout="wide")

# ==========================================
# 1. 화면 디자인
# ==========================================

st.markdown("""
<style>
.stApp { background:linear-gradient(180deg,#e5f4ff,#f5faf2); color:#172b25; }
.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp p,.stApp label,.stApp li {color:#172b25 !important;}
[data-testid="stCaptionContainer"] p {color:#34483f !important;}
[data-testid="stMetric"] {background:#fff;padding:20px;border:2px solid #b9d2c2;border-radius:15px;}
[data-testid="stMetricValue"],[data-testid="stMetricLabel"] p {color:#16372a !important;}
.stButton > button {width:100%;min-height:55px;border-radius:12px;border:2px solid #638b75;background:#fff;color:#172b25 !important;font-weight:600;}
.stButton > button p {color:inherit !important;}
.stButton > button[kind="primary"] {background:#267354 !important;color:white !important;border-color:#267354 !important;}
.stButton > button:disabled {opacity:.65;}
.st-key-angle_choices button {min-height:110px !important;border-radius:16px !important;}
.st-key-material_choices button,.st-key-floor_choices button {min-height:140px !important;border-radius:16px !important;}
[data-testid="stExpander"] {background:#fff;border:1px solid #b9d2c2;border-radius:12px;}
[data-testid="stExpander"] summary,[data-testid="stAlert"] p {color:#172b25 !important;}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. 미끄럼틀 평가 자료
# 하강 가속도, 구심가속도, 안전성, 경제성, 합산점수
# ==========================================

slide_data = {
    (20, "HDPE"): [1.51, 15.11, 88, 92, 90.0],
    (20, "스테인리스"): [1.97, 19.72, 85, 65, 77.0],
    (20, "FRP"): [1.05, 10.50, 87, 78, 83.4],
    (25, "HDPE"): [2.37, 23.68, 83, 92, 86.6],
    (25, "스테인리스"): [2.81, 28.12, 81, 65, 74.6],
    (25, "FRP"): [1.92, 19.24, 82, 78, 80.4],
    (30, "HDPE"): [3.21, 32.06, 73, 92, 80.6],
    (30, "스테인리스"): [3.63, 36.30, 71, 65, 68.6],
    (30, "FRP"): [2.78, 27.81, 73, 78, 75.0],
    (35, "HDPE"): [4.02, 40.19, 62, 92, 74.0],
    (35, "스테인리스"): [4.42, 44.21, 60, 65, 62.0],
    (35, "FRP"): [3.62, 36.18, 62, 78, 68.4],
    (40, "HDPE"): [4.80, 48.02, 48, 92, 65.6],
    (40, "스테인리스"): [5.18, 51.78, 46, 65, 53.6],
    (40, "FRP"): [4.43, 44.27, 48, 78, 60.0],
}

# ==========================================
# 3. 바닥 소재 평가 자료
# ==========================================

floor_data = {
    "탄성 고무": [94, 75, 86.4],
    "모래": [68, 90, 76.8],
    "콘크리트": [30, 95, 56.0],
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
# 4. 진행 단계 및 사용자 선택 저장
# ==========================================

defaults = {
    "step": 0,
    "angle": None,
    "material": None,
    "floor": None
}

for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

if st.session_state.step >= 2 and st.session_state.angle not in [20, 25, 30, 35, 40]:
    st.session_state.step = 1

if st.session_state.step >= 3 and st.session_state.material not in friction:
    st.session_state.step = 2

if st.session_state.step >= 4 and st.session_state.floor not in floor_data:
    st.session_state.step = 3

def go(step):
    st.session_state.step = step

def choose(k, v):
    st.session_state[k] = v

def reset_design():
    for k, v in defaults.items():
        st.session_state[k] = v

# ==========================================
# 5. 놀이터 그림
# ==========================================

def draw_playground(angle=None, material=None, floor=None, show_slide=True):

    slide_color = {
        "HDPE": "#F5AD42",
        "스테인리스": "#A7B2BC",
        "FRP": "#5599CC"
    }.get(material, "#B0B8BF")

    floor_color = {
        "탄성 고무": "#78AD83",
        "모래": "#DCC18B",
        "콘크리트": "#A6A6A6"
    }.get(floor, "#A6C58A")

    y = 235 - 210 * math.tan(math.radians(angle or 20))

    ladder = "".join(
        f'<line x1="190" y1="{240-(240-y)*i/7}" x2="230" y2="{240-(240-y)*i/7}" stroke="#80684e" stroke-width="5"/>'
        for i in range(1, 7)
    )

    slide = f"""
    <path d="M190 {y}V240 M230 {y}V240" stroke="#80684e" stroke-width="9" fill="none"/>
    {ladder}
    <path d="M185 {y} H230 L440 235 Q455 240 480 235" stroke="{slide_color}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
    <text x="460" y="215" font-size="20" font-weight="bold" fill="#172b25">{str(angle)+'°' if angle else '?'}</text>
    """ if show_slide else ""

    components.html(f"""
    <!doctype html>
    <html lang="ko">
    <meta charset="utf-8">
    <style>
        body{{margin:0}}
        svg{{display:block;width:100%;height:300px;font-family:sans-serif}}
    </style>
    <svg viewBox="0 0 700 300" xmlns="http://www.w3.org/2000/svg">
      <rect width="700" height="300" rx="15" fill="#dff2ff"/>
      <circle cx="610" cy="45" r="27" fill="#ffd66b"/>
      <ellipse cx="120" cy="45" rx="50" ry="20" fill="white"/>
      <ellipse cx="150" cy="35" rx="35" ry="23" fill="white"/>
      <rect x="60" y="140" width="15" height="100" fill="#967453"/>
      <circle cx="67" cy="120" r="45" fill="#79b67a"/>
      <rect x="610" y="140" width="15" height="100" fill="#967453"/>
      <circle cx="617" cy="120" r="45" fill="#79b67a"/>
      <rect y="240" width="700" height="60" fill="{floor_color}"/>
      {slide}
      <text x="350" y="280" font-size="19" font-weight="bold" text-anchor="middle" fill="#172b25">
        바닥 소재 : {floor or '미선택'}
      </text>
    </svg>
    </html>
    """, height=310, scrolling=False)

# ==========================================
# 6. 공통 버튼 및 평가 함수
# ==========================================

def navigation(step, selected):

    a, b = st.columns(2)

    a.button(
        "← 이전 단계",
        on_click=go,
        args=(step-1,),
        key=f"back_{step}",
        use_container_width=True
    )

    b.button(
        "설계 완료 및 결과 확인 →" if step == 3 else "다음 단계 →",
        on_click=go,
        args=(step+1,),
        key=f"next_{step}",
        type="primary",
        disabled=selected is None,
        use_container_width=True
    )

def selection(name, options, captions=None):

    with st.container(key=f"{name}_choices"):

        for col, option in zip(st.columns(len(options)), options):

            chosen = st.session_state[name] == option

            label = f"{option}°" if name == "angle" else option

            col.button(
                ("✓ " if chosen else "") + label,
                key=f"{name}_{option}",
                type="primary" if chosen else "secondary",
                on_click=choose,
                args=(name, option),
                use_container_width=True
            )

            if captions:
                col.caption(captions[option])

def metrics(s, e, t):

    a, b, c = st.columns(3)

    a.metric("안전성", f"{s:.1f}점")
    b.metric("경제성", f"{e:.1f}점")
    c.metric("종합점수", f"{t:.1f}점")

def grade_of(s, t):

    if s < 60:
        return "D", "안전성을 우선적으로 개선해야 합니다."

    if s >= 85 and t >= 85:
        return "A", "모의 평가 기준에서 우수한 설계입니다."

    if s >= 75 and t >= 75:
        return "B", "비교적 균형 잡힌 설계입니다."

    return "C", "설계 조건의 개선이 필요합니다."

# ==========================================
# 7. 미끄럼틀 물리학 설명
# ==========================================

def slide_physics(angle, material, a, ac):

    st.subheader("① 하강 가속도가 결정되는 원리")

    st.latex(r"a=g(\sin\theta-\mu_k\cos\theta)")

    st.write(
        "직선 경사면에서 중력의 경사면 방향 성분은 운동을 일으키고 "
        "운동마찰력은 운동을 방해합니다. 경사가 커지면 중력의 평행 성분은 "
        "커지고 수직항력은 작아집니다."
    )

    st.latex(r"F_{\parallel}=mg\sin\theta,\quad N=mg\cos\theta,\quad f_k=\mu_kN")

    st.write(
        f"선택한 경사각은 {angle}°, 소재는 {material}이며, "
        f"모델에서 가정한 운동마찰계수는 {friction[material]:.2f}입니다."
    )

    st.write(
        "경사면의 경사가 커지거나 운동마찰계수가 작아질수록 "
        "다른 조건이 같은 경우 하강 가속도가 커집니다."
    )

    st.table({
        "소재": list(friction),
        "가정된 운동마찰계수": list(friction.values())
    })

    st.write(f"기존 표에 제시된 하강 가속도: **{a:.2f} m/s²**.")

    st.caption(
        "운동마찰계수는 모델의 가정값이며, 표의 가속도 수치는 다시 계산하지 않습니다."
    )

    st.subheader("② 구심가속도가 결정되는 원리")

    st.latex(r"a_c=\frac{v^2}{r}")

    st.write(
        "곡선 구간에서 속도 방향이 바뀌며 구심가속도가 나타납니다. "
        "곡률반경이 일정할 때 구심가속도는 속력의 제곱에 비례합니다. "
        "같은 속력에서 곡률반경이 크면 구심가속도는 작아집니다."
    )

    st.latex(r"v^2=2aL,\qquad a_c=\frac{2aL}{r}")

    st.write(
        "정지 상태에서 출발하여 일정한 가속도로 길이 L인 직선 구간을 "
        "하강한 뒤 곡선에 진입한다고 가정하면 위 관계가 성립합니다. "
        "즉 경사각과 마찰계수의 변화는 속력을 통해 구심가속도에도 영향을 줍니다."
    )

    st.write(f"기존 표에서 선택한 조건의 구심가속도: **{ac:.2f} m/s²**.")

    st.caption(
        "구심가속도와 하강 가속도는 기존 입력값으로 표시하며 "
        "점수에 중복 반영하지 않습니다. 실제 곡선 구간의 속력, "
        "마찰 및 구조는 별도 검토가 필요합니다."
    )

# ==========================================
# 8. 바닥 소재 물리학 설명
# ==========================================

def floor_physics(floor):

    st.subheader("① 마찰력")

    st.latex(r"f_k=\mu_k N")

    st.write(
        "바닥과 신발 사이의 정지마찰력은 미끄러짐을 방지하고, "
        "운동마찰력은 미끄러지는 동안 운동 상태를 변화시킵니다. "
        "마찰은 소재뿐 아니라 표면 상태, 수분, 신발의 종류에 따라 달라집니다."
    )

    st.subheader("② 관성과 운동 상태 변화")

    st.latex(r"\sum F=ma")

    st.write(
        "관성은 물체가 기존 운동 상태를 유지하려는 성질입니다. "
        "바닥 소재 자체가 이용자의 관성을 바꾸는 것은 아니며, "
        "마찰력과 접촉력이 운동 상태를 변화시키는 방식이 달라집니다."
    )

    st.subheader("③ 충격량과 충격 흡수")

    st.latex(
        r"I=\Delta p=F_{\mathrm{avg}}\Delta t,\qquad "
        r"F_{\mathrm{avg}}=\frac{\Delta p}{\Delta t}"
    )

    st.write(
        "같은 운동량 변화에서 충돌 시간이 길어지면 평균 알짜힘의 크기가 "
        "작아집니다. 소재의 변형과 에너지 소산은 충격 완화에 기여할 수 있으며 "
        "실제 효과는 두께와 설치 상태에도 의존합니다."
    )

    st.subheader(f"④ 선택한 바닥 소재 분석: {floor}")

    data = {

        "탄성 고무": [
            "신발과 표면의 마찰이 미끄러짐을 줄이는 데 도움이 될 수 있습니다.",
            "고무가 변형되면서 접촉력에 의한 운동 상태 변화가 비교적 완만하게 이루어질 수 있습니다.",
            "점탄성에 의한 변형과 에너지 소산으로 충격 완화에 기여할 수 있습니다."
        ],

        "모래": [
            "입자 간 마찰과 입자의 이동이 운동에 영향을 주며 발의 지지 상태가 일정하지 않을 수 있습니다.",
            "입자가 밀리고 재배열되는 동안 저항력이 작용하여 운동 상태를 변화시킵니다.",
            "입자의 이동과 재배열로 충격을 분산할 수 있지만 깊이, 다짐 정도, 습도에 따라 성능이 달라집니다."
        ],

        "콘크리트": [
            "신발과의 마찰은 거칠기와 습도에 따라 달라지며 항상 작은 것은 아닙니다.",
            "단단하고 변형이 적어 충돌 중 운동 상태가 짧은 시간에 변화할 수 있습니다.",
            "변형이나 내부 에너지 소산을 통한 충격 완화에 일반적으로 불리합니다."
        ]
    }

    for label, detail in zip(
        ["마찰력", "관성과 운동 상태 변화", "충격 흡수"],
        data[floor]
    ):
        st.markdown(f"**{label}**")
        st.write(detail)

    st.write(
        f"기존 모의 평가표의 안전성 점수는 **{floor_data[floor][0]}점**입니다."
    )

    st.caption(
        "점수는 기존 가상 평가 자료에서 가져온 값으로 실제 시험 결과가 아닙니다."
    )

# ==========================================
# 9. 그네 실험실 HTML, CSS, JavaScript
# ==========================================

SWING_HTML = r"""
<!doctype html>
<html lang="ko">

<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
body {
    margin: 0;
    font-family: system-ui, sans-serif;
    background: #ffffff;
    color: #172b25;
    padding: 12px;
}

#swing-lab {
    --ink: #18352d;
    --soft: #edf4ef;
    --line: #c6d8ce;
    --surface: #fff;
    --green: #24765b;
    color: var(--ink);
    font-family: inherit;
    display: grid;
    gap: 16px;
    box-sizing: border-box;
}

#swing-lab * {
    box-sizing: border-box;
}

#swing-lab h2,
#swing-lab h3,
#swing-lab p {
    margin: 0;
    color: inherit;
}

#swing-lab h2 {
    font-size: 1.4em;
    font-weight: 700;
}

#swing-lab h3 {
    font-size: 1.1em;
    font-weight: 600;
}

#swing-lab .stats {
    display: flex;
    flex-wrap: wrap;
    gap: 8px 20px;
    color: #16372c;
    font-variant-numeric: tabular-nums;
    font-weight: 500;
    padding: 12px 14px 2px;
}

#swing-lab .scene {
    overflow: hidden;
    background: #e6f4fd;
    border-radius: 14px;
}

#swing-lab canvas {
    display: block;
    width: 100%;
}

#swing-lab .actions {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}

#swing-lab .controls {
    display: grid;
    grid-template-columns: repeat(2,minmax(0,1fr));
    gap: 14px 22px;
}

#swing-lab label {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 4px;
    font-weight: 500;
}

#swing-lab input[type=range] {
    width: 100%;
    accent-color: var(--green);
}

#swing-lab .current {
    padding: 10px 0;
    font-weight: 500;
}

#swing-lab .metrics {
    display: grid;
    grid-template-columns: repeat(3,minmax(0,1fr));
    gap: 10px;
}

#swing-lab .metric {
    padding: 8px 0;
    border-top: 1px solid var(--line);
    display: grid;
    gap: 4px;
    min-width: 0;
}

#swing-lab .metric output {
    font-weight: 600;
    font-variant-numeric: tabular-nums;
    font-size: 1.05em;
    overflow-wrap: anywhere;
}

#swing-lab .twocol {
    display: grid;
    grid-template-columns: repeat(2,minmax(0,1fr));
    gap: 12px;
}

#swing-lab .energybar {
    height: 12px;
    border-radius: 8px;
    background: var(--soft);
    overflow: hidden;
    display: flex;
}

#swing-lab .energybar span {
    height: 100%;
    width: 0;
}

#swing-lab .legend {
    display: flex;
    gap: 8px 16px;
    flex-wrap: wrap;
    align-items: center;
}

#swing-lab .legend span {
    display: inline-flex;
    align-items: center;
    gap: 6px;
}

#swing-lab .swatch {
    width: 14px;
    height: 4px;
    display: inline-block;
    border-radius: 2px;
}

#swing-lab .muted {
    font-size: .87em;
    color: #34483f;
}

#swing-lab .actions button {
    min-height: 48px;
    padding: 10px 16px;
    border: 1px solid var(--line);
    border-radius: 9px;
    background: var(--surface);
    color: var(--ink);
    font: inherit;
    font-weight: 600;
    cursor: pointer;
}

#swing-lab .actions button.push {
    background: #b92e37;
    color: #fff;
    border-color: #b92e37;
    flex: 1;
    min-width: 210px;
}

@media(max-width:480px) {
    #swing-lab .controls {
        grid-template-columns: 1fr;
    }

    #swing-lab .metrics {
        grid-template-columns: repeat(2,minmax(0,1fr));
    }
}

</style>
</head>

<body>

<div id="swing-lab">

<h2>🌿 루미의 그네 물리 실험실</h2>

<div class="scene">

    <div class="stats">
        <span>클릭 <b id="clicks">0</b>회</span>
        <span>왕복 <b id="cycles">0</b>회</span>
        <span>시간 <b id="time">0.0</b>초</span>
    </div>

    <canvas
        id="swing"
        style="height:300px"
        role="img"
        aria-label="그네의 실시간 단진자 운동">
    </canvas>

</div>

<div class="actions">

    <button class="push" id="push" type="button">
        🌿 루미 밀어주기 (+100 N·s)
    </button>

    <button id="reset" type="button">
        초기화
    </button>

</div>

<div class="current" id="status" aria-live="polite">
    준비 완료 · 버튼을 눌러 운동을 시작하세요.
</div>

<div class="controls">

    <div>
        <label for="mass">
            질량
            <output id="mass-v">50 kg</output>
        </label>
        <input id="mass" type="range" min="20" max="100" step="5" value="50">
    </div>

    <div>
        <label for="impulse">
            클릭당 충격량
            <output id="impulse-v">100 N·s</output>
        </label>
        <input id="impulse" type="range" min="20" max="200" step="10" value="100">
    </div>

    <div>
        <label for="decay">
            왕복당 에너지 감소율
            <output id="decay-v">60%</output>
        </label>
        <input id="decay" type="range" min="0" max="90" step="5" value="60">
    </div>

    <div>
        <label for="length">
            그네 줄 길이
            <output id="length-v">3.0 m</output>
        </label>
        <input id="length" type="range" min="1" max="5" step=".5" value="3">
    </div>

</div>

<p class="muted">
    질량·줄 길이를 변경하면 새 실험이 시작됩니다.
    추가 입력은 다음 완전 왕복의 최저점에서 반영됩니다.
</p>

<div class="twocol">

    <div class="metric">
        <span>앞쪽 최대 각도 / 높이</span>
        <output id="front">0.0° / 0.00 m</output>
    </div>

    <div class="metric">
        <span>뒤쪽 최대 각도 / 높이</span>
        <output id="back">0.0° / 0.00 m</output>
    </div>

</div>

<h3>실시간 물리량</h3>

<div class="metrics">

    <div class="metric">
        <span>현재 속력</span>
        <output id="speed">0.00 m/s</output>
    </div>

    <div class="metric">
        <span>운동량 크기 · mv</span>
        <output id="momentum">0.0 kg·m/s</output>
    </div>

    <div class="metric">
        <span>실제 적용 충격량 · Δp</span>
        <output id="applied">0.0 N·s</output>
    </div>

    <div class="metric">
        <span>대기 충격량</span>
        <output id="queued">0 N·s</output>
    </div>

    <div class="metric">
        <span>최저점 기준 높이</span>
        <output id="height">0.00 m</output>
    </div>

    <div class="metric">
        <span>관성 모멘트 · mL²</span>
        <output id="inertia">450 kg·m²</output>
    </div>

    <div class="metric">
        <span>운동 에너지</span>
        <output id="kinetic">0.0 J</output>
    </div>

    <div class="metric">
        <span>위치 에너지</span>
        <output id="potential">0.0 J</output>
    </div>

    <div class="metric">
        <span>역학적 에너지</span>
        <output id="energy">0.0 J</output>
    </div>

    <div class="metric">
        <span>누적 감쇠 손실</span>
        <output id="loss">0.0 J</output>
    </div>

</div>

<div>

    <h3>역학적 에너지 구성</h3>

    <div class="energybar">
        <span id="bar-k" style="background:#2563eb"></span>
        <span id="bar-u" style="background:#d97706"></span>
    </div>

    <div class="legend muted" style="margin-top:6px">
        <span>
            <i class="swatch" style="background:#2563eb"></i>
            운동 에너지
        </span>
        <span>
            <i class="swatch" style="background:#d97706"></i>
            위치 에너지
        </span>
    </div>

</div>

<h3>에너지 변화 그래프</h3>

<div class="legend">

    <span>
        <i class="swatch" style="background:#2563eb"></i>
        운동 에너지
    </span>

    <span>
        <i class="swatch" style="background:#d97706"></i>
        위치 에너지
    </span>

    <span>
        <i class="swatch" style="background:#16834c"></i>
        역학적 에너지
    </span>

</div>

<canvas
    id="chart"
    style="height:200px"
    role="img"
    aria-label="시간에 따른 에너지 변화 그래프">
</canvas>

<p class="muted">
    단진자 모델 · g = 9.81 m/s².
    캐릭터는 그네에 고정되어 있으며 운동은 교육용 범위로 제한됩니다.
    실제 놀이기구 안전 기준이 아닙니다.
</p>

<script>

(() => {

    const root = document.getElementById('swing-lab');
    const el = id => root.querySelector('#' + id);

    const g = 9.81;
    const dt = 1 / 240;
    const limit = 40 * Math.PI / 180;
    const deg = 180 / Math.PI;

    let m = 50;
    let L = 3;
    let J = 100;
    let damping = .6;

    let theta = 0;
    let omega = 0;
    let Ecycle = 0;
    let active = false;

    let clicks = 0;
    let cycles = 0;
    let t = 0;
    let loss = 0;

    let pending = 0;
    let applied = 0;

    let front = 0;
    let back = 0;
    let halves = 0;

    let history = [];
    let sample = 0;
    let acc = 0;
    let stamp = null;

    const sw = el('swing');
    const chart = el('chart');

    const c = sw.getContext('2d');
    const q = chart.getContext('2d');

    // 현재 운동 상태 표시

    function say(s) {
        if (el('status').textContent !== s) {
            el('status').textContent = s;
        }
    }

    // 물리량 계산

    function vals() {

        const h = L * (1 - Math.cos(theta));
        const v = L * omega;

        const K = .5 * m * v * v;
        const U = m * g * h;

        return {
            h,
            v,
            K,
            U,
            E: K + U
        };
    }

    // 그래프 기록

    function record() {

        const {K, U, E} = vals();

        history.push({t, K, U, E});

        if (history.length > 650) {
            history.shift();
        }
    }

    // 초기화

    function reset() {

        theta = omega = Ecycle = t = 0;
        loss = pending = applied = 0;
        front = back = halves = 0;
        clicks = cycles = sample = acc = 0;

        active = false;
        history = [];
        stamp = null;

        record();

        say('준비 완료 · 버튼을 눌러 운동을 시작하세요.');

        refresh();
        draw();
        graph();
    }

    // 운동량 변화에 따른 충격량 적용

    function applyKick(amount) {

        const v = L * omega;
        const dir = v < 0 ? -1 : 1;

        const cap = Math.sqrt(
            2 * g * L * (1 - Math.cos(limit))
        );

        const next = Math.min(
            cap,
            Math.abs(v) + amount / m
        );

        applied = m * Math.max(
            0,
            next - Math.abs(v)
        );

        omega = dir * next / L;
        theta = 0;

        Ecycle = .5 * m * next * next;

        active = next > 0;
        halves = 0;

        if (applied + 1e-8 < amount) {

            say('교육용 운동 범위에 맞춰 추가 입력을 제한했어요.');

        } else {

            say('왕복 운동 중 · 운동 에너지와 위치 에너지 전환');
        }

        record();
    }

    // 밀어주기 버튼

    function kick() {

        clicks++;

        if (!active) {

            applyKick(J);

        } else {

            pending += J;

            say('추가 충격량 대기 중 · 완전 왕복 후 최저점에서 반영');
        }

        refresh();
    }

    // 단진자 운동 방정식
    // 각가속도 = -(g/L)sin(theta)
    // 4차 룽게-쿠타 방법

    function rk4(a, w, h) {

        const f = x => -g / L * Math.sin(x);

        const k1a = w;
        const k1w = f(a);

        const k2a = w + h * k1w / 2;
        const k2w = f(a + h * k1a / 2);

        const k3a = w + h * k2w / 2;
        const k3w = f(a + h * k2a / 2);

        const k4a = w + h * k3w;
        const k4w = f(a + h * k3a);

        return [
            a + h * (k1a + 2*k2a + 2*k3a + k4a) / 6,
            w + h * (k1w + 2*k2w + 2*k3w + k4w) / 6
        ];
    }

    function turningAngle() {

        return Math.acos(
            Math.max(
                -1,
                Math.min(1, 1 - Ecycle / (m*g*L))
            )
        );
    }

    // 시간에 따른 실제 단진자 운동

    function advance(h) {

        if (!active) return;

        const old = theta;
        const w = omega;

        let [a, b] = rk4(theta, omega, h);

        if (w > 0 && b <= 0 && a > 0) {
            front = Math.max(front, turningAngle());
        }

        if (w < 0 && b >= 0 && a < 0) {
            back = Math.max(back, turningAngle());
        }

        const crossing =
            (old > 0 && a <= 0) ||
            (old < 0 && a >= 0);

        if (crossing) {

            const fraction =
                Math.abs(old) /
                (Math.abs(old) + Math.abs(a));

            const rem = h * (1 - fraction);

            theta = 0;

            omega =
                Math.sign(b) *
                Math.sqrt(2 * Ecycle / m) / L;

            t += h * fraction;

            halves++;

            // 완전 왕복 운동 이후 에너지 감쇠

            if (halves === 2) {

                cycles++;
                halves = 0;

                record();

                const removed = Ecycle * damping;

                loss += removed;
                Ecycle -= removed;

                omega =
                    Math.sign(omega) *
                    Math.sqrt(2 * Ecycle / m) / L;

                if (
                    Ecycle < m*g*L*(1-Math.cos(.12*Math.PI/180))
                    && damping > 0
                ) {

                    loss += Ecycle;

                    omega = theta = Ecycle = 0;

                    active = false;
                }

                if (pending) {

                    const amount = pending;

                    pending = 0;

                    applyKick(amount);

                } else if (!active) {

                    say('운동이 자연스럽게 멈췄어요. 다시 밀어 새 운동을 시작할 수 있습니다.');

                } else {

                    say('왕복 완료 · 설정한 비율만큼 역학적 에너지가 감소했어요.');
                }

                record();
            }

            if (active && rem > 0) {

                [theta, omega] = rk4(theta, omega, rem);

                t += rem;
            }

        } else {

            theta = a;
            omega = b;

            t += h;
        }

        if (t - sample >= .06) {

            sample = t;

            record();
        }
    }

    // 슬라이더 값 불러오기

    function readInputs(resetModel) {

        m = +el('mass').value;
        L = +el('length').value;
        J = +el('impulse').value;

        damping = +el('decay').value / 100;

        el('mass-v').textContent = m + ' kg';
        el('length-v').textContent = L.toFixed(1) + ' m';
        el('impulse-v').textContent = J + ' N·s';

        el('decay-v').textContent =
            Math.round(damping * 100) + '%';

        el('push').textContent =
            '🌿 루미 밀어주기 (+' + J + ' N·s)';

        if (resetModel) reset();
    }

    function out(id, value) {

        el(id).textContent = value;
    }

    // 실시간 물리량 표시

    function refresh() {

        const {h, v, K, U, E} = vals();

        const fmt = (x, n=1) => x.toFixed(n);

        out('clicks', clicks);
        out('cycles', cycles);

        out('time', fmt(t));

        out(
            'speed',
            fmt(Math.abs(v), 2) + ' m/s'
        );

        out(
            'momentum',
            fmt(Math.abs(m*v)) + ' kg·m/s'
        );

        out(
            'applied',
            fmt(applied) + ' N·s'
        );

        out(
            'queued',
            fmt(pending) + ' N·s'
        );

        out(
            'height',
            fmt(h, 2) + ' m'
        );

        out(
            'inertia',
            fmt(m*L*L) + ' kg·m²'
        );

        out('kinetic', fmt(K) + ' J');
        out('potential', fmt(U) + ' J');
        out('energy', fmt(E) + ' J');
        out('loss', fmt(loss) + ' J');

        for (const [id, a] of [
            ['front', front],
            ['back', back]
        ]) {

            out(
                id,
                fmt(a*deg) + '° / ' +
                fmt(L*(1-Math.cos(a)), 2) + ' m'
            );
        }

        el('bar-k').style.width =
            (E > 1e-10 ? 100*K/E : 0) + '%';

        el('bar-u').style.width =
            (E > 1e-10 ? 100*U/E : 0) + '%';
    }

    // Canvas 화면 크기

    function fit(can, ctx) {

        const w = Math.max(1, can.clientWidth);
        const h = Math.max(1, can.clientHeight);

        const d =
            Math.min(2, window.devicePixelRatio || 1);

        if (
            can.width !== Math.round(w*d) ||
            can.height !== Math.round(h*d)
        ) {

            can.width = Math.round(w*d);
            can.height = Math.round(h*d);
        }

        ctx.setTransform(d, 0, 0, d, 0, 0);

        return [w, h];
    }

    // 선 그리기

    function line(ctx, x1, y1, x2, y2, color, width=2) {

        ctx.strokeStyle = color;
        ctx.lineWidth = width;

        ctx.beginPath();

        ctx.moveTo(x1, y1);
        ctx.lineTo(x2, y2);

        ctx.stroke();
    }

    // 타원 그리기

    function ellipse(ctx, x, y, rx, ry, color) {

        ctx.fillStyle = color;

        ctx.beginPath();

        ctx.ellipse(x, y, rx, ry, 0, 0, Math.PI*2);

        ctx.fill();
    }

    // 캐릭터의 팔과 다리 그리기

    function limb(ctx, pts, color, width) {

        ctx.strokeStyle = color;

        ctx.lineWidth = width;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';

        ctx.beginPath();

        ctx.moveTo(...pts[0]);

        for (const p of pts.slice(1)) {
            ctx.lineTo(...p);
        }

        ctx.stroke();
    }

    // ======================================
    // 그네와 캐릭터 디자인
    // ======================================

    function draw() {

        const [w, h] = fit(sw, c);

        c.clearRect(0, 0, w, h);

        // 하늘

        c.fillStyle = '#e6f4fd';

        c.fillRect(0, 0, w, h);

        // 잔디

        c.fillStyle = '#c6e7b6';

        c.fillRect(0, h-38, w, 38);

        // 태양

        ellipse(c, w*.86, 32, 17, 17, '#f7d86d');

        // 구름

        for (const x of [w*.09, w*.78]) {

            ellipse(c, x, 49, 24, 8, '#fff');

            ellipse(c, x+12, 44, 15, 12, '#fff');
        }

        // 그네의 중심과 줄 길이

        const px = w / 2;
        const py = 29;

        const R = Math.min(
            84 + L*21,
            h-100,
            w*.40
        );

        // 그네 지지대

        line(
            c, px-9, py,
            px-w*.27, h-38,
            '#72897d', 7
        );

        line(
            c, px+9, py,
            px+w*.27, h-38,
            '#72897d', 7
        );

        line(
            c, px-w*.07, py,
            px+w*.07, py,
            '#35564b', 9
        );

        // 회색 반원형 점선

        c.strokeStyle = '#82938d';
        c.lineWidth = 1.5;

        c.setLineDash([5, 6]);

        c.beginPath();

        c.arc(px, py, R, 0, Math.PI);

        c.stroke();

        c.setLineDash([]);

        // 물리 계산과 캐릭터 위치 연결

        const x = px + R*Math.sin(theta);
        const y = py + R*Math.cos(theta);

        // 그네 줄

        line(
            c, px-8, py+2,
            x-14, y,
            '#566c60', 3
        );

        line(
            c, px+8, py+2,
            x+14, y,
            '#566c60', 3
        );

        c.save();

        c.translate(x, y);

        c.scale(
            Math.min(1, w/350),
            Math.min(1, w/350)
        );

        // 그네 좌석

        ellipse(c, 0, 4, 29, 5, '#674d3f');

        // 뒤쪽 다리와 신발

        limb(
            c,
            [[-7,-7],[10,-7],[16,10]],
            '#205b59',
            14
        );

        ellipse(c, 19, 13, 12, 6, '#654938');

        ellipse(c, 20, 12, 10, 4, '#9b6d48');

        // 몸과 상의

        ellipse(c, -7, -25, 14, 21, '#263f3b');

        ellipse(c, -7, -25, 12, 19, '#fff0ce');

        // 멜빵바지

        ellipse(c, -6, -15, 13, 12, '#318c7d');

        limb(c, [[-13,-33],[-8,-20]], '#318c7d', 6);

        limb(c, [[-1,-33],[3,-20]], '#318c7d', 6);

        ellipse(c, -7, -20, 2.4, 2.4, '#efcd68');

        ellipse(c, 3, -20, 2.4, 2.4, '#efcd68');

        // 앞쪽 다리와 갈색 신발

        limb(
            c,
            [[-5,-5],[16,-5],[23,12]],
            '#277b70',
            15
        );

        ellipse(c, 26, 15, 14, 7, '#543e30');

        ellipse(c, 27, 13, 12, 5, '#ac7955');

        limb(c, [[17,17],[35,17]], '#3e342d', 2.5);

        // 뒤쪽 팔과 장갑

        limb(
            c,
            [[-12,-31],[-19,-21],[-12,-39]],
            '#cf925e',
            10
        );

        ellipse(c, -12, -40, 7, 6, '#374b43');

        ellipse(c, -12, -40, 6, 5, '#fff9e8');

        // 앞쪽 팔과 장갑

        limb(
            c,
            [[-2,-30],[8,-20],[12,-36]],
            '#f0b47a',
            10
        );

        ellipse(c, 12, -37, 7, 6, '#374b43');

        ellipse(c, 12, -37, 6, 5, '#fff9e8');

        // 얼굴과 머리카락

        ellipse(c, -8, -48, 19, 19, '#6f4b35');

        ellipse(c, -5, -47, 17, 17, '#f7cea0');

        // 둥근 코

        ellipse(c, 10, -46, 8, 6, '#f6c799');

        // 귀

        ellipse(c, -16, -45, 5, 6, '#dda177');

        ellipse(c, -16, -45, 2.2, 3.2, '#b97155');

        // 눈

        ellipse(c, 3, -51, 3, 4.8, '#272e2a');

        ellipse(c, 4, -53, 1, 1.5, '#fff');

        // 볼

        ellipse(c, 5, -43, 4, 2.5, '#efae87');

        // 미소

        c.strokeStyle = '#80503e';
        c.lineWidth = 1.5;

        c.beginPath();

        c.arc(6, -41, 5, 0.15, 1.25);

        c.stroke();

        // 모자

        c.fillStyle = '#a85822';

        c.beginPath();

        c.arc(-7, -53, 20, Math.PI, Math.PI*2);

        c.closePath();

        c.fill();

        c.fillStyle = '#e59b38';

        c.beginPath();

        c.arc(-7, -55, 18, Math.PI, Math.PI*2);

        c.closePath();

        c.fill();

        // 모자 챙

        ellipse(c, 5, -54, 20, 4.2, '#ae6526');

        // 나뭇잎 장식

        ellipse(c, -10, -64, 4, 7, '#3c8e66');

        limb(
            c,
            [[-12,-60],[-8,-68]],
            '#d5f0c4',
            1.4
        );

        c.restore();

        // 회전축

        ellipse(c, px, py, 5, 5, '#183c32');
    }

    // ======================================
    // 실시간 에너지 그래프
    // ======================================

    function graph() {

        const [w, h] = fit(chart, q);

        q.clearRect(0, 0, w, h);

        const ink = '#172b25';
        const grid = '#c6d8ce';

        const pad = {
            l: 59,
            r: 12,
            t: 10,
            b: 34
        };

        const pw =
            Math.max(1, w-pad.l-pad.r);

        const ph =
            Math.max(1, h-pad.t-pad.b);

        const minT = Math.max(0, t-25);

        const maxT = Math.max(minT+1, t);

        const visible =
            history.filter(p => p.t >= minT);

        const maxE =
            Math.max(10, ...visible.map(p => p.E)) * 1.08;

        const X = x =>
            pad.l+(x-minT)/(maxT-minT)*pw;

        const Y = y =>
            pad.t+ph-y/maxE*ph;

        q.font = '12px sans-serif';
        q.fillStyle = ink;
        q.textAlign = 'right';

        // 세로축

        for (let i=0; i<=4; i++) {

            const value = maxE*i/4;
            const y = Y(value);

            line(
                q,
                pad.l, y,
                w-pad.r, y,
                grid, 1
            );

            q.fillText(
                value.toFixed(0),
                pad.l-5,
                y+4
            );
        }

        // 가로축

        q.textAlign = 'center';

        for (let i=0; i<=3; i++) {

            const a =
                minT+(maxT-minT)*i/3;

            q.fillText(
                a.toFixed(1),
                X(a),
                h-17
            );
        }

        q.fillText(
            '시간 (s)',
            pad.l+pw/2,
            h-3
        );

        q.textAlign = 'left';

        q.fillText('J', 4, 12);

        q.save();

        q.beginPath();

        q.rect(pad.l, pad.t, pw, ph);

        q.clip();

        for (const [key, color] of [

            ['K', '#2563eb'],

            ['U', '#d97706'],

            ['E', '#16834c']

        ]) {

            q.strokeStyle = color;
            q.lineWidth = 2;

            q.beginPath();

            visible.forEach(
                (p, i) => {

                    if (i) {

                        q.lineTo(X(p.t), Y(p[key]));

                    } else {

                        q.moveTo(X(p.t), Y(p[key]));
                    }
                }
            );

            q.stroke();
        }

        q.restore();
    }

    // ======================================
    // 실시간 애니메이션
    // ======================================

    function frame(now) {

        if (stamp === null) {

            stamp = now;
        }

        const elapsed =
            Math.min(.06, Math.max(0, (now-stamp)/1000));

        stamp = now;

        if (active) {

            acc += elapsed;

            while (acc >= dt) {

                advance(dt);

                acc -= dt;
            }

        } else {

            acc = 0;
        }

        refresh();

        draw();

        graph();

        requestAnimationFrame(frame);
    }

    // 버튼과 슬라이더 연결

    el('push').addEventListener(
        'click',
        kick
    );

    el('reset').addEventListener(
        'click',
        reset
    );

    for (const id of [
        'mass',
        'length',
        'impulse',
        'decay'
    ]) {

        el(id).addEventListener(
            'input',
            () => readInputs(
                id === 'mass' || id === 'length'
            )
        );
    }

    readInputs(false);

    reset();

    requestAnimationFrame(frame);

})();

</script>

</div>

</body>
</html>
"""

# ==========================================
# 10. 공통 제목
# ==========================================

step = st.session_state.step

st.title("🛝 나만의 놀이터 설계하기")

st.caption("PLAYGROUND PHYSICS LAB")

if step in (1, 2, 3):

    st.progress(step / 3)

    st.caption(f"설계 진행 단계 : {step} / 3")

elif step == 4:

    st.progress(1.0)

    st.caption("놀이터 설계 완료!")

# ==========================================
# 11. 시작 화면
# ==========================================

if step == 0:

    draw_playground(show_slide=False)

    st.header("물리학으로 설계하는 놀이터")

    st.write(
        "미끄럼틀의 경사각과 소재, 놀이터의 바닥 소재를 직접 선택하세요. "
        "모든 조건을 선택하면 물리학적 분석과 안전성·경제성·종합점수 및 "
        "모의 평가 등급을 확인할 수 있습니다."
    )

    st.button(
        "놀이터 설계 시작하기 →",
        on_click=go,
        args=(1,),
        type="primary",
        use_container_width=True
    )

# ==========================================
# 12. 미끄럼틀 경사각 선택
# ==========================================

elif step == 1:

    st.header("STEP 1. 미끄럼틀 경사각 선택")

    draw_playground(
        angle=st.session_state.angle
    )

    selection(
        "angle",
        [20, 25, 30, 35, 40]
    )

    navigation(
        1,
        st.session_state.angle
    )

# ==========================================
# 13. 미끄럼틀 소재 선택
# ==========================================

elif step == 2:

    st.header("STEP 2. 미끄럼틀 소재 선택")

    st.caption(
        f"선택한 경사각 : {st.session_state.angle}°"
    )

    draw_playground(
        angle=st.session_state.angle,
        material=st.session_state.material
    )

    selection(
        "material",
        list(friction),
        material_names
    )

    navigation(
        2,
        st.session_state.material
    )

# ==========================================
# 14. 바닥 소재 선택
# ==========================================

elif step == 3:

    st.header("STEP 3. 바닥 소재 선택")

    st.caption(
        f"미끄럼틀 : {st.session_state.angle}° / "
        f"{st.session_state.material}"
    )

    draw_playground(
        angle=st.session_state.angle,
        material=st.session_state.material,
        floor=st.session_state.floor
    )

    selection(
        "floor",
        list(floor_data)
    )

    navigation(
        3,
        st.session_state.floor
    )

# ==========================================
# 15. 최종 평가 화면
# ==========================================

elif step == 4:

    angle = st.session_state.angle

    material = st.session_state.material

    floor = st.session_state.floor

    a, ac, ss, se, stotal = slide_data[angle, material]

    fs, fe, ftotal = floor_data[floor]

    s = (ss + fs) / 2

    e = (se + fe) / 2

    total = .6*s + .4*e

    grade, message = grade_of(s, total)

    st.header("🎉 놀이터 설계 완료!")

    draw_playground(
        angle,
        material,
        floor
    )

    st.write(
        f"**미끄럼틀:** {angle}° / {material}  |  "
        f"**바닥:** {floor}"
    )

    # 전체 평가

    st.header("1. 놀이터 종합 평가")

    metrics(s, e, total)

    for label, value in [
        ("안전성", s),
        ("경제성", e),
        ("종합점수", total)
    ]:

        st.write(
            f"{label} : {value:.1f} / 100"
        )

        st.progress(value / 100)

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
        "탐구용 가상 평가이며 실제 안전 인증이 아닙니다."
    )

    st.divider()

    # 미끄럼틀 평가

    st.header("2. 미끄럼틀 상세 평가")

    metrics(
        ss,
        se,
        stotal
    )

    c1, c2 = st.columns(2)

    c1.metric(
        "하강 가속도",
        f"{a:.2f} m/s²"
    )

    c2.metric(
        "구심가속도",
        f"{ac:.2f} m/s²"
    )

    slide_physics(
        angle,
        material,
        a,
        ac
    )

    st.divider()

    # 바닥 소재 평가

    st.header("3. 바닥 소재 상세 평가")

    metrics(
        fs,
        fe,
        ftotal
    )

    floor_physics(floor)

    st.divider()

    # 설계 개선 방안

    st.header("4. 설계 비교")

    if angle >= 30:

        st.write(
            "• 평가표에서 경사각이 작은 조건과 "
            "물리량의 차이를 비교해 보세요."
        )

    if material == "스테인리스":

        st.write(
            "• 다른 미끄럼틀 소재의 가정된 마찰 특성과 "
            "점수를 비교해 보세요."
        )

    if floor != "탄성 고무":

        st.write(
            "• 탄성 고무와 점수 및 충격 완화 특성을 "
            "비교해 보세요."
        )

    if (
        angle < 30
        and material != "스테인리스"
        and floor == "탄성 고무"
    ):

        st.write(
            "현재 모의 평가 모델에서는 별도의 개선 항목이 없습니다."
        )

    with st.expander(
        "점수 산출 기준 및 평가의 한계"
    ):

        st.latex(
            r"S=\frac{S_{slide}+S_{floor}}{2},"
            r"\quad E=\frac{E_{slide}+E_{floor}}{2}"
        )

        st.latex(
            r"T=0.6S+0.4E"
        )

        st.table({
            "등급": ["A", "B", "C", "D"],
            "평가 기준": [
                "안전성과 총점 각각 85 이상",
                "안전성과 총점 각각 75 이상 (A 제외)",
                "A, B, D에 해당하지 않는 경우",
                "안전성 60 미만"
            ]
        })

        st.write(
            "항목별 합산점수는 기존 표의 값을 그대로 표시하고, "
            "전체 종합점수는 안전성 60%와 경제성 40%로 계산합니다. "
            "이 때문에 반올림이나 표의 차이가 있을 수 있습니다."
        )

        st.warning(
            "실제 놀이시설의 안전성을 판단하거나 인증하는 프로그램이 아닙니다. "
            "실제 시설은 전문적인 검사와 적용 안전기준에 따라야 합니다."
        )

    st.divider()

    # 번외 실험실 입장

    st.header("번외 실험실")

    st.write(
        "설계 결과를 모두 확인했습니다. 이제 가상의 그네에서 "
        "충격량과 운동량, 관성, 역학적 에너지의 변화를 관찰해 보세요."
    )

    st.button(
        "🌿 그네 물리 실험실 입장하기 →",
        on_click=go,
        args=(5,),
        type="primary",
        use_container_width=True
    )

    left, right = st.columns(2)

    left.button(
        "← 이전 단계로",
        on_click=go,
        args=(3,),
        use_container_width=True
    )

    right.button(
        "다시 설계하기",
        on_click=reset_design,
        use_container_width=True
    )

# ==========================================
# 16. 그네 물리 실험실
# ==========================================

elif step == 5:

    st.caption(
        "번외 · 교육용 단진자 시뮬레이션"
    )

    components.html(
        SWING_HTML,
        height=1460,
        scrolling=True
    )

    with st.expander(
        "그네에 적용되는 물리법칙"
    ):

        st.subheader("단진자 운동")

        st.latex(
            r"\ddot{\theta}=-\frac{g}{L}\sin\theta"
        )

        st.subheader("충격량과 운동량")

        st.latex(
            r"J=\Delta p,\quad p=mv"
        )

        st.subheader("관성 모멘트")

        st.latex(
            r"I=mL^2"
        )

        st.subheader("운동 에너지와 위치 에너지")

        st.latex(
            r"h=L(1-\cos\theta)"
        )

        st.latex(
            r"K=\frac12mv^2"
        )

        st.latex(
            r"U=mgh"
        )

        st.latex(
            r"E=K+U"
        )

        st.write(
            "충격량은 최저점의 운동 방향으로 가해진 운동량 변화로 계산합니다. "
            "힘과 작용 시간은 따로 가정하지 않습니다."
        )

        st.write(
            "그네가 완전 왕복하여 최저점으로 돌아왔을 때 에너지 감쇠를 반영하며, "
            "추가 입력도 그 시점에 적용하여 한 왕복의 앞뒤 최대 높이가 "
            "대칭이 되도록 합니다."
        )

        st.write(
            "감쇠가 0%이고 추가 입력이 없다면 역학적 에너지는 "
            "수치 계산 오차 범위에서 보존됩니다."
        )

        st.warning(
            "캐릭터는 그네에 고정됩니다. 모델의 운동 범위는 "
            "시각적 탐구를 위한 제한이지 실제 그네의 안전 기준이 아닙니다."
        )

    a, b = st.columns(2)

    a.button(
        "← 놀이터 평가 결과로",
        on_click=go,
        args=(4,),
        use_container_width=True
    )

    b.button(
        "처음부터 다시 설계하기",
        on_click=reset_design,
        use_container_width=True,
        type="primary"
    )

# ==========================================
# 17. 하단 문구
# ==========================================

st.divider()

st.caption("PLAYGROUND PHYSICS LAB")
