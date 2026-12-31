import streamlit as st
import streamlit.components.v1 as components
import random

st.set_page_config(page_title="IPL Mega Auction Simulator", page_icon="🏏", layout="wide")

TEAMS = {
    "CSK": {"name": "Chennai Super Kings", "color": "#F9CD05"},
    "MI": {"name": "Mumbai Indians", "color": "#1D5DAA"},
    "RCB": {"name": "Royal Challengers Bengaluru", "color": "#D71920"},
    "KKR": {"name": "Kolkata Knight Riders", "color": "#6F4A8E"},
    "SRH": {"name": "Sunrisers Hyderabad", "color": "#F26522"},
    "RR": {"name": "Rajasthan Royals", "color": "#E83E8C"},
    "DC": {"name": "Delhi Capitals", "color": "#17479E"},
    "PBKS": {"name": "Punjab Kings", "color": "#D71920"},
    "GT": {"name": "Gujarat Titans", "color": "#1C2C45"},
    "LSG": {"name": "Lucknow Super Giants", "color": "#00AEEF"},
}

PLAYERS = [
    {"name":"Virat Kohli", "role":"Batter", "country":"India", "base":2.00, "rating":"Elite"},
    {"name":"Jasprit Bumrah", "role":"Bowler", "country":"India", "base":2.00, "rating":"Elite"},
    {"name":"Rashid Khan", "role":"All-rounder", "country":"Afghanistan", "base":2.00, "rating":"Elite"},
    {"name":"Jos Buttler", "role":"Wicketkeeper Batter", "country":"England", "base":2.00, "rating":"Elite"},
    {"name":"Ravindra Jadeja", "role":"All-rounder", "country":"India", "base":2.00, "rating":"Elite"},
    {"name":"Travis Head", "role":"Batter", "country":"Australia", "base":1.50, "rating":"Premium"},
    {"name":"Mohammed Siraj", "role":"Bowler", "country":"India", "base":1.00, "rating":"Premium"},
    {"name":"Rinku Singh", "role":"Batter", "country":"India", "base":1.00, "rating":"Premium"},
    {"name":"Heinrich Klaasen", "role":"Wicketkeeper Batter", "country":"South Africa", "base":1.50, "rating":"Premium"},
    {"name":"Hardik Pandya", "role":"All-rounder", "country":"India", "base":2.00, "rating":"Elite"},
    {"name":"Yuzvendra Chahal", "role":"Bowler", "country":"India", "base":1.00, "rating":"Premium"},
    {"name":"Phil Salt", "role":"Wicketkeeper Batter", "country":"England", "base":0.75, "rating":"Rising"},
]

def init_state():
    if "purse" not in st.session_state:
        st.session_state.purse = {t: 100.0 for t in TEAMS}
        st.session_state.squads = {t: [] for t in TEAMS}
        st.session_state.index = 0
        st.session_state.current_bid = PLAYERS[0]["base"]
        st.session_state.highest_team = None
        st.session_state.history = []
        st.session_state.finished = False

def current_player():
    return PLAYERS[st.session_state.index]

def next_player():
    if st.session_state.index + 1 >= len(PLAYERS):
        st.session_state.finished = True
        return
    st.session_state.index += 1
    st.session_state.current_bid = current_player()["base"]
    st.session_state.highest_team = None

def raise_bid(team):
    amount = st.session_state.current_bid + 0.25
    if st.session_state.purse[team] < amount:
        st.warning(f"{team} does not have enough purse for ₹{amount:.2f} Cr.")
        return
    st.session_state.current_bid = amount
    st.session_state.highest_team = team
    st.session_state.history.insert(0, f'{team} bid ₹{amount:.2f} Cr for {current_player()["name"]}')

def sell_player():
    team = st.session_state.highest_team
    if team is None:
        st.warning("Place at least one bid before selling this player.")
        return
    price = st.session_state.current_bid
    if st.session_state.purse[team] < price:
        st.error("The selected team does not have enough purse.")
        return
    p = current_player().copy()
    p["price"] = price
    st.session_state.squads[team].append(p)
    st.session_state.purse[team] -= price
    st.session_state.history.insert(0, f' SOLD: {p["name"]} → {team} for ₹{price:.2f} Cr')
    next_player()

def mark_unsold():
    st.session_state.history.insert(0, f' UNSOLD: {current_player()["name"]}')
    next_player()

init_state()
player = current_player() if not st.session_state.finished else None

# Animated header
components.html("""
<style>
*{box-sizing:border-box} body{margin:0;background:transparent;font-family:Arial,sans-serif}
.hero{position:relative;overflow:hidden;border-radius:20px;padding:28px 30px;color:white;
background:linear-gradient(115deg,#080d27,#17114b 48%,#3a0756);border:1px solid #4e3c91;
box-shadow:0 12px 35px #160d3c55}
.hero:before,.hero:after{content:"";position:absolute;width:240px;height:240px;border-radius:50%;
background:#9b5cff22;filter:blur(5px);animation:float 7s ease-in-out infinite}
.hero:before{right:10%;top:-150px}.hero:after{right:35%;bottom:-190px;animation-delay:2s}
@keyframes float{50%{transform:translate(35px,45px) scale(1.2)}}
.kicker{letter-spacing:4px;color:#c9b8ff;font-size:11px;font-weight:800}
.hero h1{font-size:clamp(28px,4vw,46px);margin:8px 0 5px;font-weight:900}
.hero p{margin:0;color:#d8d4ef}.live{display:inline-block;background:#e52d4d;color:white;
padding:6px 12px;border-radius:30px;font-size:11px;font-weight:900;letter-spacing:1px;
box-shadow:0 0 18px #ff315b88;animation:pulse 1.5s infinite}
@keyframes pulse{50%{box-shadow:0 0 28px #ff315bbb}}
</style>
<div class="hero"><span class="live">● LIVE AUCTION</span>
<div class="kicker" style="margin-top:15px">THE BIGGEST CRICKET SHOW</div>
<h1>IPL MEGA AUCTION <span style="color:#ffc83d">2026</span></h1>
<p>Build your dream squad. Make smart bids. Lift the trophy.</p></div>
""", height=190)

