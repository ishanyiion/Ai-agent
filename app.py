import streamlit as st
from main import handle_request

st.set_page_config(page_title="AI Coding Agent", layout="wide")

st.title("🤖 AI Coding Agent")

# -----------------------------
# SESSION STATE
# -----------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -----------------------------
# FILE UPLOADER (NEW FEATURE)
# -----------------------------
uploaded_file = st.file_uploader(
    "📂 Upload a file",
    type=["py", "txt", "json", "csv", "md"]
)

if uploaded_file is not None:

    file_content = uploaded_file.read().decode("utf-8")

    st.success(f"File '{uploaded_file.name}' uploaded successfully")

    st.subheader("File Preview")
    st.code(file_content, language="python")

    if st.button("Analyze File"):
        response = handle_request(file_content)

        st.session_state.history.append(("You (File)", file_content))
        st.session_state.history.append(("Agent", response))

        st.rerun()

# -----------------------------
# CHAT DISPLAY
# -----------------------------
chat_container = st.container()

with chat_container:
    for role, message in st.session_state.history:
        st.markdown(f"**{role}:**")
        st.code(message, language="python")

# Spacer (keeps input at bottom feel)
st.markdown("<br><br><br>", unsafe_allow_html=True)

# -----------------------------
# BOTTOM INPUT AREA
# -----------------------------
input_container = st.container()

with input_container:
    user_input = st.text_area("You:", height=100)

    if st.button("Submit"):
        if user_input.strip():
            response = handle_request(user_input)

            st.session_state.history.append(("You", user_input))
            st.session_state.history.append(("Agent", response))

            st.rerun()