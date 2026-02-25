# 🤖 Assistente Virtual - Estudos em Dados

Uma assistente virtual inteligente e interativa, especializada em ajudar estudantes com dúvidas sobre Data Science, análise de dados e áreas relacionadas. Funciona 100% offline, sem necessidade de APIs externas!

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Características

- 🎯 **Especializada em Dados**: Foco em Data Science, análise de dados e programação
- 💬 **Interface Interativa**: Chat web moderno e responsivo
- 📚 **Base de Conhecimento**: Respostas detalhadas com exemplos de código
- 🚀 **100% Offline**: Funciona sem APIs externas ou internet
- 🎨 **Design Moderno**: Interface limpa e profissional
- ⚡ **Rápida**: Respostas instantâneas

## 📖 Tópicos Cobertos

A assistente possui conhecimento especializado em:

- **Python e Pandas**: Análise e manipulação de dados
- **SQL**: Consultas e bancos de dados relacionais
- **Machine Learning**: Algoritmos e modelagem preditiva
- **Estatística**: Análise descritiva e inferencial
- **Visualização de Dados**: Matplotlib, Seaborn, Plotly
- **Big Data**: Apache Spark, Hadoop
- **Data Warehouse**: Modelagem dimensional, ETL
- **NumPy**: Computação numérica

## 🚀 Instalação

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passos

1. Clone o repositório:
```bash
git clone https://github.com/dante908/assistente-virtual-dados.git
cd assistente-virtual-dados
```

2. Crie e ative um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 💻 Como Usar

### Opção 1: Interface Web (Recomendado)

1. Inicie o backend (API):
```bash
python app.py
```

2. Em outro terminal, inicie o servidor web:
```bash
python web_server.py
```

3. Acesse no navegador:
```
http://localhost:3000
```

### Opção 2: Terminal

```bash
python assistente_terminal.py
```

## 📸 Screenshots

### Interface Web
A assistente possui uma interface moderna e intuitiva, com chat interativo e formatação de código.

### Exemplos de Perguntas

- "Como usar pandas para análise de dados?"
- "O que é machine learning?"
- "Me explique SQL JOIN"
- "Como funciona o Spark?"
- "O que é um Data Warehouse?"

## 🛠️ Tecnologias Utilizadas

- **Backend**: Flask, Flask-CORS
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Processamento**: Python 3
- **Base de Conhecimento**: Sistema próprio de matching por palavras-chave

## 📂 Estrutura do Projeto

```
assistente-virtual-dados/
├── app.py                    # Backend Flask (API)
├── web_server.py            # Servidor web para interface
├── assistente_terminal.py   # Interface de terminal
├── knowledge_base.py        # Base de conhecimento
├── index.html               # Interface web
├── requirements.txt         # Dependências Python
├── .gitignore              # Arquivos ignorados pelo git
└── README.md               # Este arquivo
```

## 🎯 Casos de Uso

- **Estudantes**: Tirar dúvidas sobre conceitos de dados
- **Iniciantes**: Aprender comandos e sintaxe
- **Desenvolvedores**: Consulta rápida de código
- **Professores**: Material de referência para aulas

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abrir um Pull Request

## 📝 Melhorias Futuras

- [ ] Adicionar mais tópicos na base de conhecimento
- [ ] Implementar histórico de conversas
- [ ] Adicionar suporte a múltiplos idiomas
- [ ] Exportar conversas em PDF
- [ ] Integração com Jupyter Notebooks
- [ ] Sistema de feedback para respostas
- [ ] Modo escuro na interface

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autor

**Felipe Santana** - [@dante908](https://github.com/dante908)

## 🙏 Agradecimentos

- Comunidade Python pela excelente documentação
- Todos que contribuírem com o projeto

---

⭐ Se este projeto foi útil para você, considere dar uma estrela!

📧 Dúvidas ou sugestões? Abra uma [issue](https://github.com/dante908/assistente-virtual-dados/issues)!
