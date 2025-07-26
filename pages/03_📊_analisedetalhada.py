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
            max_selections=4
        )
        
        if selected_columns:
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
                    # Histograma
                    fig1 = px.histogram(dados, x=column, 
                                        title=f'Histograma de {column}')
                    st.plotly_chart(fig1, use_container_width=True)
                    
                    # BoxPlot
                    fig2 = px.box(dados, x=column, 
                                  title=f'BoxPlot de {column}')
                    st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("Por favor, selecione pelo menos uma coluna para análise.")
            
        # Seção adicional para análise de correlação se houver múltiplas colunas numéricas
        if len(numeric_columns) >= 2:
            st.subheader("Análise de Correlação")
            
            # Matriz de correlação
            correlation_matrix = dados[numeric_columns].corr()
            
            fig_corr = px.imshow(correlation_matrix, 
                                text_auto=True, 
                                aspect="auto",
                                title="Matriz de Correlação")
            st.plotly_chart(fig_corr, use_container_width=True)
            
            # Scatter plot para duas variáveis selecionadas
            if len(numeric_columns) >= 2:
                col_x = st.selectbox("Selecione a variável X:", numeric_columns)
                col_y = st.selectbox("Selecione a variável Y:", 
                                   [col for col in numeric_columns if col != col_x])
                
                if col_x and col_y:
                    fig_scatter = px.scatter(dados, x=col_x, y=col_y,
                                           title=f'Relação entre {col_x} e {col_y}')
                    st.plotly_chart(fig_scatter, use_container_width=True)