st.markdown("""
<style>
.stApp{background:radial-gradient(circle at 85% 5%,#25204a 0,#101426 38%,#0b1020 100%);color:#f7f7fb}
.block-container{padding-top:1.5rem;max-width:1450px}
h1,h2,h3,p,label,.stMarkdown{color:#f7f7fb}
[data-testid="stMetric"]{background:#171e35;border:1px solid #303b60;padding:13px 16px;border-radius:14px}
[data-testid="stMetricLabel"]{color:#aeb9d5}
.stButton>button{border-radius:10px;border:1px solid #514b83;background:#25244a;color:white;font-weight:700}
.stButton>button:hover{border-color:#ffc83d;color:#ffc83d;background:#302b5c}
.player-card{background:linear-gradient(145deg,#20294a,#151a31);border:1px solid #3e4a76;
border-radius:18px;padding:22px;min-height:250px;position:relative;overflow:hidden}
.player-card:after{content:"🏏";position:absolute;font-size:130px;right:-10px;bottom:-35px;opacity:.07;transform:rotate(-20deg)}
.player-name{font-size:32px;font-weight:900;margin:10px 0 5px;color:white}
.player-meta{color:#bac5df;font-size:14px}
.price{font-size:30px;font-weight:900;color:#ffd166;margin-top:20px}
.pill{display:inline-block;background:#433b70;color:#e6ddff;padding:5px 10px;border-radius:20px;font-size:11px;font-weight:800}
.section{font-size:19px;font-weight:850;margin:8px 0 14px}
.teamrow{padding:9px 12px;border-radius:10px;background:#171e35;border:1px solid #2d3858;margin:5px 0}
.smallmuted{color:#9eabc9;font-size:12px}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="section">🎙️ Auction floor</div>', unsafe_allow_html=True)

if st.session_state.finished:
    st.success("🏆 Auction completed! All players have been processed.")
    st.balloons()
else:
    player = current_player()
    left, right = st.columns([1.45, 1])
    with left:
        st.markdown(f"""
        <div class="player-card">
          <span class="pill">{player['rating'].upper()} PICK</span>
          <div class="player-name">{player['name']}</div>
          <div class="player-meta">{player['role']} &nbsp; • &nbsp; {player['country']}</div>
          <div class="price">₹ {st.session_state.current_bid:.2f} Cr</div>
          <div class="smallmuted">CURRENT BID &nbsp; | &nbsp; BASE PRICE ₹{player['base']:.2f} Cr</div>
        </div>""", unsafe_allow_html=True)
        st.progress((st.session_state.index + 1) / len(PLAYERS), text=f"Player {st.session_state.index + 1} of {len(PLAYERS)}")
    with right:
        st.markdown('<div class="section">💰 Place your bid</div>', unsafe_allow_html=True)
        team = st.selectbox("Choose bidding team", list(TEAMS.keys()), format_func=lambda x: f"{x} — {TEAMS[x]['name']}")
        st.metric("Team remaining purse", f"₹ {st.session_state.purse[team]:.2f} Cr")
        st.metric("Highest bidder", st.session_state.highest_team or "No bids yet")
        c1, c2 = st.columns(2)
        with c1:
            st.button("🔨 BID + ₹0.25 Cr", use_container_width=True, on_click=raise_bid, args=(team,))
        with c2:
            st.button("🔔 SOLD!", type="primary", use_container_width=True, on_click=sell_player)
        st.button("⛔ Mark UNSOLD", use_container_width=True, on_click=mark_unsold)
        st.caption("A bid is assigned to the selected team. The team with the highest bid wins the player.")

st.divider()
a,b,c = st.columns(3)
a.metric("Players remaining", max(0, len(PLAYERS)-st.session_state.index-(1 if st.session_state.finished else 0)))
b.metric("Players sold", sum(len(v) for v in st.session_state.squads.values()))
c.metric("Teams", len(TEAMS))

st.markdown('<div class="section">🏟️ Team purse & squads</div>', unsafe_allow_html=True)
cols = st.columns(5)
for i, code in enumerate(TEAMS):
    with cols[i % 5]:
        st.markdown(f'<div class="teamrow"><b style="color:{TEAMS[code]["color"]}">{code}</b><br><span class="smallmuted">{TEAMS[code]["name"]}</span></div>', unsafe_allow_html=True)
        st.metric("Purse left", f"₹{st.session_state.purse[code]:.2f} Cr")
        st.caption(f"Squad: {len(st.session_state.squads[code])} players")
        with st.expander(f"View {code} squad"):
            if st.session_state.squads[code]:
                for p in st.session_state.squads[code]:
                    st.write(f"**{p['name']}** — ₹{p['price']:.2f} Cr")
            else:
                st.caption("No players bought yet.")

with st.expander("📜 Auction activity"):
    if st.session_state.history:
        for item in st.session_state.history[:15]:
            st.write("• " + item)
    else:
        st.caption("Bids and results will appear here.")

st.divider()
x,y = st.columns([3,1])
with x:
    st.caption("Demo project • Sample player pool and fictional purse values. Not affiliated with the BCCI or IPL.")
with y:
    if st.button("↻ Reset auction", use_container_width=True):
        for key in ["purse","squads","index","current_bid","highest_team","history","finished"]:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()
