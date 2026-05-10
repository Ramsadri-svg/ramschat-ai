import streamlit as st
from openai import OpenAI


# CONEXÃO COM A IA (GROQ)
modelo_ia = OpenAI(
    api_key="SUA_API_AQUI",
    base_url="https://api.groq.com/openai/v1"
)


# TÍTULO DO APP
st.write("## 🤖 Ramschat IA")

st.write("Chatbot com IA generativa utilizando Streamlit e Groq API.")


# MEMÓRIA DAS MENSAGENS
if "lista_mensagens" not in st.session_state:
    st.session_state["lista_mensagens"] = []


# CAMPO DE TEXTO
texto_usuario = st.chat_input("Digite sua mensagem aqui")


# MOSTRAR HISTÓRICO DAS MENSAGENS
for mensagem in st.session_state["lista_mensagens"]:

    role = mensagem["role"]
    content = mensagem["content"]

    if role == "assistant":

        st.chat_message(
            "assistant",
            avatar="🤖"
        ).write(content)

    else:

        st.chat_message(
            "user",
            avatar="👩"
        ).write(content)


# QUANDO O USUÁRIO ENVIAR MENSAGEM
if texto_usuario:

    # MOSTRA MENSAGEM DO USUÁRIO
    st.chat_message(
        "user",
        avatar="👩"
    ).write(texto_usuario)

    mensagem_usuario = {
        "role": "user",
        "content": texto_usuario
    }

    st.session_state["lista_mensagens"].append(mensagem_usuario)

    # RESPOSTA DA IA
    try:

        resposta_ia = modelo_ia.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state["lista_mensagens"]
        )

        texto_resposta_ia = resposta_ia.choices[0].message.content

        # MOSTRA RESPOSTA DA IA
        st.chat_message(
            "assistant",
            avatar="🤖"
        ).write(texto_resposta_ia)

        mensagem_ia = {
            "role": "assistant",
            "content": texto_resposta_ia
        }

        st.session_state["lista_mensagens"].append(mensagem_ia)

    # TRATAMENTO DE ERRO
    except Exception as erro:

        st.error(f"Erro: {erro}")
