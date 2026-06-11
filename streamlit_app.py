import streamlit as st

# 1. 페이지 제목 및 가이드 설정
st.title("📦 무게별 택배 요금 계산기")
st.write("수하물 무게를 입력하고 추가하세요. 정산 결과는 아래에 실시간으로 표시됩니다.")

# 2. 세션 상태를 이용한 빈 리스트 생성 (기존 데이터 유지용)
if "baggage_weights" not in st.session_state:
    st.session_state.baggage_weights = []

# 3. 입력부: 숫자 입력 컴포넌트 (음수 입력 원천 차단)
user_input = st.number_input(
    "수하물의 무게를 입력하세요 (kg)", 
    min_value=0.0, 
    step=0.1, 
    format="%.1f"
)

# 버튼 배치를 위한 레이아웃 구성
col1, col2 = st.columns(2)

with col1:
    if st.button("➕ 수하물 추가", use_container_width=True):
        st.session_state.baggage_weights.append(user_input)
        st.toast(f"{user_input}kg 수하물이 추가되었습니다.")

with col2:
    if st.button("🗑️ 목록 초기화", use_container_width=True):
        st.session_state.baggage_weights = []
        st.rerun()

# 4. 정산 및 출력부 (while 루프 활용)
total_fare = 0

st.write("---")  # 정상적인 스트림릿 구분선 선언
st.subheader("🧾 무게별 택배 요금 계산 결과")

index = 0
list_length = len(st.session_state.baggage_weights)

if list_length > 0:
    while index < list_length:
        # 세션 리스트에서 인덱스로 무게 추출
        weight = st.session_state.baggage_weights[index]
        
        # 조건문을 통한 요금 계산
        if weight <= 5:
            fare = 5000   # 5kg 이하
        elif weight <= 10:
            fare = 8000   # 5kg 초과 ~ 10kg 이하
        elif weight <= 15:
            fare = 10000  # 10kg 초과 ~ 15kg 이하
        elif weight <= 20:
            fare = 12000  # 15kg 초과 ~ 20kg 이하
        else:
            fare = 15000  # 20kg 초과
        
        total_fare += fare
        
        # 화면에 결과 출력
        st.write(f"📦 **[{index + 1}번 수하물]** 무게: `{weight:4.1f}kg` ➡️ 요금: **{fare:,}원**")
        
        # 다음 수하물 처리를 위한 인덱스 증가
        index += 1

    st.write("---")
    # 최종 합산 금액 대형 텍스트 표시
    st.metric(label="💰 최종 총 요금", value=f"{total_fare:,}원")
else:
    st.info("현재 등록된 수하물이 없습니다. 무게를 입력하고 추가해 주세요.")