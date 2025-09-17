import streamlit as st
import MetaTrader5 as mt5
import pandas as pd
import time

# --- MT5接続情報 ---
MT5_LOGIN = 75346258
MT5_PASSWORD = 'Sumisaki10-'
MT5_SERVER = 'XMTrading-MT5 3'

# Streamlitアプリのタイトル
st.title('MT5 取引シグナル ダッシュボード')

# --- MT5への接続 ---
if not mt5.initialize(login=MT5_LOGIN, password=MT5_PASSWORD, server=MT5_SERVER):
    st.error("MT5への接続に失敗しました。")
else:
    st.success("MT5に接続しました。")

    # 最新のポジション情報を表示するプレースホルダー
    placeholder = st.empty()

    while True:
        positions = mt5.positions_get()
        if positions is None or len(positions) == 0:
            with placeholder.container():
                st.info("現在、アクティブなポジションはありません。")
        else:
            # ポジション情報をPandasのDataFrameに変換
            df = pd.DataFrame(list(positions), columns=positions[0]._asdict().keys())
            
            # 表示するカラムを絞り込む
            df_display = df[['ticket', 'symbol', 'type', 'price_open', 'sl', 'tp', 'profit']]
            
            with placeholder.container():
                st.subheader("現在のポジション")
                st.dataframe(df_display) # DataFrameをテーブルとして表示

                # 最新のポジション（一番最後のポジション）を取得
                latest_pos = positions[-1]

                # メッセージを作成
                order_type = "BUY" if latest_pos.type == mt5.ORDER_TYPE_BUY else "SELL"
                message = (
                    f"【新規シグナル配信】\n"
                    f"通貨ペア: {latest_pos.symbol}\n"
                    f"種別: {order_type}\n"
                    f"エントリー価格: {latest_pos.price_open}\n"
                    f"損切り(SL): {latest_pos.sl}\n"
                    f"利食い(TP): {latest_pos.tp}"
                )
                
                st.subheader("コピー用のメッセージ")
                # テキストエリアにメッセージを表示（手動でコピーしやすい）
                # ▼▼▼ ここを修正しました ▼▼▼
                st.text_area(
                "以下のメッセージをコピーしてTelegramに貼り付けてください:",
                message,
                height=180,
                key=f"msg_{latest_pos.ticket}_{int(time.time())}"  # 時間も加えてユニーク化
                )


        # 10秒ごとに情報を更新
        time.sleep(10)