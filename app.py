import streamlit as st

st.markdown("<style>.stApp {direction: rtl;}</style>", unsafe_allow_html=True)

st.title("הכנה לראיון עבודה")
job = st.text_area("דרישות המשרה")

if st.button("צור שאלות"):
    st.write(f"קיבלתי טקסט באורך {len(job)} תווים")
