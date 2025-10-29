import streamlit as st
from fetcher import MockFetcher
from model import Elo
from scanner import Scanner
from papertrade import PaperTrader

st.set_page_config(page_title="Sports Scanner", layout="wide")

if "trader" not in st.session_state:
    st.session_state.trader = PaperTrader()
if "elo" not in st.session_state:
    st.session_state.elo = Elo()
if "fetcher" not in st.session_state:
    st.session_state.fetcher = MockFetcher()
if "opps" not in st.session_state:
    st.session_state.opps = []

fetcher = st.session_state.fetcher
elo = st.session_state.elo
scanner = Scanner(fetcher, elo)
trader = st.session_state.trader

st.sidebar.title("Menu")
page = st.sidebar.radio("", ["My App", "My Profile", "Explore", "Discuss", "Create App"])

if page == "My App":
    st.header("My App — Scanner & Paper Trading")
    if st.button("Scan now"):
        st.session_state.opps = scanner.scan_once()
    if not st.session_state.opps:
        st.info("No opportunities yet — tap Scan now.")
    else:
        for i, o in enumerate(st.session_state.opps):
            st.write(f"**{o['teams']}** — {o['outcome']}  odds: {o['odds']:.2f}  model_p: {o['model_p']:.2f}  EV/unit: {o['ev_per_unit']:.3f}")
            if st.button(f"Paper bet #{i}", key=f'bet_{i}'):
                trader.place(o)

    st.sidebar.subheader("Paper Trading")
    st.sidebar.write(f"Bankroll: {trader.bankroll:.2f}")
    st.sidebar.write("Ledger")
    st.sidebar.table(trader.ledger)
else:
    st.write(f"This is the {page} page (demo).")
