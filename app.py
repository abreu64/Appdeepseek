
import streamlit as st
import pandas as pd
import io

st.set_page_config(page_title="Análise Exploratória")
st.title("Bem-vindo à Análise Exploratória de Dados")

def process_uploaded_data(uploaded_file, selected_columns):
    """Processa os dados do arquivo CSV carregado com tratamento robusto de erros"""
    try:
        # Verifica se o arquivo foi realmente carregado
        if uploaded_file is None:
            st.error("Nenhum arquivo foi carregado")
            return None
            
        # Lê o arquivo CSV
        try:
            dados = pd.read_csv(uploaded_file, sep=";")
        except pd.errors.EmptyDataError:
            st.error("O arquivo está vazio ou não contém dados válidos.")
            return None
        except pd.errors.ParserError:
            st.error("Erro ao analisar o arquivo CSV. Verifique o separador e formato.")
            return None
            
        # Verifica se há dados
        if dados.empty:
            st.error("O arquivo não contém dados ou está formatado incorretamente.")
            return None
            
        # Verifica se as colunas selecionadas existem
        if not selected_columns:
            st.error("Nenhuma coluna foi selecionada para análise.")
            return None
            
        missing_cols = [col for col in selected_columns if col not in dados.columns]
        if missing_cols:
            st.error(f"Colunas não encontradas no arquivo: {', '.join(missing_cols)}")
            return None
            
        # Filtra apenas as colunas selecionadas
        try:
            dados = dados[selected_columns]
        except KeyError as e:
            st.error(f"Erro ao filtrar colunas: {str(e)}")
            return None
            
        # Adiciona cálculos automáticos se as colunas necessárias estiverem presentes
        if all(col in dados.columns for col in ['VALOREMPENHO', 'PIB']):
            try:
                # Verifica se os valores são numéricos antes de calcular
                if pd.api.types.is_numeric_dtype(dados['VALOREMPENHO']) and pd.api.types.is_numeric_dtype(dados['PIB']):
                    # Evita divisão por zero
                    dados['PROPORCAO'] = dados['VALOREMPENHO'] / dados['PIB'].replace(0, pd.NA)
                else:
                    st.warning("Colunas VALOREMPENHO e/ou PIB contêm valores não numéricos. Cálculo de proporção ignorado.")
            except Exception as e:
                st.warning(f"Não foi possível calcular a proporção: {str(e)}")
        
        return dados
        
    except Exception as e:
        st.error(f"Erro inesperado ao processar o arquivo: {str(e)}")
        return None

# Interface para upload de arquivo
st.sidebar.header("📁 Upload de Dados")
uploaded_file = st.sidebar.file_uploader(
    "Escolha um arquivo CSV", 
    type=['csv'],
    help="Faça upload de um arquivo CSV com dados para análise (separador: ponto e vírgula)"
)

# Inicialização dos dados
dados = None

if uploaded_file is not None:
    # Lê o arquivo para mostrar preview das colunas
    try:
        # Reset o ponteiro do arquivo para leitura completa
        uploaded_file.seek(0)
        preview_data = pd.read_csv(uploaded_file, sep=";", nrows=5)
        
        st.sidebar.subheader("📋 Seleção de Colunas")
        st.sidebar.write("Preview das primeiras 5 linhas:")
        st.sidebar.dataframe(preview_data)
        
        # Seleção de colunas
        all_columns = preview_data.columns.tolist()
        selected_columns = st.sidebar.multiselect(
            "Selecione as colunas para análise:",
            options=all_columns,
            default=all_columns,
            help="Escolha quais colunas você deseja incluir na análise"
        )
        
        # Botão para processar dados
        if st.sidebar.button("🚀 Processar Dados", type="primary"):
            if not selected_columns:
                st.sidebar.error("❌ Por favor, selecione pelo menos uma coluna.")
            else:
                # Reset o ponteiro do arquivo novamente para processamento completo
                uploaded_file.seek(0)
                dados = process_uploaded_data(uploaded_file, selected_columns)
                if dados is not None:
                    st.session_state['dados'] = dados
                    st.sidebar.success(f"✅ Dados processados com sucesso! {len(dados)} linhas carregadas.")
                    st.session_state['top_n'] = min(10, len(dados))  # Valor padrão para top_n
                
    except Exception as e:
        st.sidebar.error(f"❌ Erro ao ler o arquivo: {str(e)}")

# Se os dados estão no session_state, exibe as configurações globais e informações
if 'dados' in st.session_state and st.session_state['dados'] is not None:
    dados = st.session_state['dados']
    
    # Configurações globais
    with st.sidebar:
        st.header("⚙️ Configurações Globais")
        default_top_n = st.session_state.get('top_n', min(10, len(dados)))
        
        top_n = st.number_input(
            "Número de registros para exibir:",
            min_value=1, 
            max_value=len(dados),
            value=default_top_n,
            help="Define quantos registros serão mostrados nas análises"
        )
        st.session_state['top_n'] = top_n
        
        # Informações sobre os dados carregados
        st.subheader("📈 Informações dos Dados")
        st.write(f"**Total de linhas:** {len(dados)}")
        st.write(f"**Total de colunas:** {len(dados.columns)}")
        st.write("**Colunas disponíveis:**")
        for col in dados.columns:
            st.write(f"• {col}")

    st.success("✅ Dados carregados com sucesso!")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total de Registros", len(dados))
    with col2:
        st.metric("Total de Colunas", len(dados.columns))
    with col3:
        st.metric("Registros para Análise", st.session_state.get('top_n', 10))
    
    st.subheader("📋 Preview dos Dados")
    st.dataframe(dados.head(10), use_container_width=True)
    
else:
    st.info("👆 Faça upload de um arquivo CSV na barra lateral para começar a análise.")
    st.markdown("""
    ### 📝 Como usar:
    1. **Upload**: Clique em "Browse files" na barra lateral e selecione seu arquivo CSV
    2. **Preview**: Visualize as primeiras linhas dos seus dados
    3. **Seleção**: Escolha quais colunas deseja analisar
    4. **Processamento**: Clique em "Processar Dados" para carregar os dados
    5. **Análise**: Use as páginas do menu lateral para explorar seus dados
    
    ### 📋 Requisitos do arquivo:
    - Formato CSV com separador ";" (ponto e vírgula)
    - Primeira linha deve conter os nomes das colunas
    - Dados numéricos para análises estatísticas
    - Tamanho máximo recomendado: 100MB
    """)


