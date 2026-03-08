import streamlit as st
import google.generativeai as genai
from datetime import datetime

st.set_page_config(page_title="수리일상 AI 도우미 🐱", page_icon="😼", layout="wide")

# 사이드바에 API 키 입력 (보안 위해)
with st.sidebar:
    st.title("설정")
    api_key = st.text_input("AIzaSyCoFkYEvENAOkUXBhaaQR1CxmudTzyW6FM", type="password", help="무료 키 발급 1분!")
    if not api_key:
        st.info("키를 입력하면 바로 시작돼요!")
        st.stop()

# ... (위쪽은 그대로 두고 아래 부분만 교체)

try:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-flash-latest')  # ← 여기 변경! (또는 'gemini-2.5-flash')
    # 테스트 프롬프트도 안전하게
    test_resp = model.generate_content("테스트: 한국어로 '연결 성공!'이라고만 답해")
    if "연결 성공" in test_resp.text:
        st.sidebar.success("연결 성공! 이제 놀아보자 🐾")
    else:
        st.sidebar.warning("연결은 됐지만 응답이 이상해요. 모델 이름 다시 확인!")
except Exception as e:
    st.sidebar.error(f"연결 실패 ㅠㅠ\n{str(e)}\n\n→ 모델 이름이 'gemini-flash-latest' 또는 'gemini-2.5-flash'로 맞는지 확인!\n키 재발급: https://aistudio.google.com/app/apikey")
    st.stop()
st.title("수리일상 전용 AI 채널 도우미 🐱✨")
st.markdown("고양이 일상 숏폼/브이로그에 최적화된 이름·설명·태그 만들어줌")
st.caption(f"현재: {datetime.now().strftime('%Y년 %m월 %d일 %H:%M')} 기준")

tab1, tab2 = st.tabs(["채널 이름 추천", "전체 브랜딩 한 번에"])

with tab1:
    st.subheader("1. 채널 이름 뽑기")
    col1, col2 = st.columns(2)
    with col1:
        niche = st.text_input("주제/키워드", value="고양이 일상, 귀여운 수리", help="쉼표로 여러 개 넣어도 OK")
    with col2:
        vibe = st.selectbox("느낌", ["귀엽고 발랄", "심플+깔끔", "유머+밈", "감성+힐링", "프로페셔널"])

    length = st.slider("이름 길이 느낌", 1, 3, 2, format="%d단어")

    if st.button("이름 10개 만들어줘!", type="primary", use_container_width=True):
        with st.spinner("수리가 생각 중... 😽"):
            try:
                prompt = f"""
                너는 한국 유튜브 네이밍 전문가 + 고양이 콘텐츠 크리에이터야.
                주제: {niche}
                느낌: {vibe}
                이름 길이: {length}단어 정도로

                수리일상 같은 귀여운 고양이 일상/숏폼 채널에 어울리는
                매력적이고 검색 잘 될 만한 채널 이름 10개 만들어줘.
                - 한국 시청자 타겟, 기억에 남고 발음 쉬운 거
                - 한글+영어 믹스 OK (예: 수리냥, MeowSuriDaily)
                - 각 이름 뒤에 (왜 이 이름이 좋은지 1문장 한국어 설명)
                출력 형식:
                **1. 이름**  
                (설명 한 줄)

                맨 위에 제일 추천하는 TOP 3개는 **굵게** 표시해줘.
                """

                response = model.generate_content(prompt)
                st.markdown(response.text)
            except Exception as err:
                st.error(f"아... 또 에러 ㅠ {str(err)}\n\n→ 1분 기다렸다가 다시 눌러봐 (rate limit 걸렸을 수 있음)")

with tab2:
    st.subheader("2. 전체 브랜딩 한 번에 (이름 + 설명 + 태그)")
    full_niche = st.text_area("채널 전체 설명 간단히", value="매일 수리의 귀여운 일상, 먹방, 낮잠, 장난 등 숏폼 위주")
    target = st.text_input("주 타겟", value="20~30대 한국 여성, 고양이 덕후")

    if st.button("브랜딩 세트 만들어줘!", type="primary"):
        with st.spinner("전체 패키지 생성 중..."):
            try:
                full_prompt = f"""
                한국 유튜브 전문가로서 아래 채널의 완벽한 브랜딩 세트 만들어줘.
                채널 설명: {full_niche}
                타겟: {target}

                출력:
                1. 가장 추천하는 채널 이름 1개 + 왜 좋은지
                2. 채널 설명 (150~200자, 매력적+키워드 포함)
                3. 추천 태그 15개 (한국어+영어 mix)
                4. 해시태그 10개 (인기 있을 만한 거)
                """

                resp = model.generate_content(full_prompt)
                st.markdown("### 완성된 브랜딩 세트")
                st.markdown(resp.text)
            except Exception as err:
                st.error(f"에러: {str(err)}\n\n대부분 키나 네트워크 문제야. 키 다시 넣거나 1~2분 쉬었다가 다시!")

st.markdown("---")
st.caption("이 앱이 맘에 들면 말해줘 → 다음에 TTS 목소리 샘플, 썸네일 아이디어 생성, 자동 스크립트까지 추가해줄게!")