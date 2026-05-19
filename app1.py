# Basic text input
import streamlit as st

# ── Pastel Theme ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Google Fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap');

/* ── Page background & base font ── */
html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    background: linear-gradient(135deg, #fde8f0 0%, #e8f4fd 35%, #edf5e1 65%, #fdf3e8 100%) !important;
    font-family: 'Nunito', sans-serif !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #fce4ec !important;
}

/* ── Main content block ── */
[data-testid="block-container"] {
    background: rgba(255,255,255,0.55);
    border-radius: 24px;
    padding: 2rem 2.5rem !important;
    backdrop-filter: blur(8px);
    box-shadow: 0 8px 32px rgba(180,140,200,0.12);
}

/* ── Titles (h1) ── */
h1 {
    font-family: 'Nunito', sans-serif !important;
    font-weight: 800 !important;
    background: linear-gradient(90deg, #f48fb1, #90caf9, #a5d6a7, #ffcc80);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-top: 1.5rem !important;
}

/* ── Subheaders (h2, h3) ── */
h2, h3 {
    color: #b39ddb !important;
    font-family: 'Nunito', sans-serif !important;
    font-weight: 700 !important;
}

/* ── Normal text & labels ── */
p, label, .stMarkdown, [data-testid="stText"] {
    color: #6d6875 !important;
    font-family: 'Nunito', sans-serif !important;
}

/* ── Text inputs & text areas ── */
input[type="text"], input[type="password"], input[type="number"], textarea {
    background: #fce4ec !important;
    border: 2px solid #f8bbd0 !important;
    border-radius: 12px !important;
    color: #6d6875 !important;
    font-family: 'Nunito', sans-serif !important;
    transition: border-color 0.2s;
}
input[type="text"]:focus, input[type="password"]:focus,
input[type="number"]:focus, textarea:focus {
    border-color: #b39ddb !important;
    box-shadow: 0 0 0 3px rgba(179,157,219,0.2) !important;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #f8bbd0, #b2ebf2) !important;
    color: #6d6875 !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 0.5rem 1.6rem !important;
    font-family: 'Nunito', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    box-shadow: 0 4px 14px rgba(244,143,177,0.3) !important;
    transition: transform 0.15s, box-shadow 0.15s !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 7px 20px rgba(244,143,177,0.45) !important;
}

/* ── Form submit button ── */
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #c5e1a5, #80deea) !important;
    color: #4e6b50 !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 0.5rem 1.6rem !important;
    font-family: 'Nunito', sans-serif !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 14px rgba(165,214,167,0.4) !important;
}
.stFormSubmitButton > button:hover {
    transform: translateY(-2px) !important;
}

