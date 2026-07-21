import streamlit as st

# ── 사이드바: 화면 왼쪽에 별도로 붙는 안내 영역 ──
with st.sidebar:
    st.image("Image/학교로고캡처.png", use_container_width=True)  # 사이드바에도 로고 작게 표시
    st.subheader("ℹ️ 안내")
    st.write("이 페이지는 교과 융합 수업 아이디어를 모아둔 안내소입니다.")
    st.write("궁금한 점은 연구부(내선 000)로 문의해주세요.")

# ── 본문 상단 배너 로고 ──
st.image("Image/학교로고캡처.png", use_container_width=True)

# 페이지 제목
st.title("🌱 교과 융합 수업 안내소")

# 소개 글
st.write("여러 교과를 연결하는 재미있는 수업 아이디어를 모아둔 공간입니다.")

# ── 숫자로 현황을 보여주는 부분 (metric) ──
# columns로 화면을 3칸으로 나눠서, 각 칸에 숫자 하나씩 배치
col1, col2, col3 = st.columns(3)
col1.metric("등록된 아이디어", "3개")
col2.metric("참여 교과", "6개")
col3.metric("진행 학기", "2026-1학기")

st.divider()

# ── '왜 필요한가'를 설명하는 펼치기 상자 ──
# 기본적으로 접혀있다가, 클릭하면 펼쳐지는 상자
with st.expander("📖 왜 교과 융합 수업이 필요할까요?"):
    st.write(
        "한 가지 주제를 여러 교과의 시선으로 함께 바라보면, "
        "학생들은 지식을 따로따로가 아니라 연결된 것으로 이해하게 됩니다. "
        "이 안내소는 그런 수업을 설계할 때 참고할 아이디어를 모아둡니다."
    )

st.divider()

# ── 상호작용 부분 (기존과 동일) ──
ideas = {
    "국어 + 과학": {"icon": "📰", "text": "환경 신문 기사를 읽고 한 문단으로 요약해보기"},
    "수학 + 미술": {"icon": "🎨", "text": "도형을 반복해서 배치한 패턴 아트 만들기"},
    "사회 + 정보": {"icon": "🗺️", "text": "우리 동네 인구 데이터를 지도로 표현해보기"},
}

choice = st.selectbox("어떤 조합의 융합 수업이 궁금하신가요?", list(ideas.keys()))

icon_col, text_col = st.columns([1, 4])
with icon_col:
    st.markdown(f"<h1 style='text-align: center;'>{ideas[choice]['icon']}</h1>", unsafe_allow_html=True)
with text_col:
    st.info(f"💡 추천 아이디어: {ideas[choice]['text']}")

st.divider()
st.subheader("🔜 앞으로 추가될 기능")
st.write("- 📊 교과별 성취기준을 매칭해서 융합 포인트를 찾아주는 기능 (준비 중)")

# ── 맨 아래 작은 안내 문구 ──
st.caption("제작: 연구부 · 2026 융합교육 마이크로디그리 실습")