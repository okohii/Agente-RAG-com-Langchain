# Agent RAG com LangChain

## 📋 Sobre o Projeto

Este é um sistema de **RAG (Retrieval-Augmented Generation)** desenvolvido com LangChain que permite fazer perguntas sobre documentos PDF de forma inteligente. O sistema utiliza técnicas de busca semântica e inteligência artificial para encontrar informações relevantes em documentos e gerar respostas contextualizadas.

### 🎯 Funcionalidades

- **Processamento de PDFs**: Carrega e processa documentos PDF automaticamente
- **Busca Semântica**: Utiliza embeddings da OpenAI para busca inteligente por similaridade
- **Respostas Contextualizadas**: Gera respostas em português baseadas no conteúdo dos documentos
- **Interface Simples**: Interface de linha de comando para interação fácil
- **Armazenamento Vetorial**: Utiliza ChromaDB para armazenamento eficiente dos embeddings

## 🏗️ Arquitetura do Sistema

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Documentos    │────│  Processamento  │────│   Vectorização  │
│      PDFs       │    │   & Chunking    │    │   (ChromaDB)    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                        │
┌─────────────────┐    ┌─────────────────┐             │
│   Resposta      │────│   ChatOpenAI    │             │
│   Gerada        │    │   (GPT Model)   │             │
└─────────────────┘    └─────────────────┘             │
                                │                       │
                       ┌─────────────────┐             │
                       │ Busca Semântica │─────────────┘
                       │  (Similaridade) │
                       └─────────────────┘
```

## 🔧 Processo de Funcionamento

### 1. **Criação da Base de Dados** (`create_database.py`)

- **Carregamento**: Lê todos os arquivos PDF da pasta `base/`
- **Chunking**: Divide o texto em pedaços de 2000 caracteres com sobreposição de 500
- **Embedding**: Converte cada chunk em vetores usando OpenAI Embeddings
- **Armazenamento**: Salva os vetores no ChromaDB

### 2. **Sistema de Consulta** (`main.py`)

- **Input do Usuário**: Recebe pergunta via linha de comando
- **Busca Semântica**: Encontra os 4 chunks mais similares à pergunta
- **Filtragem**: Aplica threshold de relevância (0.7) para garantir qualidade
- **Geração de Resposta**: Usa ChatGPT para gerar resposta baseada no contexto encontrado

## 📁 Estrutura do Projeto

```
Agent RAG com Langchain/
│
├── 📄 main.py                    # Sistema principal de consultas
├── 📄 create_database.py         # Script para criar base de dados
├── 📄 requirements.txt           # Dependências do projeto
├── 📄 README.md                  # Este arquivo
├── 📄 .env                       # Variáveis de ambiente (criar)
│
├── 📁 base/                      # Documentos PDF para processamento
│   └── 📄 "Seus arquivos pdf"
│
└── 📁 db/                        # Base de dados vetorial
    └── 📄 chroma.sqlite3
```

## 🚀 Instalação e Configuração

### Pré-requisitos

- Python 3.8 ou superior
- Conta na OpenAI com API Key ativa
- Git (opcional)

### 1. **Clone ou Baixe o Projeto**

```bash
# Se usando Git
git clone <url-do-repositorio>
cd "Agent RAG com Langchain"

