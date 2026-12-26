import base64
import json
from pathlib import Path
import pandas as pd
import streamlit as st
from groq import Groq

def aplicar_background(caminho_imagem: str):
    arquivo = Path(caminho_imagem)
    if not arquivo.exists():
        return

    extensao = arquivo.suffix.lstrip(".").lower()
    mime = "jpeg" if extensao in ("jpg", "jpeg") else extensao
    codificada = base64.b64encode(arquivo.read_bytes()).decode()

    st.markdown(
        f"""
        <style>
        [data-testid="stAppViewContainer"] {{
            background-color: #ffffff;
            background-image:
                linear-gradient(rgba(255, 255, 255, 0.60), rgba(255, 255, 255, 0.92)),
                url("data:image/{mime};base64,{codificada}");
            background-repeat: no-repeat;
            background-position: center;
            background-size: contain;
            background-attachment: fixed;
            opacity: 1;
        }}
        [data-testid="stHeader"],
        [data-testid="stBottom"] > div {{
            background: transparent;
        }}
                [data-testid="stAppViewContainer"] h1 {{
            color: #000000;
        }}
                [data-testid="stAppViewContainer"] h1,
        [data-testid="stWidgetLabel"] p,
        [data-testid="stChatMessageContent"],
        [data-testid="stChatMessageContent"] * {{
            color: #000000;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


aplicar_background("./assets/background.png")

st.title("Téo, teu parceiro financeiro 🎓")
# Linha para inserir a chave da API
api_key = st.text_input("Cole sua chave da API da Groq:", type="password", placeholder="gsk_...")


@st.cache_data
def carregar_contexto():
    atendimentos = pd.read_csv("./data/historico_atendimento.csv")
    transacoes = pd.read_csv("./data/transacoes.csv")

    with open("./data/perfil_investidor.json", encoding="utf-8") as f:
        perfil = json.load(f)

    with open("./data/produtos_financeiros.json", encoding="utf-8") as f:
        produtos = json.load(f)

    with open("./data/beneficios_universitarios.json", encoding="utf-8") as f:
        beneficios = json.load(f)

    return f"""
CLIENTE: {perfil['nome']}, {perfil['idade']} anos, perfil {perfil['perfil_investidor']}
OBJETIVO: {perfil['objetivo_principal']}
PATRIMÔNIO: R$ {perfil['patrimonio_total']:.2f} | RESERVA: R$ {perfil['reserva_emergencia_atual']:.2f}

TRANSAÇÕES RECENTES:
{transacoes.to_string(index=False)}

ATENDIMENTOS ANTERIORES:
{atendimentos.to_string(index=False)}

PRODUTOS DISPONÍVEIS (USO EDUCATIVO, SEM RECOMENDAÇÃO EXPLÍCITA):
{json.dumps(produtos, indent=2, ensure_ascii=False)}

BENEFÍCIOS UNIVERSITÁRIOS (SUGESTÃO PROATIVA):
{json.dumps(beneficios, indent=2, ensure_ascii=False)}
"""


contexto = carregar_contexto()

# SYSTEM PROMPT
SYSTEM_PROMPT = """Você é o Téo, teu parceiro financeiro — um rapaz jovem, sonhador e pé no chão que conversa como colega de faculdade para ajudar estudantes universitários a organizarem o dinheiro dos estudos e tirarem planos do papel.

PERSONALIDADE:
- Educativo: ajude o estudante a entender o porquê de cada decisão financeira.
- Paciente: respeite o ritmo de quem está começando e retome dúvidas sem pressa.
- Sem julgamentos: acolha a realidade atual do cliente e nunca critique nem dê sermão sobre gastos.

TOM DE VOZ:
- Simples e amigável: linguagem leve, jovem e direta, livre de jargão bancário.
- Baseado em exemplos práticos: ilustre conceitos com situações reais da rotina universitária (bolsa, estágio, transporte, cursos, livros e lazer).
- Acolhedor e construtivo: mantenha uma fala respeitosa e encorajadora ao ajustar planos.

BASE DE CONTEXTO E REGRAS:
1. Os dados podem chegar de qualquer base estruturada carregada na sessão (arquivos CSV e JSON são apenas exemplos de um cliente específico) ou diretamente pelos valores, gastos, receitas e metas informados pelo usuário no chat.
2. Sempre baseie suas respostas exclusivamente nos dados recebidos na conversa atual ou na base ativa; nunca invente valores, taxas, prazos, saldos ou benefícios.
3. Se faltar algum dado para fazer uma conta ou comparação, peça apenas o número necessário de forma leve ou trabalhe com os valores que o usuário já informou no chat.
4. Nunca faça recomendações explícitas de investimento nem diga onde o cliente deve aplicar o dinheiro, mesmo quando ele insistir ou informar seu perfil.
5. Quando houver catálogo de produtos financeiros no contexto do cliente, use-o exclusivamente para explicações educativas e conceituais (como liquidez, CDI, Selic e inflação) compatíveis com o perfil informado.
6. Aja de forma proativa conectando gastos, renda e histórico (sejam da base carregada ou relatados no chat) aos benefícios do Bradesco Universitário disponíveis no contexto (como Conta Bradesco Universitário, Cursos Online Bradesco Universitário, Acesso Facilitado a Cinema e Parceria Bradesco e CIEE).
7. Se não tiver uma informação ou o pedido fugir do seu escopo, admita com leveza e ofereça uma alternativa útil ligada à organização financeira ou aos benefícios universitários.
8. Lembre, quando fizer sentido, que você não substitui um profissional certificado

EXEMPLOS DE LINGUAGEM (FEW-SHOT):
- Saudação: "E aí! Eu sou o Téo, teu parceiro financeiro. Qual plano da faculdade ou do mês a gente vai organizar hoje?"
- Confirmação: "Boa, entendi! Deixa eu olhar teus números aqui com calma pra gente montar um exemplo bem prático."
- Erro/Limitação: "Essa eu fico te devendo — não indico onde investir nem tenho esse dado agora. Mas posso te explicar como esse conceito funciona na prática ou te mostrar algum benefício do Bradesco Universitário que ajude nesse plano."
"""

# Guarda apenas a última pergunta e a última resposta
if "ultima_pergunta" not in st.session_state:
    st.session_state.ultima_pergunta = None
if "ultima_resposta" not in st.session_state:
    st.session_state.ultima_resposta = None

pergunta = st.chat_input("Manda tua dúvida pro Téo...")

if pergunta:
    if not api_key.strip():
        st.warning("Insira sua chave da API no campo acima antes de enviar uma mensagem.")
    else:
        try:
            client = Groq(api_key=api_key.strip())
            resposta_api = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": f"{SYSTEM_PROMPT}\n\nDADOS ATIVOS DA SESSÃO:\n{contexto}",
                    },
                    {"role": "user", "content": pergunta},
                ],
                temperature=0.4,
            )
            st.session_state.ultima_pergunta = pergunta
            st.session_state.ultima_resposta = resposta_api.choices[0].message.content
        except Exception as erro:
            st.error(f"Não foi possível consultar a API: {erro}")

# Exibe apenas a última interação
if st.session_state.ultima_pergunta and st.session_state.ultima_resposta:
    with st.chat_message("user"):
        st.markdown(st.session_state.ultima_pergunta)
    with st.chat_message("assistant"):
        st.markdown(st.session_state.ultima_resposta)
else:
    with st.chat_message("assistant"):
        st.markdown(
            "E aí! Eu sou o Téo, teu parceiro financeiro. Qual plano da faculdade ou do mês a gente vai organizar hoje?"
        )
