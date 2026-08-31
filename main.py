import streamlit as st
import time

# -----------------------------------------------------------------------------
# 1. 페이지 기본 설정
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="🌈 MBTI 진로 탐험대 🚀",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------------------------------------------
# 2. 화려하고 예쁜 스타일링 (Custom CSS)
# -----------------------------------------------------------------------------
st.markdown("""
<style>
    /* 전체 배경 그라데이션 */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* 메인 타이틀 스타일링 */
    .main-title {
        font-size: 3rem !important;
        font-weight: 800 !important;
        background: -webkit-linear-gradient(45deg, #FF512F, #DD2476);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 10px 0;
        margin-bottom: 5px;
    }
    
    .sub-title {
        font-size: 1.3rem;
        text-align: center;
        color: #4A4A4A;
        margin-bottom: 30px;
    }

    /* 카드 스타일링 */
    .feature-card {
        background-color: rgba(255, 255, 255, 0.9);
        border-radius: 20px;
        padding: 25px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        margin-bottom: 20px;
        border: 2px solid #ffffff;
        transition: transform 0.3s ease;
    }
    
    /* 특성 강조 박스 */
    .trait-box {
        background: linear-gradient(120deg, #84fab0 0%, #8fd3f4 100%);
        border-radius: 15px;
        padding: 15px;
        color: #2c3e50;
        font-weight: bold;
        text-align: center;
        margin-bottom: 20px;
        font-size: 1.1rem;
    }

    /* 직업 카운터 버블 */
    .job-badge {
        display: inline-block;
        background: #FF6B6B;
        color: white;
        padding: 5px 12px;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: bold;
        margin-right: 5px;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 3. MBTI 데이터베이스 (이모지 및 내용 가득)
# -----------------------------------------------------------------------------
mbti_data = {
    "INTJ 🧠 (분석형 전략가)": {
        "tag": "🐉 용감한 미래의 설계자",
        "traits": "💡 논리적이고 독창적 | 🎯 완벽주의 성향 | 🔭 장기적 비전 제시",
        "jobs": [
            {"title": "🤖 AI 데이터 분석가", "desc": "빅데이터를 요리하여 미래를 예측하는 데이터 마법사!"},
            {"title": "🏗️ 소프트웨어 아키텍트", "desc": "거대한 디지털 세상의 뼈대와 규칙을 세우는 건축가!"},
            {"title": "🚀 우주 항공 공학자", "desc": "미지의 우주로 나아가는 로켓과 탐사선을 설계!"},
            {"title": "📈 금융 투자 전략가", "desc": "세계 경제 흐름을 읽고 정밀한 투자 지도를 그리는 전문가!"}
        ],
        "tip": "🎓 혼자 몰입해서 깊게 연구할 수 있는 독립적인 환경이 잘 맞아요!"
    },
    "INTP 🔬 (아이디어 파신기)": {
        "tag": "🧪 호기심 많은 천재 과학자",
        "traits": "🔍 끝없는 호기심 | 🧩 문제 해결 능력 | 📖 지적 탐구열",
        "jobs": [
            {"title": "🧬 생명공학 연구원", "desc": "유전자와 바이러스를 연구해 인류를 구하는 비밀 요원!"},
            {"title": "🕹️ 게임 시스템 디자이너", "desc": "복잡하고 재미있는 게임 속 세계의 법칙을 창조!"},
            {"title": "🔐 사이버 보안 전문가", "desc": "해커의 공격으로부터 중요 정보를 지키는 디지털 방패!"},
            {"title": "🌌 이론 물리학자", "desc": "우주의 근본 원리와 차원의 비밀을 밝혀내는 탐험가!"}
        ],
        "tip": "🎓 정해진 틀보다는 자율성이 보장된 연구 환경에서 능력이 폭발해요!"
    },
    "ENTJ 👑 (대담한 통솔자)": {
        "tag": "🦁 카리스마 넘치는 리더",
        "traits": "⚡ 탁월한 추진력 | 🗺️ 목표 지향적 | 🗣️ 강력한 설득력",
        "jobs": [
            {"title": "💼 글로벌 CEO", "desc": "멋진 팀원들을 이끌고 세계 시장을 누비는 리더!"},
            {"title": "👔 경영 컨설턴트", "desc": "위기에 빠진 기업을 진단하고 성공 솔루션을 제공!"},
            {"title": "⚖️ 대형 로펌 변호사", "desc": "논리적인 말빨과 정밀한 법률 지식으로 승리를 쟁취!"},
            {"title": "🎬 영화/콘텐츠 총괄 프로듀서", "desc": "수백 명의 스태프를 지휘해 대작 프로젝트를 제작!"}
        ],
        "tip": "🎓 리더십을 발휘하고 직접 프로젝트를 주도할 수 있는 직무를 찾아보세요!"
    },
    "ENTP 💡 (뜨거운 논쟁가)": {
        "tag": "🦊 세상을 바꿀 아이디어 발명가",
        "traits": "🔥 넘치는 창의력 | 🗣️ 화려한 입담 | 🚀 도전과 변화 선호",
        "jobs": [
            {"title": "🚀 스타트업 창업가", "desc": "세상에 없던 새로운 서비스로 판도를 뒤엎는 혁신가!"},
            {"title": "🎨 크리에이티브 디렉터", "desc": "상상할 수 없는 기발한 광고와 브랜딩을 기획!"},
            {"title": "🎤 전문 방송인/유튜버", "desc": "화려한 입담과 기획력으로 대중의 마음을 사로잡음!"},
            {"title": "📊 정치/시사 평론가", "desc": "사회 현상을 날카롭게 분석하고 색다른 시각을 제시!"}
        ],
        "tip": "🎓 반복적인 루틴 업무는 NO! 늘 새로운 도전이 가득한 환경이 최고예요!"
    },
    "ENFP 🦄 (재기발랄한 활동가)": {
        "tag": "🌈 열정 넘치는 인간 비타민",
        "traits": "✨ 무한한 상상력 | 💖 공감과 소통 | 🎈 에너지 파워업",
        "jobs": [
            {"title": "🎪 이벤트/축제 기획자", "desc": "사람들에게 잊지 못할 행복과 즐거움을 선물하는 파티 플래너!"},
            {"title": "🎨 웹툰/일러스트 작가", "desc": "상상 속 판타지 세계를 매력적인 그림과 스토리로 표현!"},
            {"title": "✈️ 여행 크리에이터", "desc": "전 세계를 누비며 특별한 경험과 문화를 전달하는 여행가!"},
            {"title": "🧠 심리 치료사", "desc": "마음이 아픈 사람들의 이야기를 듣고 따뜻하게 치유!"}
        ],
        "tip": "🎓 창의성을 자유롭게 발휘하고 사람들과 긍정적 에너지를 주고받으세요!"
    },
    "INFJ 🔮 (선의의 옹호자)": {
        "tag": "🌟 통찰력 있는 영혼의 멘토",
        "traits": "🕊️ 깊은 공감 능력 | 🔮 날카로운 직관 | 📜 신념과 진정성",
        "jobs": [
            {"title": "📚 베스트셀러 작가", "desc": "사람들의 마음을 울리는 깊이 있는 문장과 이야기를 창조!"},
            {"title": "🌱 NGO 국제기구 활동가", "desc": "더 나은 세상을 위해 구호 활동과 인권 보호에 앞장서!"},
            {"title": "🏛️ 미술관 큐레이터", "desc": "예술 작품 속에 숨겨진 이야기와 가치를 세상에 전달!"},
            {"title": "🏫 진로 상담 교사", "desc": "학생 한 명 한 명의 가능성을 찾아주고 꿈을 펼치게 도와줌!"}
        ],
        "tip": "🎓 자신의 가치관과 부합하고 사회에 선한 영향력을 줄 수 있는 일을 선택하세요!"
    }
}

# -----------------------------------------------------------------------------
# 4. 메인 화면 레이아웃
# -----------------------------------------------------------------------------

# 헤더 섹션
st.markdown("<h1 class='main-title'>✨ 🎉 🔮 MBTI 진로 탐험대 🔮 🎉 ✨</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-title'>나의 성격 유형 속에 숨겨진 <b>인생 직업</b>을 찾아 떠나볼까요? 🚀🧭</p>", unsafe_allow_html=True)

# 풍선 효과
st.balloons()

# 사이드바 설정
st.sidebar.header("🎯 MBTI 선택하기")
st.sidebar.write("당신의 MBTI 유형을 고르면 맞춤형 진로 지도가 펼쳐집니다! 👇")

selected_mbti = st.sidebar.selectbox(
    "👉 MBTI를 선택해 주세요:",
    list(mbti_data.keys())
)

st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip**: 진로 설정은 MBTI뿐만 아니라 자신의 흥미와 적성도 함께 고려하는 것이 중요해요! 🌈")

# 선택된 MBTI 데이터 가져오기
data = mbti_data[selected_mbti]

# 메인 콘텐츠 영역
st.markdown(f"## {selected_mbti}")
st.markdown(f"### 🏷️ **{data['tag']}**")

# 로딩 애니메이션
with st.spinner("🔮 마법 구슬이 당신의 미래 직업을 탐색 중입니다..."):
    time.sleep(0.3)

# 성격 특성 상자
st.markdown(f"<div class='trait-box'>✨ 핵심 성격 특성: {data['traits']} ✨</div>", unsafe_allow_html=True)

st.markdown("### 🌟 당신에게 딱 맞는 추천 직업 TOP 4")
st.write("")

# 직업 카드 2x2 배치
cols = st.columns(2)

for idx, job in enumerate(data["jobs"]):
    col = cols[idx % 2]
    with col:
        st.markdown(f"""
        <div class='feature-card'>
            <h4><span class='job-badge'>RECOMMEND #{idx+1}</span> {job['title']}</h4>
            <p style='color: #555; margin-top: 10px; font-size: 1rem;'>{job['desc']}</p>
        </div>
        """, unsafe_allow_html=True)

# 꿀팁 및 조언 박스
st.markdown("---")
st.success(f"💖 **진로 교육 꿀팁!** \n\n{data['tip']}")

# 하단 화려한 데코레이션
st.markdown("---")
col_bottom1, col_bottom2, col_bottom3 = st.columns(3)
with col_bottom1:
    st.metric(label="⭐ 성격 적합도", value="99.9%", delta="최상")
with col_bottom2:
    st.metric(label="🚀 미래 성장성", value="HIGH", delta="상승세")
with col_bottom3:
    st.metric(label="🎁 행복 지수", value="100점", delta="매우 만족")

