import streamlit as st
import pandas as pd

# データの準備
if 'players' not in st.session_state:
    st.session_state.players = [
        {"打順": 1, "位置": "投手", "氏名": "はやさかひろや", "背": 1},
        {"打順": 2, "位置": "捕手", "氏名": "さとうたける", "背": 2},
        {"打順": 3, "位置": "一塁", "氏名": "たかはしはじめ", "背": 3},
        {"打順": 4, "位置": "三塁", "氏名": "たなかりん", "背": 5},
        {"打順": 5, "位置": "遊撃", "氏名": "おいかわさとし", "背": 6},
        {"打順": 6, "位置": "二塁", "氏名": "きくちてつや", "背": 4},
        {"打順": 7, "位置": "右翼", "氏名": "はやしたくや", "背": 9},
        {"打順": 8, "位置": "左翼", "氏名": "いいだしんじ", "背": 7},
        {"打順": 9, "位置": "中堅", "氏名": "はやかわかい", "背": 8},
    ]
    st.session_state.bench = ["かわかみじょう(10)", "かがみやはと(11)", "やないじゅん(12)"]
    st.session_state.history = []

# 画面切り替え
mode = st.sidebar.radio("メニュー", ["フィールド表示", "A4履歴資料"])

if mode == "フィールド表示":
    st.title("⚾ 現布陣")
    
    # ダイヤモンド配置（簡易版）
    def p(n): return next(x for x in st.session_state.players if x["打順"]==n)["氏名"]
    
    c1, c2, c3 = st.columns(3)
    with c2: st.metric("中堅", p(9))
    
    c1, c2, c3 = st.columns(3)
    with c1: st.metric("遊撃", p(5))
    with c2: st.info(f"投手: {p(1)}")
    with c3: st.metric("二塁", p(6))
    
    c1, c2, c3 = st.columns(3)
    with c1: st.metric("三塁", p(4))
    with c2: st.metric("捕手", p(2))
    with c3: st.metric("一塁", p(3))

    st.divider()
    # 交代操作
    out_p = st.selectbox("退く選手", [x["氏名"] for x in st.session_state.players])
    in_p = st.selectbox("代わる選手", st.session_state.bench)
    if st.button("交代を記録"):
        st.session_state.history.append(f"交代: {out_p} ➔ {in_p}")
        for x in st.session_state.players:
            if x["氏名"] == out_p: x["氏名"] = in_p
        st.success("記録しました！")

else:
    st.title("📋 A4履歴資料")
    st.table(pd.DataFrame(st.session_state.players))
    st.subheader("交代履歴")
    for h in st.session_state.history: st.write(f"・{h}")
