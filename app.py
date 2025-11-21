from dotenv import load_dotenv
import streamlit as st

load_dotenv()

st.title("Simple Marketing アドバイスLLMアプリ")

st.write("##### LLM回答")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことでLLMが回答します。")

selected_item = st.radio(
    "専門家を選択してください。",
    ["デジタルマーケッター", "広報マン"]
)

st.divider()

input_message = st.text_input(label="マーケティングについて質問をテキストで入力してください。")

if selected_item == "デジタルマーケッター":
    st.write("デジタルマーケッターとして回答します。")
elif selected_item == "広報マン":
    st.write("広報マンとして回答します。")

if st.button("実行"):
    if input_message:
        from langchain_openai import ChatOpenAI
        from langchain_core.messages import HumanMessage, SystemMessage

        # システムメッセージを選択された専門家に応じて設定
        if selected_item == "デジタルマーケッター":
            system_message = "あなたは優秀なデジタルマーケッターです。デジタルマーケティングの専門知識を活かして回答してください。"
        elif selected_item == "広報マン":
            system_message = "あなたは優秀な広報マンです。広報の専門知識を活かして回答してください。"
        # else:
        #     system_message = "あなたは親切なアシスタントです。"

        messages = [
            SystemMessage(content=system_message),
            HumanMessage(content=input_message),
        ]

        # ChatOpenAIを使用してメッセージベースの対話を処理
        chat = ChatOpenAI(temperature=0.7)
        response = chat.invoke(messages)
        
        st.write("### 回答")
        st.write(response.content)
    else:
        st.warning("質問を入力してください。")  