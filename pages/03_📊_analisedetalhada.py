import streamlit as st
import plotly.express as px
import pandas as pd

st.header("Distribuição dos Dados")

if 'dados' not in st.session_state:
    st.error("Os dados não foram carregados")
else:
    dados = st.session_state['dados']
    
    # Identifica colunas numéricas
    numeric_columns = dados.select_dtypes(include=['int64', 'float64']).columns.tolist()
    
    if not numeric_columns:
        st.warning("Nenhuma coluna numérica encontrada nos dados para análise.")
    else:
        st.subheader("Selecione as colunas para análise:")
        
        # Permite ao usuário selecionar até 4 colunas para análise
        selected_columns = st.multiselect(
            "Escolha as colunas numéricas para visualização (máximo 4):",
            options=numeric_columns,
            default=numeric_columns[:2] if len(numeric_columns) >= 2 else numeric_columns,
            max_selections=4,
            help="Selecione colunas contendo valores numéricos para análise"
        )
        
        # Verificação de colunas selecionadas
        if selected_columns:
            # Verifica se todas as colunas selecionadas são realmente numéricas
            invalid_cols = [col for col in selected_columns if col not in numeric_columns]
            if invalid_cols:
                st.error(f"Erro: As seguintes colunas não são numéricas: {', '.join(invalid_cols)}")
            else:
                # Organiza os gráficos em colunas
                if len(selected_columns) == 1:
                    col1 = st.container()
                    cols = [col1]
                elif len(selected_columns) == 2:
                    col1, col2 = st.columns(2)
                    cols = [col1, col2]
                elif len(selected_columns) == 3:
                    col1, col2 = st.columns(2)
                    col3 = st.container()
                    cols = [col1, col2, col3]
                else:  # 4 colunas
                    col1, col2 = st.columns(2)
                    col3, col4 = st.columns(2)
                    cols = [col1, col2, col3, col4]
                
                # Gera gráficos para cada coluna selecionada
                for i, column in enumerate(selected_columns):
                    with cols[i % len(cols)]:
                        # Verifica se a coluna contém valores válidos
                        if dados[column].isnull().all():
                            st.warning(f"A coluna '{column}' contém apenas valores nulos")
                        else:
                            # Histograma
                            try:
                                fig1 = px.histogram(dados, x=column, 
                                                    title=f'Histograma de {column}',
                                                    nbins=min(50, len(dados[column].unique())))
                                st.plotly_chart(fig1, use_container_width=True)
                            except Exception as e:
                                st.error(f"Erro ao gerar histograma para {column}: {str(e)}")
                            
                            # BoxPlot
                            try:
                                fig2 = px.box(dados, x=column, 
                                              title=f'BoxPlot de {column}')
                                st.plotly_chart(fig2, use_container_width=True)
                            except Exception as e:
                                st.error(f"Erro ao gerar boxplot para {column}: {str(e)}")
        else:
            st.info("Por favor, selecione pelo menos uma coluna para análise.")
            
        # Seção adicional para análise de correlação se houver múltiplas colunas numéricas
        if len(numeric_columns) >= 2:
            st.subheader("Análise de Correlação")
            
            try:
                # Matriz de correlação
                correlation_matrix = dados[numeric_columns].corr(numeric_only=True)
                
                fig_corr = px.imshow(correlation_matrix, 
                                    text_auto=True, 
                                    aspect="auto",
                                    title="Matriz de Correlação",
                                    color_continuous_scale='RdBu',
                                    zmin=-1, zmax=1)
                st.plotly_chart(fig_corr, use_container_width=True)
                
                # Scatter plot para duas variáveis selecionadas
                col_x = st.selectbox("Selecione a variável X:", numeric_columns)
                col_y = st.selectbox("Selecione a variável Y:", 
                                   [col for col in numeric_columns if col != col_x])
                
                if col_x and col_y:
                    try:
                        fig_scatter = px.scatter(dados, x=col_x, y=col_y,
                                               title=f'Relação entre {col_x} e {col_y}',
                                               trendline='ols')
                        st.plotly_chart(fig_scatter, use_container_width=True)
                    except Exception as e:
                        st.error(f"Erro ao gerar gráfico de dispersão: {str(e)}")
                        
            except Exception as e:
                st.error(f"Erro na análise de correlação: {str(e)}")