import streamlit as st

st.set_page_config(page_title="Lexsy — Legal Assistant", layout="wide")
st.title("Legal Document Assistant")

with st.sidebar:
    st.markdown("### Setup")
    st.caption("This is the starter scaffold. Upload & AI features will be added next.")

st.success("Project scaffold is ready. Next steps: add DOCX upload, detection, semantic AI.")
st.write("• Streamlit is running ")
st.write("• Dependencies installed ")
st.write("• Ready to implement Step 2 (DOCX parsing + regex detection)")
