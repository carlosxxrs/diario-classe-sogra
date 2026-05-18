import streamlit as st
import pandas as pd

# 1. Configuração da página (modo amplo para melhor visualização da planilha)
st.set_page_config(page_title="Diário de Classe Digital", page_icon="📝", layout="wide")

st.title("Diário de Classe Digital 🎓")
st.write("Insira as notas diretamente na tabela abaixo. Use o teclado para navegar rápido!")

# 2. Informações Gerais da Turma
col_turma1, col_turma2 = st.columns(2)
with col_turma1:
    informar_turma = st.text_input("Digite a Turma:", placeholder="Ex: 5º ANO A").upper()
with col_turma2:
    informar_alunos = st.number_input("Quantidade de alunos na turma:", min_value=1, max_value=50, value=5, step=1)

st.markdown("---")
st.subheader("⌨️ Digitação Rápida de Notas")
st.caption("Dica: Dê dois cliques em uma célula para digitar. Use as setas do teclado ou 'Enter' para mudar de linha.")

# 3. Criando a estrutura da tabela vazia para preenchimento rápido
dados_iniciais = {
    "Nº": list(range(1, informar_alunos + 1)),
    "Aluno": ["" for _ in range(informar_alunos)],
    "Atividade 1": [0.0 for _ in range(informar_alunos)],
    "Atividade 2": [0.0 for _ in range(informar_alunos)],
    "Teste": [0.0 for _ in range(informar_alunos)],
    "Avaliação": [0.0 for _ in range(informar_alunos)],
    "Caderno": [0.0 for _ in range(informar_alunos)],
    "Recup.": [0.0 for _ in range(informar_alunos)]
}

df_entrada = pd.DataFrame(dados_iniciais)

# Interface de digitação configurada para pular de 0.5 em 0.5 nas notas
tabela_editavel = st.data_editor(
    df_entrada,
    hide_index=True,
    use_container_width=True,
    num_rows="fixed",
    column_config={
        "Nº": st.column_config.NumberColumn("Nº", disabled=True, width="small"),
        "Aluno": st.column_config.TextColumn("Nome do Aluno", required=True),
        "Atividade 1": st.column_config.NumberColumn("Atividade 1 (Máx 10)", min_value=0.0, max_value=10.0, step=0.5, format="%.1f"),
        "Atividade 2": st.column_config.NumberColumn("Atividade 2 (Máx 10)", min_value=0.0, max_value=10.0, step=0.5, format="%.1f"),
        "Teste": st.column_config.NumberColumn("Teste (Máx 20)", min_value=0.0, max_value=20.0, step=0.5, format="%.1f"),
        "Avaliação": st.column_config.NumberColumn("Avaliação (Máx 40)", min_value=0.0, max_value=40.0, step=0.5, format="%.1f"),
        "Caderno": st.column_config.NumberColumn("Caderno (Máx 20)", min_value=0.0, max_value=20.0, step=0.5, format="%.1f"),
        "Recup.": st.column_config.NumberColumn("Recup. (Máx 40)", min_value=0.0, max_value=40.0, step=0.5, format="%.1f")
    }
)

# 4. Processamento dos dados ao clicar no botão
if st.button("📊 Calcular e Gerar Planilha Final", type="primary"):
    
    # Listas para coletar as contas de cada linha
    notas_finais = []
    situacoes = []
    nomes_limpos = []
    
    # Processa linha por linha da tabela digitada
    for index, row in tabela_editavel.iterrows():
        # Trata o nome do aluno
        nome_original = str(row["Aluno"]).strip().upper()
        if nome_original == "":
            nomes_limpos.append(f"ALUNO {int(row['Nº'])}")
        else:
            nomes_limpos.append(nome_original)
            
        # Puxa os valores numéricos convertidos
        at1 = float(row["Atividade 1"])
        at2 = float(row["Atividade 2"])
        tst = float(row["Teste"])
        cad = float(row["Caderno"])
        av = float(row["Avaliação"])
        rec = float(row["Recup."])
        
        # Aplica a regra matemática de substituição da Recuperação
        if av >= rec:
            total_score = at1 + at2 + tst + cad + av
        else:
            total_score = at1 + at2 + tst + cad + rec
            
        notas_finais.append(total_score)
        
        # Define a situação do aluno
        if total_score >= 50.0:
            situacoes.append("APROVADO")
        else:
            situacoes.append("REPROVADO")
            
    # Cria o dicionário da tabela final de exibição
    dados_finais = {
        "Nº": list(tabela_editavel["Nº"]),
        "Aluno": nomes_limpos,
        "Atividade 1": list(tabela_editavel["Atividade 1"]),
        "Atividade 2": list(tabela_editavel["Atividade 2"]),
        "Teste": list(tabela_editavel["Teste"]),
        "Avaliação": list(tabela_editavel["Avaliação"]),
        "Caderno": list(tabela_editavel["Caderno"]),
        "Recup.": list(tabela_editavel["Recup."]),
        "NOTA FINAL": notas_finais,
        "SITUAÇÃO": situacoes
    }
    
    df_resultado = pd.DataFrame(dados_finais)
    
    st.markdown("---")
    st.subheader(f"📊 Diário de Classe - Turma: {informar_turma if informar_turma else 'NÃO INFORMADA'}")
    
    # Função para colorir o fundo da célula da situação
    def colorir_situacao(val):
        if val == "APROVADO":
            return "background-color: #d4edda; color: #155724; font-weight: bold;"
        elif val == "REPROVADO":
            return "background-color: #f8d7da; color: #721c24; font-weight: bold;"
        return ""

    # Aplica a estilização de cores e formata a exibição para apenas 1 casa decimal (.1f)
    df_estilizado = df_resultado.style.map(colorir_situacao, subset=["SITUAÇÃO"]).format({
        "Atividade 1": "{:.1f}",
        "Atividade 2": "{:.1f}",
        "Teste": "{:.1f}",
        "Avaliação": "{:.1f}",
        "Caderno": "{:.1f}",
        "Recup.": "{:.1f}",
        "NOTA FINAL": "{:.1f}"
    })
    
    # Mostra a tabela final limpa na tela
    st.dataframe(df_estilizado, hide_index=True, use_container_width=True)
    
    # Prepara o arquivo para exportação para Excel
    @st.cache_data
    def converter_para_excel(df_para_excel):
        return df_para_excel.to_csv(index=False).encode("utf-8-sig")
        
    csv = converter_para_excel(df_resultado)
    st.markdown("<br>", unsafe_allow_html=True)
    st.download_button(
        label="📥 Baixar esta planilha (Formato CSV/Excel)",
        data=csv,
        file_name=f"Notas_Turma_{informar_turma}.csv",
        mime="text/csv"
    )