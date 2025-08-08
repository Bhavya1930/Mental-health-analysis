import streamlit as st 
from nlp_model import analyze_sentiment

st.title("Metal Health")
m=st.text_area("Enter the message")
sub=st.button("Click")
if sub:
    anal=analyze_sentiment(m)
    st.write(anal)