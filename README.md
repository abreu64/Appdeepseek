# Aplicativo de Análise de Dados - Versão Atualizada

## 📋 Descrição

Este aplicativo Streamlit foi modificado para incluir funcionalidades avançadas de upload de CSV, seleção de colunas e processamento dinâmico de dados. Agora você pode analisar qualquer conjunto de dados CSV de forma interativa.

## 🚀 Novas Funcionalidades

### 1. Upload de Arquivo CSV
- Interface intuitiva para upload de arquivos CSV
- Suporte a arquivos com separador ";" (ponto e vírgula)
- Preview automático dos dados carregados

### 2. Seleção de Colunas
- Visualização das primeiras 5 linhas do arquivo
- Seleção múltipla de colunas para análise
- Interface visual com tags removíveis

### 3. Processamento de Dados
- Botão "Processar Dados" para carregar os dados selecionados
- Cálculo automático de proporções (quando aplicável)
- Feedback visual do status do processamento

### 4. Análises Flexíveis
- Gráficos adaptativos baseados nas colunas disponíveis
- Análise de correlação para múltiplas variáveis
- Estatísticas descritivas dinâmicas

## 📁 Arquivos Modificados

### `app.py` (Principal)
- Adicionada interface de upload de CSV
- Implementada seleção de colunas
- Criado sistema de processamento de dados
- Melhorada a experiência do usuário com feedback visual

### `03_📊_analisedetalhada.py`
- Tornado flexível para qualquer tipo de coluna numérica
- Adicionada seleção dinâmica de colunas para análise
- Incluída matriz de correlação
- Implementados gráficos de dispersão configuráveis

### `04_🏆_maioresvalores.py`
- Adaptado para trabalhar com qualquer coluna numérica
- Seleção dinâmica de colunas categóricas
- Múltiplos tipos de visualização (barras, pizza, horizontal)
- Estatísticas descritivas automáticas

## 🛠️ Instalação e Uso

### Pré-requisitos
```bash
pip install streamlit streamlit-aggrid plotly pandas
```

### Executando o Aplicativo
```bash
streamlit run app.py
```

### Como Usar

1. **Upload do Arquivo**
   - Clique em "Browse files" na barra lateral
   - Selecione seu arquivo CSV (separador ";")
   - Visualize o preview dos dados

2. **Seleção de Colunas**
   - Escolha quais colunas deseja analisar
   - Use as tags para remover colunas indesejadas
   - Mantenha pelo menos uma coluna selecionada

3. **Processamento**
   - Clique em "🚀 Processar Dados"
   - Aguarde a confirmação de sucesso
   - Visualize as métricas dos dados carregados

4. **Análise**
   - Use as páginas do menu lateral:
     - 🗒️ **Listagem**: Visualização tabular dos dados
     - 🔭 **Resumo**: Estatísticas descritivas
     - 📊 **Análise Detalhada**: Histogramas, boxplots e correlações
     - 🏆 **Maiores Valores**: Rankings e visualizações dos top valores

## 📊 Formato dos Dados

### Estrutura Recomendada
- **Separador**: Ponto e vírgula (;)
- **Primeira linha**: Nomes das colunas
- **Dados numéricos**: Para análises estatísticas
- **Dados categóricos**: Para agrupamentos e rótulos

### Exemplo de CSV
```csv
MUNICIPIO;VALOREMPENHO;PIB;POPULACAO
São Paulo;1500000;800000000;12000000
Rio de Janeiro;1200000;600000000;6500000
Belo Horizonte;800000;300000000;2500000
```

## 🔧 Configurações

### Configurações Globais
- **Número de registros**: Controla quantos dados são exibidos nas análises
- **Tema**: Configurado via `config.toml` (tema escuro por padrão)

### Personalização
- Modifique `config.toml` para alterar cores e tema
- Ajuste `requirements.txt` se precisar de bibliotecas adicionais

## 🐛 Solução de Problemas

### Erro de Upload
- Verifique se o arquivo é CSV
- Confirme se o separador é ";" (ponto e vírgula)
- Certifique-se de que a primeira linha contém os nomes das colunas

### Gráficos Não Aparecem
- Verifique se selecionou colunas numéricas
- Confirme se clicou em "Processar Dados"
- Recarregue a página se necessário

### Performance
- Para arquivos grandes (>10MB), considere filtrar as colunas
- Use o controle de "número de registros" para limitar a visualização

## 📝 Notas Técnicas

- O aplicativo mantém compatibilidade com dados originais (dados.csv)
- Cálculos de proporção são aplicados automaticamente quando as colunas VALOREMPENHO e PIB estão presentes
- Todos os gráficos são interativos usando Plotly
- A interface é responsiva e funciona em diferentes tamanhos de tela

## 🎯 Melhorias Futuras

- Suporte a outros formatos de arquivo (Excel, JSON)
- Filtros avançados de dados
- Exportação de gráficos
- Análises estatísticas mais avançadas
- Cache de dados para melhor performance