/* ── Sliders ── */
[data-testid="stSlider"] > div > div > div > div {
    background: linear-gradient(90deg, #f48fb1, #90caf9) !important;
}
[data-testid="stSlider"] > div > div > div > div > div {
    background: #f48fb1 !important;
    border: 3px solid #fff !important;
    box-shadow: 0 2px 8px rgba(244,143,177,0.4) !important;
}

/* ── Radio & checkbox ── */
[data-testid="stRadio"] label, [data-testid="stCheckbox"] label {
    color: #7986cb !important;
    font-weight: 600 !important;
}

/* ── Select box ── */
[data-testid="stSelectbox"] > div > div {
    background: #e8f4fd !important;
    border: 2px solid #b2ebf2 !important;
    border-radius: 12px !important;
    color: #6d6875 !important;
}

/* ── Tables & dataframes ── */
[data-testid="stTable"] table {
    background: rgba(255,255,255,0.7) !important;
    border-radius: 16px !important;
    overflow: hidden;
}
[data-testid="stTable"] thead tr th {
    background: linear-gradient(90deg, #f8bbd0, #e1bee7) !important;
    color: #6d6875 !important;
    font-family: 'Nunito', sans-serif !important;
    font-weight: 700 !important;
}
[data-testid="stTable"] tbody tr:nth-child(even) td {
    background: #fce4ec44 !important;
}
[data-testid="stTable"] tbody tr:hover td {
    background: #b2ebf244 !important;
}

/* ── Dataframe ── */
[data-testid="stDataFrame"] iframe {
    border-radius: 12px !important;
}

/* ── File uploader ── */
[data-testid="stFileUploader"] > div {
    background: #f3e5f5 !important;
    border: 2px dashed #ce93d8 !important;
    border-radius: 16px !important;
}

/* ── Success / info / warning boxes ── */
[data-testid="stAlert"] {
    border-radius: 14px !important;
}
.stSuccess {
    background: #f1f8e9 !important;
    border-left: 5px solid #a5d6a7 !important;
    color: #4e6b50 !important;
}

/* ── Form container ── */
[data-testid="stForm"] {
    background: rgba(255,255,255,0.6) !important;
    border: 2px solid #f8bbd0 !important;
    border-radius: 20px !important;
    padding: 1.5rem !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: #fce4ec; border-radius: 8px; }
::-webkit-scrollbar-thumb { background: #f48fb1; border-radius: 8px; }
::-webkit-scrollbar-thumb:hover { background: #b39ddb; }
</style>
""", unsafe_allow_html=True)
# ── End Pastel Theme ──────────────────────────────────────────────────────────

st.title("Text Input Example")
name = st.text_input("What's your name?", "Type here...")
if name != "Type here...":
    st.write(f"Hello {name}!")
# Password input
password = st.text_input("Enter password", type="password")
# Number input example
st.title("Number Input Example")
age = st.number_input("Enter your age", min_value=0, max_value=120, value=25)
st.write(f"You are {age} years old")
# Button example
st.title("Button Example")
if st.button("Click me!"):
    st.write("Button was clicked!")
else:
    st.write("Button hasn't been clicked yet")
# Slider examples
st.title("Slider Examples")
# Numeric slider
number = st.slider("Pick a number", 0, 100, 50)
st.write(f"You picked: {number}")
# Time slider
from datetime import time
appointment = st.slider(
"Schedule your appointment:",
value=(time(11, 30), time(12, 45))
)
st.write("Your appointment:", appointment)
# Checkbox example
st.title("Checkbox Example")
if st.checkbox("Show/Hide"):
    st.write("You can see this text!")
# Radio buttons
st.title("Selection Examples")
favorite_color = st.radio(
"What's your favorite color?",
    ["Red", "Green", "Blue"]
)
st.write(f"Your favorite color is {favorite_color}")
# Select box
activity = st.selectbox(
"What are you doing?",
    ["Eating", "Sleeping", "Coding"]
)
st.write(f"You are {activity}")
# Data structure examples
st.title("Data Structure Examples")
# List example
my_list = ["apple", "banana", "orange"]
st.write("List:", my_list)
# Dictionary example
my_dict = {
"name": "John",
"age": 30,
"city": "New York"
}
st.write("Dictionary:", my_dict)
# Table example
import pandas as pd
df = pd.DataFrame({
'Name': ['Rama', 'Joury', 'Deema'],
'Age': [25, 30, 35],
'City': [' London', 'Paris', 'New York']
})
st.write("Simple table:")
st.table(df)
st.write("Interactive dataframe:")
st.dataframe(df)
# File uploader example
st.title("File Uploader Example")
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Data from your CSV file:")
    st.dataframe(df)
# Session state example
st.title("Counter Example with Session State")
if 'count' not in st.session_state:
    st.session_state.count = 0
if st.button('Increment'):
    st.session_state.count += 1
st.write('Count = ', st.session_state.count)
# Form example
st.title("Contact Form Example")
with st.form("contact_form"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    message = st.text_area("Message")
    submitted = st.form_submit_button("Submit")
if submitted:
        st.success("Thank you for your message!")
        st.write(f"We'll contact {name} at {email}")