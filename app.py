import streamlit as st
import random

st.set_page_config(page_title="HiGuess", page_icon="🎯", layout="centered")

st.markdown("""
<style>
.stApp { background: #FFF5F7; }
.block-container {
.block-container {
    max-width: 430px !important;
    width: 430px !important;
    height: 760px !important;
    margin: 20px auto !important;
    margin-left: auto !important;
    margin-right: auto !important;
}
}
h1 { color: #C2185B !important; text-align: center !important; font-size: 42px !important; margin: 0 !important; }
h2, h3 { color: #222 !important; text-align: center !important; margin: 8px 0 !important; }
p { text-align: center; color: #222; font-weight: 700; }
div[data-testid="stButton"] { width: 100% !important; margin-bottom: 6px !important; }
div[data-testid="stButton"] > button {
    background: #FFF0F3 !important;
    border: 2px solid #FF6B8B !important;
    border-radius: 16px !important;
    height: 60px !important;
    min-height: 60px !important;
    width: 100% !important;
}
div[data-testid="stButton"] > button:hover { background: #FF6B8B !important; }
div[data-testid="stButton"] > button p {
    color: #C2185B !important;
    font-size: 16px !important;
    font-weight: 700 !important;
    text-align: center !important;
    white-space: normal !important;
    line-height: 1.2 !important;
}
div[data-testid="stButton"] > button:hover p { color: white !important; }
</style>
""", unsafe_allow_html=True)

for k, v in {"dollars":0,"page":"home","secret":None,"category":None,"msg":""}.items():
    if k not in st.session_state: st.session_state[k] = v

DATA = {
    "📅 Days": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
    "🗓️ Months": ["January","February","March","April","May","June","July","August","September","October","November","December"],
    "🍎 Fruits": ["Apple","Mango","Banana","Orange","Grapes","Strawberry","Watermelon","Pineapple","Peach","Cherry"],
    "🥕 Vegetables": ["Potato","Tomato","Onion","Carrot","Cabbage","Spinach","Lady Finger","Brinjal","Peas","Cauliflower"],
    "🎮 Games": ["Free Fire","PUBG","Tic Tac Toe","Car Racing","Candy Crush","Ludo","Subway Surfers","Temple Run","Chess","Football"],
    "🎨 Colors": ["Red","Blue","Green","Yellow","Pink","Purple","Black","White","Orange","Brown","Grey","Golden"],
}

def new_secret():
    cat = st.session_state.category
    if cat == "1 to 10": st.session_state.secret = random.randint(1,10)
    elif cat == "1 to 20": st.session_state.secret = random.randint(1,20)
    else: st.session_state.secret = random.choice(DATA[cat])

def start(cat):
    st.session_state.category = cat
    st.session_state.msg = ""
    new_secret()
    st.session_state.page = "play"
    st.rerun()

def check(choice):
    if choice == st.session_state.secret:
        st.session_state.dollars += 1000
        st.session_state.msg = f"✅ Correct! +1000 | Secret was {st.session_state.secret}. Next guess 👇"
        st.balloons()
    else:
        st.session_state.dollars -= 50
        extra = ""
        if isinstance(choice, int):
            extra = " Too Low ⬆️" if choice < st.session_state.secret else " Too High ⬇️"
        st.session_state.msg = f"❌ Wrong! -50 | Secret was {st.session_state.secret}.{extra} Next guess 👇"
    new_secret()
    st.rerun()

def header():
    st.markdown("<h1>🎯 HiGuess</h1>", unsafe_allow_html=True)
    st.markdown(f"<h3>💵 $ {st.session_state.dollars} Dollars</h3>", unsafe_allow_html=True)

if st.session_state.page == "home":
    header()
    st.write("Welcome! Guess Right and Win +1000 Dollars.")
    st.write(""); st.write(""); st.write(""); st.write("")
    c1, c2, c3 = st.columns([0.2, 1, 0.2])
    with c2:
        if st.button("▶ Start Your Game", use_container_width=True):
            st.session_state.page = "categories"
            st.rerun()

elif st.session_state.page == "categories":
    header()
    st.markdown("### Choose Category")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🔢 1 to 10", use_container_width=True): start("1 to 10")
    with c2:
        if st.button("🔢 1 to 20", use_container_width=True): start("1 to 20")
    cats = list(DATA.keys())
    for i in range(0, len(cats), 2):
        c1, c2 = st.columns(2)
        with c1:
            if st.button(cats[i], use_container_width=True): start(cats[i])
        if i+1 < len(cats):
            with c2:
                if st.button(cats[i+1], use_container_width=True): start(cats[i+1])
    st.write("")
    if st.button("🏠 Back to Home", use_container_width=True):
        st.session_state.page = "home"; st.rerun()

elif st.session_state.page == "play":
    header()
    st.markdown(f"### {st.session_state.category}")
    if st.session_state.msg:
        st.info(st.session_state.msg)
    st.write("Computer has chosen one. Guess it:")

    if st.session_state.category in ["1 to 10","1 to 20"]:
        max_num = 10 if st.session_state.category=="1 to 10" else 20
        guess = st.number_input(f"Number 1 to {max_num}", 1, max_num, 1)
        if st.button("✅ Check Guess", use_container_width=True): check(int(guess))
    else:
        options = DATA[st.session_state.category]
        for i in range(0, len(options), 2):
            c1, c2 = st.columns(2)
            with c1:
                if st.button(options[i], key=f"a{i}", use_container_width=True): check(options[i])
            if i+1 < len(options):
                with c2:
                    if st.button(options[i+1], key=f"b{i}", use_container_width=True): check(options[i+1])

    st.write(""); st.write("")
    if st.button("⬅ Change Category", use_container_width=True):
        st.session_state.page = "categories"; st.rerun()