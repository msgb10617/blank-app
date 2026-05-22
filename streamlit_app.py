import streamlit as st

# 앱 제목 설정
st.title("🚚 배송비 계산기 프로그램")
st.subheader("정기 회원 여부와 주문 금액을 입력해주세요.")

st.divider() # 구분선

# 1. 사용자 입력 받기
# 라디오 버튼을 이용해 y/n 선택
member = st.radio("정기 회원입니까?", ("예 (y)", "아니오 (n)"))
# 숫자 입력창 (기본값 0, 100원 단위로 조절 가능)
total = st.number_input("주문 금액은 얼마입니까? (원)", min_value=0, value=0, step=100)

st.divider() # 구분선

# 2. 배송비 계산 및 결과 출력 버튼
if st.button("결제 금액 계산하기"):
    # 정기 회원인 경우
    if member == "예 (y)":
        st.info("💡 정기회원으로 배송비가 면제됩니다.")
    # 정기 회원이 아닌 경우
    else:
        st.warning("⚠️ 배송비 3,000원이 부과됩니다.")
        total += 3000
    
    # 최종 금액 출력 (강조 효과)
    st.success(f"💰 총 결제 금액은 **{total:,}원** 입니다.")