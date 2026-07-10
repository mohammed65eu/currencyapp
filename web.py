import streamlit as st

st.title("محول العملات الذكي")

usd_amount = st.number_input("أدخل المبلغ بالدولار:", min_value=0.0, value=100.0)

iqd_result = usd_amount * 1450.0
sar_result = usd_amount * 3.75

st.write(f"الدينار العراقي: {iqd_result} دينار")
st.write(f"الريال السعودي: {sar_result} ريال")