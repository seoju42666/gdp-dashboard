import streamlit as st
import pandas as pd
import plotly.express as px

# 1. 페이지 레이아웃을 넓게 설정
st.set_page_config(page_title="나의 자산관리", layout="wide")

# 2. 메인 타이틀
st.title("💰 나의 자산관리 대시보드")
st.subheader("환영합니다! 한눈에 자산 비중과 현황을 확인하세요.")

st.divider() # 구분선

# 3. 데이터 준비 (이 금액과 종류를 나중에 본인 자산으로 바꾸시면 됩니다)
asset_data = {
    "자산 종류": ["예적금", "국내주식", "미국주식", "가상화폐", "CMA 현금"],
    "보유 금액(원)":,
    "투자 성향": ["안전형", "공격형", "공격형", "초공격형", "안전형"]
}
df = pd.DataFrame(asset_data)

# 4. 상단 총 자산 요약 카드 표시
total_amount = df["보유 금액(원)"].sum()
st.metric(label="📊 나의 총 자산", value=f"{total_amount:,} 원")

st.divider() # 구분선

# 5. 화면을 왼쪽(col1)과 오른쪽(col2)으로 반반 나누기
col1, col2 = st.columns(2)

with col1:
    st.subheader("🗂️ 자산별 상세 현황")
    # 마우스로 정렬 가능한 스마트 표 출력
    st.dataframe(df, use_container_width=True)

with col2:
    st.subheader("🍕 자산 포트폴리오 비중")
    # Plotly 라이브러리로 도넛 모양의 원형 그래프 그리기
    fig = px.pie(
        df, 
        values='보유 금액(원)', 
        names='자산 종류', 
        hole=0.4, # 가운데 구멍 크기 (도넛 형태)
        color_discrete_sequence=px.colors.sequential.RdBu
    )
    # 대시보드 화면에 그래프 넣기
    st.plotly_chart(fig, use_container_width=True)
