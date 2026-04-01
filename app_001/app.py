import streamlit as st

# 페이지 설정
st.set_page_config(page_title="모임 회비 관리 계산기", layout="wide")

# CSS: Submit 버튼은 주황색, Clear 버튼은 연한 회색으로 고정
st.markdown("""
    <style>
    /* 1. 전체 버튼 공통 스타일 */
    .stButton > button {
        width: 100%;
        border-radius: 8px;
        font-weight: bold;
        height: 50px;
        border: none !important;
    }

    /* 2. Submit 버튼 (주황색) - Primary 속성 활용 */
    button[kind="primary"] {
        background-color: #ff6b00 !important;
        color: white !important;
    }
    button[kind="primary"]:hover {
        background-color: #e66000 !important;
    }

    /* 3. Clear 버튼 (연한 회색) - Secondary 속성 활용 */
    button[kind="secondary"] {
        background-color: #e9ecef !important;
        color: #333 !important;
    }
    button[kind="secondary"]:hover {
        background-color: #dee2e6 !important;
        color: #333 !important;
    }
    
    /* 팁 슬라이더 색상 (주황색 계열) */
    .stSlider [data-baseweb="slider"] {
        background-color: #ff6b00;
    }
    </style>
""", unsafe_allow_html=True)

# 제목 및 설명
st.title("모임 회비 관리 계산기")
st.caption("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

# 화면 레이아웃
col1, col2 = st.columns(2)

with col1:
    total_amount = st.number_input("총 금액 (원)", min_value=0, value=100000, step=1000)
    people_count = st.number_input("인원 수 (명)", min_value=1, value=4, step=1)
    tip_percent = st.slider("팁/서비스 비율 (%)", min_value=0, max_value=20, value=10)

# 계산
total_with_tip = total_amount * (1 + tip_percent / 100)
per_person = total_with_tip / people_count if people_count > 0 else 0

with col2:
    # 우측 결과 카드 디자인 (원본 사진 느낌)
    result_card = f"""
    <div style="background-color: #ffffff; padding: 25px; border: 1px solid #eee; border-radius: 12px; margin-top: 15px;">
        <p style="color: #888; font-size: 14px; margin-bottom: 5px;">1인당 금액 (원)</p>
        <div style="border: 1px solid #ddd; padding: 12px; border-radius: 6px; font-size: 20px; font-weight: bold; margin-bottom: 25px; background-color: #fff;">
            {int(per_person):,}
        </div>
        <p style="color: #888; font-size: 14px; margin-bottom: 5px;">팁 포함 총 금액 (원)</p>
        <div style="border: 1px solid #ddd; padding: 12px; border-radius: 6px; font-size: 20px; font-weight: bold; background-color: #fff;">
            {int(total_with_tip):,}
        </div>
    </div>
    """
    st.markdown(result_card, unsafe_allow_html=True)

# 버튼 배치
st.write("") # 간격
btn_col1, btn_col2 = st.columns(2)
with btn_col1:
    # kind="secondary" 스타일 적용을 위해 일반 버튼 사용
    if st.button("Clear", type="secondary"):
        st.rerun()
with btn_col2:
    # type="primary"를 사용하여 CSS에서 지정한 주황색 적용
    st.button("Submit", type="primary")