import streamlit as st
import random

st.set_page_config(page_title="Temple Dash", page_icon="🏃", layout="wide")

PRIMARY = "#00A86B"
DANGER = "#EF4444"
YELLOW = "#FFB400"
BG = "#F7F9FB"
TEXT = "#0F172A"
CARD = "#FFFFFF"

if "score" not in st.session_state:
    st.session_state.score = 0
if "coin" not in st.session_state:
    st.session_state.coin = 0
if "lane" not in st.session_state:
    st.session_state.lane = 1
if "jump" not in st.session_state:
    st.session_state.jump = False
if "game_over" not in st.session_state:
    st.session_state.game_over = False
if "obstacle_lane" not in st.session_state:
    st.session_state.obstacle_lane = random.randint(0, 2)

st.markdown(f"""
<style>
    .main {{background:{BG}; color:{TEXT};}}
    .title {{font-size:42px; font-weight:800; color:{TEXT};}}
    .card {{background:{CARD}; padding:18px; border-radius:18px; box-shadow:0 8px 24px rgba(15,23,42,0.08);}}
    .pill {{display:inline-block; padding:6px 12px; border-radius:999px; background:rgba(0,168,107,0.12); color:{PRIMARY}; font-weight:700;}}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">Temple Dash</div>', unsafe_allow_html=True)
st.write("Phone se chalne wala simple endless runner demo game.")

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f'<div class="card"><div class="pill">Score</div><h2>{st.session_state.score}</h2></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="card"><div class="pill">Coins</div><h2>{st.session_state.coin}</h2></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="card"><div class="pill">Lane</div><h2>{st.session_state.lane + 1}</h2></div>', unsafe_allow_html=True)

st.divider()

track = ["⬜⬜⬜", "⬜⬜⬜", "⬜⬜⬜"]
track[st.session_state.lane] = "🏃"
if st.session_state.obstacle_lane == 0:
    row0 = "🪨⬜⬜"
    row1 = "⬜⬜⬜"
    row2 = "⬜⬜⬜"
elif st.session_state.obstacle_lane == 1:
    row0 = "⬜⬜⬜"
    row1 = "🪨⬜⬜"
    row2 = "⬜⬜⬜"
else:
    row0 = "⬜⬜⬜"
    row1 = "⬜⬜⬜"
    row2 = "🪨⬜⬜"

st.markdown(f"""
<div class="card" style="font-size:34px; text-align:center; letter-spacing:8px; line-height:1.8;">
{row0}<br>{row1}<br>{row2}
</div>
""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
with c1:
    if st.button("⬅ Left", use_container_width=True):
        st.session_state.lane = max(0, st.session_state.lane - 1)
with c2:
    if st.button("⬆ Jump", use_container_width=True):
        st.session_state.jump = True
with c3:
    if st.button("➡ Right", use_container_width=True):
        st.session_state.lane = min(2, st.session_state.lane + 1)
with c4:
    if st.button("💰 Coin", use_container_width=True):
        st.session_state.coin += 1

if st.button("Start / Next Move", use_container_width=True) and not st.session_state.game_over:
    st.session_state.score += 10
    if st.session_state.lane == st.session_state.obstacle_lane and not st.session_state.jump:
        st.session_state.game_over = True
    else:
        st.session_state.obstacle_lane = random.randint(0, 2)
        st.session_state.jump = False
        st.rerun()

if st.session_state.game_over:
    st.error("Game Over! Restart press karo.")
    if st.button("Restart", use_container_width=True):
        st.session_state.score = 0
        st.session_state.coin = 0
        st.session_state.lane = 1
        st.session_state.jump = False
        st.session_state.game_over = False
        st.session_state.obstacle_lane = random.randint(0, 2)
        st.rerun()
