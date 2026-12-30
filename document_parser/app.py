import streamlit as st

from fields import find_date, find_merchant, find_total
from ocr import read_text

st.title("Receipt reader")
photo = st.file_uploader("Choose a receipt photo", type=["png", "jpg", "jpeg"])

if photo is not None and st.button("Read receipt"):
    text = read_text(photo.getvalue(), photo.type)
    st.write("Merchant:", find_merchant(text))
    st.write("Date:", find_date(text))
    st.write("Total:", find_total(text))
    st.text(text)