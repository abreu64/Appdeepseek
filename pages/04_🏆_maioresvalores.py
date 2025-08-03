import streamlit as st
import plotly.express as px
import pandas as pd

st.header("Maiores Valores")

if 'dados' not in st.session_state:
    st.error("Os dados não foram carregados")
else:
    top_n = st.session_state.get('top_n', 10)
    dados = st.session_state['dados']
    
    # Identifica colunas numéricas e categóricas
    numeric_columns = dados.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_columns = dados.select_dtypes(include=['object', 'string']).columns.tolist()
    
    if not numeric_columns:
        st.warning("Nenhuma coluna numérica encontrada nos dados para análise.")
    else:
        st.subheader("Configuração da Análise")
        
        # Seleção de colunas para análise
        col1, col2 = st.columns(2)
        
        with col1:
            selected_numeric = st.selectbox(
                "Selecione a coluna numérica para análise:",
                options=numeric_columns,
                help="Coluna que será usada para identificar os maiores valores"
            )
        
        with col2:
            if categorical_columns:
                selected_categorical = st.selectbox(
                    "Selecione a coluna categórica (opcional):",
                    options=['Nenhuma'] + categorical_columns,
                    help="Coluna que será usada como rótulo nos gráficos"
                )
            else:
                selected_categorical = 'Nenhuma'
                st.info("Nenhuma coluna categórica disponível")
        
        # Verificação das colunas selecionadas
        if selected_numeric not in dados.columns:
            st.error(f"A coluna numérica selecionada '{selected_numeric}' não existe nos dados")
        elif selected_categorical != 'Nenhuma' and selected_categorical not in dados.columns:
            st.error(f"A coluna categórica selecionada '{selected_categorical}' não existe nos dados")
        else:
            # Filtra os maiores valores
            if selected_categorical != 'Nenhuma':
                top_data = dados.nlargest(top_n, selected_numeric)
                
                # Layout com 3 colunas para diferentes tipos de gráfico
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    # Gráfico de barras
                    fig1 = px.bar(top_data, 
                                  x=selected_categorical, 
                                  y=selected_numeric,
                                  title=f'Top {top_n} - {selected_numeric}')
                    fig1.update_xaxis(tickangle=45)
                    st.plotly_chart(fig1, use_container_width=True)
                
                with col2:
                    # Gráfico de pizza
                    fig2 = px.pie(top_data, 
                                  values=selected_numeric, 
                                  names=selected_categorical,
                                  title=f'Distribuição - {selected_numeric}')
                    st.plotly_chart(fig2, use_container_width=True)
                
                with col3:
                    # Gráfico de barras horizontais
                    fig3 = px.bar(top_data, 
                                  x=selected_numeric, 
                                  y=selected_categorical,
                                  orientation='h',
                                  title=f'Ranking - {selected_numeric}')
                    st.plotly_chart(fig3, use_container_width=True)
                
            else:
                # Se não há coluna categórica, usa índice
                top_data = dados.nlargest(top_n, selected_numeric).reset_index()
                
                col1, col2 = st.columns(2)
                
                with col1:
                    # Gráfico de barras usando índice
                    fig1 = px.bar(top_data, 
                                  x='index', 
                                  y=selected_numeric,
                                  title=f'Top {top_n} - {selected_numeric}')
                    st.plotly_chart(fig1, use_container_width=True)
                
                with col2:
                    # Gráfico de linha
                    fig2 = px.line(top_data, 
                                   x='index', 
                                   y=selected_numeric,
                                   title=f'Tendência - {selected_numeric}')
                    st.plotly_chart(fig2, use_container_width=True)
            
            # Tabela com os maiores valores
            st.subheader(f"Tabela dos {top_n} Maiores Valores")
            st.dataframe(top_data, use_container_width=True)
            
            # Estatísticas descritivas
            st.subheader("Estatísticas Descritivas")
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Valor Máximo", f"{dados[selected_numeric].max():.2f}")
            with col2:
                st.metric("Valor Mínimo", f"{dados[selected_numeric].min():.2f}")
            with col3:
                st.metric("Média", f"{dados[selected_numeric].mean():.2f}")
            with col4:
                st.metric("Mediana", f"{dados[selected_numeric].median():.2f}")
        
            # Análise adicional se existir a coluna PROPORCAO (compatibilidade com dados originais)
            if 'PROPORCAO' in dados.columns and 'PROPORCAO' != selected_numeric:
                st.subheader("Análise de Proporção (Dados Originais)")
                
                prop_data = dados.nlargest(top_n, 'PROPORCAO')
                
                if selected_categorical != 'Nenhuma' and selected_categorical in prop_data.columns:
                    fig_prop = px.bar(prop_data, 
                                      x=selected_categorical, 
                                      y='PROPORCAO',
                                      title=f'Maiores Proporções - Top {top_n}')
                    fig_prop.update_xaxis(tickangle=45)
                    st.plotly_chart(fig_prop, use_container_width=True)