# 🤖 AI-Powered Customer Triage & Support Automation

🇺🇸 **English** | 🇧🇷 [Português](#-automação-inteligente-de-triagem-e-atendimento-com-ia)

Automated system built with Python that batch-reads customer messages (via CSV), uses the **Google Gemini API** to classify intent and urgency levels, generates personalized replies, and exports a structured management report.

## 🎯 Problem Solved
Clinics and businesses receive dozens of unstructured messages daily, causing delays in support and risking missed urgent cases. This bot automates initial triage in seconds, prioritizing emergencies and standardizing replies without manual intervention.

## 🚀 Features
- **Structured Data Ingestion:** Automatic import of customer leads and messages from `.csv` files.
- **Intelligent Classification (LLM):** Uses `gemini-2.5-flash-lite` with structured JSON output to categorize each message (`Agendamento`, `Dúvida/Preço`, `Cancelamento`, `Outros`).
- **Priority Detection:** Automatic identification of critical/urgent cases (`ALTA` vs `NORMAL`).
- **Personalized Replies:** Generates polite, context-aware responses tailored to each customer's name and request.
- **Reporting & Timestamps:** Exports enriched data with processing timestamps into `relatorio_atendimentos.csv`.

## 🛠️ Tech Stack
- **Python 3**
- **Google GenAI SDK** (`google-genai`)
- **Python Dotenv** (`python-dotenv`)
- **Built-in Modules:** `csv`, `json`, `os`, `time`, `logging`, `datetime`

## ⚙️ How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd clinic-triage-ai
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key:**
   Rename `.env.example` to `.env` and add your Google AI Studio key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

4. **Run the automation:**
   ```bash
   python main.py
   ```

## 📊 Example Output (`relatorio_atendimentos.csv`)

| id | cliente | categoria | prioridade | resposta |
| :--- | :--- | :--- | :--- | :--- |
| 1 | João Silva | Agendamento | ALTA | Olá João Silva, identificamos sua urgência e vamos priorizar seu horário hoje... |

---

# 🤖 Automação Inteligente de Triagem e Atendimento com IA

🇧🇷 **Português** | 🇺🇸 [English](#-ai-powered-customer-triage--support-automation)

Sistema automatizado desenvolvido em Python que lê mensagens de clientes em lote (via CSV), utiliza a API do **Google Gemini** para classificar a intenção e o nível de urgência de cada contato, gera respostas personalizadas e exporta um relatório gerencial estruturado.

## 🎯 Problema Resolvido
Empresas e clínicas recebem dezenas de mensagens desorganizadas diariamente, o que gera demora no atendimento e perda de clientes em casos urgentes. Este robô automatiza a triagem inicial em segundos, priorizando emergências e padronizando as respostas sem intervenção humana.

## 🚀 Funcionalidades
- **Leitura Estruturada:** Importação automática de leads e mensagens a partir de arquivos `.csv`.
- **Classificação Inteligente (LLM):** Uso do modelo `gemini-2.5-flash-lite` com saída estruturada em JSON para categorizar cada mensagem (`Agendamento`, `Dúvida/Preço`, `Cancelamento`, `Outros`).
- **Regra de Priorização:** Detecção automática de casos críticos (`ALTA` vs `NORMAL`).
- **Respostas Personalizadas:** Geração de mensagens humanizadas adaptadas ao nome e contexto de cada cliente.
- **Relatório e Logs:** Exportação dos dados enriquecidos com data e hora de processamento (`relatorio_atendimentos.csv`).

## 🛠️ Tecnologias Utilizadas
- **Python 3**
- **Google GenAI SDK** (`google-genai`)
- **Python Dotenv** (`python-dotenv`)
- **Módulos Nativos:** `csv`, `json`, `os`, `time`, `logging`, `datetime`

## ⚙️ Como Executar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone https://github.com
   cd clinic-triage-ai
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure sua chave de API:**
   Renomeie o arquivo `.env.example` para `.env` e adicione sua chave do Google AI Studio:
   ```env
   GEMINI_API_KEY=sua_chave_aqui
   ```

4. **Execute a automação:**
   ```bash
   python main.py
   ```