# Ou simplesmente baixe e extraia os arquivos
```

### 2. **Crie um Ambiente Virtual** (Recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 3. **Instale as Dependências**

```bash
pip install -r requirements.txt
```

### 4. **Configure as Variáveis de Ambiente**

Crie um arquivo `.env` na raiz do projeto:

```bash
# .env
OPENAI_API_KEY=sua_api_key_aqui
```

**Para obter sua API Key da OpenAI:**

1. Acesse [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Faça login em sua conta
3. Clique em "Create new secret key"
4. Copie a chave gerada

## 🎮 Como Usar

### 1. **Preparar Documentos**

Coloque seus arquivos PDF na pasta `base/`:

```bash
# Estrutura esperada
base/
├── documento1.pdf
├── documento2.pdf
└── ...
```

### 2. **Criar Base de Dados**

Execute o script para processar os documentos:

```bash
python create_database.py
```

**O que acontece:**

- ✅ Carrega todos os PDFs da pasta `base/`
- ✅ Divide o texto em chunks processáveis
- ✅ Gera embeddings usando OpenAI
- ✅ Armazena tudo no ChromaDB
- ✅ Exibe "Database created successfully."

### 3. **Fazer Consultas**

Execute o sistema de perguntas:

```bash
python main.py
```

**Exemplo de uso:**

```
Faça sua pergunta: Quais são as experiências profissionais do Gustavo?
Resposta: Com base no currículo apresentado, Gustavo Gil possui as seguintes experiências profissionais:...
```

## 📝 Exemplos de Perguntas

Dependendo do conteúdo dos seus documentos, você pode fazer perguntas como:

- "Quais são as principais qualificações mencionadas?"
- "Descreva a experiência profissional"
- "Quais tecnologias são mencionadas?"
- "Qual é a formação acadêmica descrita?"
- "Resuma os principais pontos do documento"

## ⚙️ Configurações Avançadas

### Ajustar Parâmetros de Chunking

No arquivo `create_database.py`, você pode modificar:

```python
separator = RecursiveCharacterTextSplitter(
    chunk_size=2000,        # Tamanho de cada chunk
    chunk_overlap=500,      # Sobreposição entre chunks
    length_function=len,
    add_start_index=True
)
```

### Ajustar Busca Semântica

No arquivo `main.py`, você pode modificar:

```python
results = db.similarity_search_with_relevance_scores(
    user_question,
    k=4                     # Número de chunks retornados
)

if results[0][1] < 0.7:     # Threshold de relevância
```

## 🔍 Solução de Problemas

### **Erro: "API Key não encontrada"**

- Verifique se o arquivo `.env` existe
- Confirme se a variável `OPENAI_API_KEY` está definida corretamente
- Certifique-se de que não há espaços extras na chave

### **Erro: "No module named..."**

```bash
# Reinstale as dependências
pip install -r requirements.txt
```

### **Erro: "Desculpe, não consegui encontrar uma resposta"**

- A pergunta pode estar muito genérica
- O conteúdo pode não estar na base de dados
- Tente reformular a pergunta de forma mais específica

### **Performance Lenta**

- Reduza o número de chunks retornados (`k=2` ao invés de `k=4`)
- Considere usar chunks menores no processamento

## 🛠️ Tecnologias Utilizadas

| Tecnologia        | Versão | Descrição                              |
| ----------------- | ------ | -------------------------------------- |
| **LangChain**     | Latest | Framework para aplicações com LLM      |
| **OpenAI**        | Latest | API para embeddings e chat completion  |
| **ChromaDB**      | Latest | Base de dados vetorial                 |
| **PyPDF**         | Latest | Processamento de arquivos PDF          |
| **Python-dotenv** | Latest | Gerenciamento de variáveis de ambiente |

## 📊 Limitações Atuais

- ✋ Suporta apenas arquivos PDF
- ✋ Interface apenas por linha de comando
- ✋ Dependente de conexão com internet (API OpenAI)
- ✋ Respostas em português apenas

## 🚀 Melhorias Futuras

- [ ] Interface web com Streamlit/Flask
- [ ] Suporte a múltiplos formatos (Word, TXT, etc.)
- [ ] Cache local para reduzir custos de API
- [ ] Sistema de histórico de conversas
- [ ] Métricas de qualidade das respostas
- [ ] Suporte a múltiplos idiomas

## 🤝 Contribuições

Contribuições são bem-vindas! Para contribuir:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/NovaFeature`)
5. Abra um Pull Request

## 📞 Suporte

Se você encontrar problemas ou tiver dúvidas:

1. Verifique a seção [Solução de Problemas](#-solução-de-problemas)
2. Abra uma issue no repositório
3. Entre em contato através dos meios disponíveis

---

**Desenvolvido com ❤️ usando LangChain e OpenAI**
