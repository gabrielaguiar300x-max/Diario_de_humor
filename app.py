import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import re

# Título e subtítulo em Html

st.markdown("<h1 style='text-align:center; color:#7E57C2;'>𓆩♡𓆪 Sistema de Saúde Emocional "
"</h1>", unsafe_allow_html=True)
st.markdown("<hr style='border: 2px solid #7E57C2; border-radius: 5px;'>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:20px; color:#E0E0E0;'>𝑨𝒄𝒐𝒎𝒑𝒂𝒏𝒉𝒆 𝒔𝒆𝒖 𝒉𝒖𝒎𝒐𝒓, 𝒄𝒖𝒊𝒅𝒆 𝒅𝒂 𝒔𝒖𝒂 𝒎𝒆𝒏𝒕𝒆 𝒆 𝒆𝒗𝒐𝒍𝒖𝒂 𝒕𝒐𝒅𝒐𝒔 𝒐𝒔 𝒅𝒊𝒂𝒔 .</p>", unsafe_allow_html=True)


# Banco de dados simples (salvo na sessão).

# Caso não haja a chave "registros" no st.session_state cria uma chave "registros" como uma lista.
if "registros" not in st.session_state:
    st.session_state.registros = []

# Salva o espaço para o nome do usuário no st.session_state.
if "usuario_nome" not in st.session_state:
    st.session_state.usuario_nome = None

# Caso haja um nome na chave usuario_nome, exibe a mensagem.
if st.session_state.usuario_nome:
    st.info("Use o menu lateral para navegar.")



# Menu lateral:

# Caso não haja um valor para a chave "usuario_nome" define a pagina como "Cadastro" e exibe a mensagem sobre o menu.
if st.session_state.usuario_nome is None:
    pagina = "Cadastro"
    st.sidebar.warning("Faça o cadastro para liberar o menu.")

# Caso contrário, atribui a página o valor da barra lateral e das opções de páginas.
else:
    pagina = st.sidebar.selectbox(
        "Navegar",
        ["Cadastro", "Registro", "Listagem", "Cálculos", "Gráfico", "Sobre"],
        key="menu_principal"
    )

# Função para cadastrar:
def cadastro_usuario():
    st.title("Cadastro")

    if st.session_state.usuario_nome:
        st.success(f"Você está cadastrado(a) como: **{st.session_state.usuario_nome}**.")
        st.info("Para alterar o nome, você deve limpar o cache do navegador ou reiniciar a sessão.")
        return

    nome = st.text_input(label= "Faça o seu cadastro:",
                 placeholder= "Somente letras, espaços e acentos",
                 max_chars=200)
    
    email = st.text_input(label= "Insira o seu e-mail",
                          placeholder= "exemplo@dominio.com")
    
    senha = st.text_input(label= "Insira a sua senha",
                          placeholder= "",
                          type= "password")
    
    senha2 = st.text_input(label= "Confirme a sua senha",
                           placeholder= "",
                           type= "password")
    

    if st.button("Cadastrar"):
        crctaceitos = r"^[a-zA-Z\sáéíóúÁÉÍÓÚãõçÇâêîôûÂÊÎÔÛ]*$"
        padrao_email = r"^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,20}$"

        if not nome.strip():
            st.error("Por favor, insira um nome para cadastrar.")
        elif not re.match(crctaceitos, nome):
            st.error("Nome inválido. Por favor, tente novamente.")
        elif not email.strip():
            st.error("Por favor, insira um e-mail para cadastrar.")
        elif not re.match(padrao_email, email):
            st.error("E-mail inválido. Por favor, siga o padrão exemplo@dominio.com")
        elif not senha.strip():
            st.error("Por favor insira uma senha para cadastrar.")
        elif not senha2.strip():
            st.error("Por favor confirme a sua senha.")
        elif not senha2 == senha:
            st.error("A senha não é igual a senha anterior.")
        else:
            st.session_state.usuario_nome = nome.strip()
            st.session_state.usuario_email = email.strip()
            st.session_state.usuario_senha = senha

            st.rerun()

    if st.session_state.usuario_nome:
        st.info("Use o menu lateral para navegar.")

# Função para registrar

def cadastrar_registro():
    st.subheader("Registrar humor do dia")

    if "registros" not in st.session_state:
        st.session_state.registros = []

    data = st.date_input(
        "Data do registro",
        value=datetime.today().date(),
        format="DD/MM/YYYY"
    )

    humor = st.selectbox("Humor do dia", ["Feliz", "Neutro", "Triste"])
    nota = st.text_area("Observações (opcional)")

    if st.button("Salvar registro"):
       
        novo_registro = {
            "data": data.isoformat(),   
            "humor": humor,
            "nota": nota.strip()
        }

        st.session_state.registros.append(novo_registro)
        st.success("Registro salvo com sucesso!")



