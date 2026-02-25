import re
from difflib import get_close_matches

class KnowledgeBase:
    def __init__(self):
        self.knowledge = {
            # Python e Pandas
            "pandas": {
                "keywords": ["pandas", "dataframe", "df", "pd", "series"],
                "response": """**Pandas - Análise de Dados com Python**

Pandas é a biblioteca principal para análise de dados em Python.

**Conceitos Básicos:**
- DataFrame: estrutura de dados tabular (como Excel)
- Series: array unidimensional com índices

**Operações Comuns:**

```python
import pandas as pd

# Ler dados
df = pd.read_csv('dados.csv')
df = pd.read_excel('dados.xlsx')

# Ver dados
df.head()      # Primeiras 5 linhas
df.info()      # Informações do dataset
df.describe()  # Estatísticas descritivas

# Filtrar dados
df[df['idade'] > 18]
df[df['cidade'] == 'São Paulo']

# Selecionar colunas
df['nome']
df[['nome', 'idade']]

# Agrupar dados
df.groupby('categoria').sum()
df.groupby('cidade')['vendas'].mean()

# Tratar valores nulos
df.dropna()           # Remover linhas com NaN
df.fillna(0)          # Preencher NaN com 0
df.isnull().sum()     # Contar NaN por coluna
```

**Dicas:**
- Use `.loc[]` para indexação por rótulo
- Use `.iloc[]` para indexação por posição
- `.apply()` para aplicar funções personalizadas"""
            },
            
            "sql": {
                "keywords": ["sql", "banco de dados", "database", "query", "select", "join", "mysql", "postgresql"],
                "response": """**SQL - Structured Query Language**

SQL é a linguagem padrão para gerenciar bancos de dados relacionais.

**Comandos Básicos:**

```sql
-- Selecionar dados
SELECT * FROM clientes;
SELECT nome, email FROM clientes WHERE idade > 18;

-- Ordenar
SELECT * FROM produtos ORDER BY preco DESC;

-- Agrupar e agregar
SELECT categoria, COUNT(*) as total
FROM produtos
GROUP BY categoria;

-- JOIN - Combinar tabelas
SELECT c.nome, p.pedido_id
FROM clientes c
INNER JOIN pedidos p ON c.id = p.cliente_id;

-- LEFT JOIN
SELECT c.nome, p.pedido_id
FROM clientes c
LEFT JOIN pedidos p ON c.id = p.cliente_id;

-- Filtros avançados
SELECT * FROM vendas
WHERE data BETWEEN '2024-01-01' AND '2024-12-31'
AND valor > 1000;
```

**Tipos de JOIN:**
- INNER JOIN: apenas registros que existem em ambas tabelas
- LEFT JOIN: todos da esquerda + matches da direita
- RIGHT JOIN: todos da direita + matches da esquerda
- FULL JOIN: todos de ambas as tabelas"""
            },
            
            "machine learning": {
                "keywords": ["machine learning", "ml", "modelo", "treinamento", "algoritmo", "predição", "classificação", "regressão"],
                "response": """**Machine Learning - Aprendizado de Máquina**

Machine Learning é um subcampo da IA onde máquinas aprendem padrões dos dados.

**Tipos Principais:**

1. **Aprendizado Supervisionado:**
   - Classificação: prever categorias (spam/não-spam)
   - Regressão: prever valores numéricos (preço de casa)

2. **Aprendizado Não-Supervisionado:**
   - Clustering: agrupar dados similares
   - Redução de dimensionalidade

3. **Aprendizado por Reforço:**
   - Agentes aprendem por tentativa e erro

**Exemplo com Scikit-learn:**

```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Preparar dados
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Treinar modelo
modelo = LogisticRegression()
modelo.fit(X_train, y_train)

# Fazer predições
y_pred = modelo.predict(X_test)

# Avaliar
accuracy = accuracy_score(y_test, y_pred)
print(f'Acurácia: {accuracy:.2%}')
```

**Algoritmos Populares:**
- Decision Trees / Random Forest
- SVM (Support Vector Machines)
- KNN (K-Nearest Neighbors)
- Redes Neurais"""
            },
            
            "estatística": {
                "keywords": ["estatística", "média", "mediana", "desvio padrão", "correlação", "distribuição", "probabilidade"],
                "response": """**Estatística para Análise de Dados**

Estatística é fundamental para entender e interpretar dados.

**Medidas de Tendência Central:**
- **Média**: soma / quantidade
- **Mediana**: valor central (50% dos dados)
- **Moda**: valor mais frequente

**Medidas de Dispersão:**
- **Desvio Padrão**: quanto os dados variam
- **Variância**: desvio padrão ao quadrado
- **Quartis**: dividem dados em 4 partes iguais

**Exemplo em Python:**

```python
import numpy as np
import pandas as pd

dados = [10, 20, 30, 40, 50]

# Medidas básicas
media = np.mean(dados)
mediana = np.median(dados)
desvio = np.std(dados)

# Com Pandas
df['coluna'].mean()
df['coluna'].median()
df['coluna'].std()

# Correlação entre variáveis
df.corr()  # Matriz de correlação

# Distribuição
df['coluna'].value_counts()  # Frequência
df['coluna'].hist()          # Histograma
```

**Conceitos Importantes:**
- **Correlação**: relação entre duas variáveis (-1 a 1)
- **p-valor**: significância estatística
- **Distribuição Normal**: curva em forma de sino"""
            },
            
            "visualização": {
                "keywords": ["visualização", "gráfico", "plot", "matplotlib", "seaborn", "plotly", "dashboard"],
                "response": """**Visualização de Dados**

Transformar dados em gráficos facilita a compreensão.

**Bibliotecas Python:**
- **Matplotlib**: biblioteca base
- **Seaborn**: gráficos estatísticos elegantes
- **Plotly**: gráficos interativos

**Tipos de Gráficos:**

```python
import matplotlib.pyplot as plt
import seaborn as sns

# Gráfico de linha
plt.plot(x, y)
plt.title('Vendas ao Longo do Tempo')
plt.xlabel('Mês')
plt.ylabel('Vendas')
plt.show()

# Gráfico de barras
df['categoria'].value_counts().plot(kind='bar')

# Histograma
plt.hist(df['idade'], bins=20)

# Scatter plot (dispersão)
plt.scatter(df['idade'], df['salario'])

# Boxplot
sns.boxplot(data=df, x='categoria', y='valor')

# Heatmap (correlação)
sns.heatmap(df.corr(), annot=True)

# Pairplot (múltiplas variáveis)
sns.pairplot(df)
```

**Boas Práticas:**
- Sempre adicione títulos e labels
- Escolha cores acessíveis
- Não sobrecarregue o gráfico
- Use o tipo certo para cada dado"""
            },
            
            "data warehouse": {
                "keywords": ["data warehouse", "dw", "dwh", "armazém de dados", "datamart", "olap", "etl"],
                "response": """**Data Warehouse - Armazém de Dados**

Data Warehouse é um repositório centralizado de dados integrados de múltiplas fontes.

**Conceitos Principais:**

**1. Arquitetura:**
- **Staging Area**: área temporária para dados brutos
- **Data Warehouse**: dados estruturados e limpos
- **Data Mart**: subconjunto focado em área específica

**2. Modelagem Dimensional:**
- **Tabelas Fato**: métricas numéricas (vendas, quantidade)
- **Tabelas Dimensão**: contexto (tempo, produto, cliente)
- **Schema Estrela**: fatos no centro, dimensões ao redor
- **Schema Floco de Neve**: dimensões normalizadas

**3. ETL (Extract, Transform, Load):**
```
Extração → dados de fontes diversas
Transformação → limpeza e padronização
Carga → inserção no warehouse
```

**Diferenças DW vs Banco Operacional:**

| Data Warehouse | Banco Operacional |
|----------------|-------------------|
| Análise/Relatórios | Transações |
| Leitura intensiva | Escrita/Leitura |
| Dados históricos | Dados atuais |
| Desnormalizado | Normalizado |

**Ferramentas:**
- Snowflake, Redshift, BigQuery
- Informatica, Talend (ETL)
- Power BI, Tableau (BI)"""
            },
            
            "big data": {
                "keywords": ["big data", "spark", "hadoop", "mapreduce", "dados em larga escala"],
                "response": """**Big Data**

Big Data refere-se a conjuntos de dados massivos que requerem ferramentas especializadas.

**Os 3 Vs:**
- **Volume**: grande quantidade de dados
- **Velocidade**: dados gerados rapidamente
- **Variedade**: dados estruturados e não-estruturados

**Apache Spark:**
Plataforma para processamento distribuído de dados.

```python
from pyspark.sql import SparkSession

# Criar sessão Spark
spark = SparkSession.builder.appName("Analise").getOrCreate()

# Ler dados
df = spark.read.csv("dados.csv", header=True, inferSchema=True)

# Operações
df.select("nome", "idade").show()
df.filter(df.idade > 18).count()
df.groupBy("cidade").count().show()

# SQL no Spark
df.createOrReplaceTempView("pessoas")
spark.sql("SELECT * FROM pessoas WHERE idade > 18").show()
```

**Hadoop:**
Framework para armazenamento distribuído (HDFS) e processamento (MapReduce).

**Quando usar Big Data:**
- Mais de 1TB de dados
- Processamento em tempo real
- Análise de logs, sensores, IoT
- Machine Learning em larga escala"""
            },
            
            "python básico": {
                "keywords": ["python", "linguagem", "sintaxe", "variável", "função", "loop", "lista"],
                "response": """**Python - Fundamentos**

Python é uma linguagem versátil e fácil de aprender.

**Conceitos Básicos:**

```python
# Variáveis
nome = "Maria"
idade = 25
altura = 1.65

# Tipos de dados
numero = 42              # int
decimal = 3.14          # float
texto = "Olá"           # str
lista = [1, 2, 3]       # list
tupla = (1, 2, 3)       # tuple (imutável)
dicionario = {"a": 1}   # dict

# Condicionais
if idade >= 18:
    print("Maior de idade")
elif idade >= 13:
    print("Adolescente")
else:
    print("Criança")

# Loops
for i in range(5):
    print(i)

for item in lista:
    print(item)

while contador < 10:
    contador += 1

# Funções
def soma(a, b):
    return a + b

resultado = soma(5, 3)

# List comprehension
quadrados = [x**2 for x in range(10)]
pares = [x for x in range(20) if x % 2 == 0]

# Manipular strings
texto.upper()
texto.lower()
texto.split()
texto.replace("a", "b")
```

**Estruturas de Dados:**
- **Lista**: mutável, ordenada
- **Tupla**: imutável, ordenada
- **Set**: único, não ordenado
- **Dict**: pares chave-valor"""
            },

            "numpy": {
                "keywords": ["numpy", "array", "matriz", "np", "vetorização"],
                "response": """**NumPy - Computação Numérica**

NumPy é a biblioteca fundamental para computação científica em Python.

**Arrays NumPy:**

```python
import numpy as np

# Criar arrays
arr = np.array([1, 2, 3, 4])
matriz = np.array([[1, 2], [3, 4]])

# Gerar arrays
np.zeros((3, 4))      # Matriz de zeros
np.ones((2, 3))       # Matriz de uns
np.arange(0, 10, 2)   # [0, 2, 4, 6, 8]
np.linspace(0, 1, 5)  # 5 valores entre 0 e 1

# Operações vetorizadas (MUITO mais rápidas)
arr * 2              # Multiplica todos por 2
arr + arr            # Soma elemento por elemento
arr ** 2             # Quadrado de cada elemento

# Estatísticas
arr.mean()           # Média
arr.std()            # Desvio padrão
arr.min()            # Mínimo
arr.max()            # Máximo
arr.sum()            # Soma

# Indexação e slicing
arr[0]               # Primeiro elemento
arr[1:3]             # Do índice 1 ao 2
matriz[0, 1]         # Linha 0, coluna 1

# Reshape
arr.reshape(2, 2)    # Mudar formato
```

**Por que NumPy?**
- 50-100x mais rápido que listas Python
- Menos memória
- Operações matemáticas otimizadas"""
            }
        }
        
    def find_answer(self, question):
        question_lower = question.lower()
        
        # Buscar por palavras-chave
        best_match = None
        max_score = 0
        
        for topic, data in self.knowledge.items():
            score = 0
            for keyword in data["keywords"]:
                if keyword in question_lower:
                    score += 1
            
            if score > max_score:
                max_score = score
                best_match = topic
        
        if best_match and max_score > 0:
            return self.knowledge[best_match]["response"]
        
        # Tentar match aproximado
        all_keywords = []
        keyword_to_topic = {}
        for topic, data in self.knowledge.items():
            for keyword in data["keywords"]:
                all_keywords.append(keyword)
                keyword_to_topic[keyword] = topic
        
        words = question_lower.split()
        for word in words:
            matches = get_close_matches(word, all_keywords, n=1, cutoff=0.7)
            if matches:
                topic = keyword_to_topic[matches[0]]
                return self.knowledge[topic]["response"]
        
        # Resposta padrão
        return self.get_default_response()
    
    def get_default_response(self):
        return """Desculpe, não encontrei informações específicas sobre isso.

**Posso ajudar com:**
- Python e Pandas
- SQL e bancos de dados
- Machine Learning
- Estatística e análise de dados
- Visualização de dados (Matplotlib, Seaborn)
- Big Data (Spark, Hadoop)
- Data Warehouse e ETL
- NumPy

Tente fazer uma pergunta sobre algum desses tópicos!"""
    
    def get_topics_list(self):
        topics = []
        for topic in self.knowledge.keys():
            topics.append(topic.title())
        return topics
