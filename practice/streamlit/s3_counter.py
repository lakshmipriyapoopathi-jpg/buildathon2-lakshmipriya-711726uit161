"""
🔴 HARD · Exercise S3: Counter with reset
Task: two buttons, +1 and Reset. The count must NOT reset by itself when you click.

1. Copy the code from 03-PRACTICE.md, Exercise S3, below this box, and read "How it works".
2. Run it (terminal in the practice/streamlit folder):
       streamlit run s3_counter.py
3. "Your turn": add the -1 button from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
# Put the code from the guide here (start with: import streamlit as st).
import streamlit as st

st.title("Counter with Reset")

# Create the count only once, the first time the page loads
if "count" not in st.session_state:
    st.session_state.count = 0

def increment():
    st.session_state.count += 1

def reset():
    st.session_state.count = 0

col1, col2 = st.columns(2)
col1.button("+1", on_click=increment)
col2.button("Reset", on_click=reset)

st.header(f"Count: {st.session_state.count}")