# Listagem

def listar_registros():
    st.subheader("Lista de registros")

    if len(st.session_state.registros) == 0:
        st.info("Nenhum registro encontrado.")
        return

    df = pd.DataFrame(st.session_state.registros)
    st.dataframe(df)


# Cálculos

def calcular():
    st.subheader("Cálculos de humor")

    if len(st.session_state.registros) == 0:
        st.info("Nenhum registro disponível.")
        return

    df = pd.DataFrame(st.session_state.registros)

    contagem = df["humor"].value_counts()

    st.write("### Contagem de dias por humor:")
    st.write(contagem)

# Gráfico

def grafico():
    st.subheader("Gráfico Temporal do Humor")

    if len(st.session_state.registros) == 0:
        st.info("Nenhum registro disponível para gerar o gráfico.")
        return
    
    humor_map = {"Feliz": 3, "Neutro": 2, "Triste": 1}

    df = pd.DataFrame(st.session_state.registros)
    
    df["data"] = pd.to_datetime(df["data"])
    df = df.sort_values(by="data")
    
    df = df.drop_duplicates(subset=["data"], keep="last")
    
    df["valor_humor"] = df["humor"].map(humor_map)

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(df["data"], df["valor_humor"], marker='o', linestyle='-', color='k')

    ax.set_yticks(list(humor_map.values()))
    ax.set_yticklabels(list(humor_map.keys()))
    
    for i, row in df.iterrows():
        ax.annotate(row['humor'], (row['data'], row['valor_humor']), 
                    textcoords="offset points", xytext=(0,10), ha='center', fontsize=9)

    
    ax.set_xticks(df["data"].dt.to_pydatetime()) 
    
    from matplotlib.dates import DateFormatter
    date_form = DateFormatter("%d/%m/%Y")
    ax.xaxis.set_major_formatter(date_form)
    
    ax.set_title("Variação do Humor ao Longo do Tempo", fontsize=16)
    ax.set_xlabel("Data do Registro")
    ax.set_ylabel("Nível de Humor")
    
    fig.autofmt_xdate(rotation=45) 
    
    ax.grid(True, linestyle='--', alpha=0.6)

    st.pyplot(fig)

# Sobre

def sobre():
    st.subheader("Sobre o Sistema")

    st.write("""
   **Sistema de Saúde Emocional**
    
Funções disponíveis:  
• Cadastro de humor diário  
• Listagem dos registros  
• Contagem de humores  
• Gráfico temporal 

🌿 Sobre o Sistema de Saúde Emocional

O Sistema de Saúde Emocional foi desenvolvido com o propósito de ajudar você a observar, compreender e acompanhar o seu estado emocional ao longo dos dias. Cuidar da mente é tão importante quanto cuidar do corpo, e registrar como nos sentimos pode ser um passo valioso para o autoconhecimento.

Este aplicativo permite que você:

✨ Registre diariamente seu humor
Escolha como está se sentindo no dia (Feliz, Neutro ou Triste) e adicione observações pessoais, criando uma linha do tempo emocional.

📄 Visualize todos os seus registros
Acompanhe suas anotações de forma organizada em uma tabela clara e fácil de consultar.

📊 Veja estatísticas do seu humor
A aplicação conta automaticamente quantos dias você esteve Feliz, Neutro ou Triste, ajudando a identificar padrões emocionais.

📈 Confira a evolução em gráficos
Um gráfico simples e intuitivo mostra como seu humor tem variado com o passar do tempo, facilitando reflexões e permitindo perceber sua evolução emocional.

O objetivo é tornar o cuidado mental mais acessível, leve e visual. Cada registro é um passo na construção de autoconhecimento e bem-estar.
Cuide de você com carinho. 🌸

Feito por:
Guilherme Carvalho de Vasconcelos,
Isaque Levi Araujo Souza,
Gabriel Aguiar Ponte.
    """)


# Rotas das páginas

if pagina == "Registro":
    cadastrar_registro()

elif pagina == "Cadastro":
    cadastro_usuario()

elif pagina == "Listagem":
    listar_registros()

elif pagina == "Cálculos":
    calcular()

elif pagina == "Gráfico":
    grafico()

elif pagina == "Sobre":
    sobre()