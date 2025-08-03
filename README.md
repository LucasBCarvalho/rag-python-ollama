# 🧠 Chatbot Especialista em WMS com LangChain + Ollama

Este projeto implementa um **chatbot inteligente** capaz de responder perguntas sobre **WMS (Warehouse Management System)** utilizando **modelos LLM** com **LangChain**, e dados extraídos de um arquivo **PDF** (ou CSV, se desejado).

## 📂 Estrutura do Projeto

```
.
├── main.py          # Código principal da aplicação interativa
├── vector.py        # Responsável por carregar e processar o PDF e criar a base vetorial
├── serenatto_cafes_especiais.pdf  # Documento de onde são extraídas as informações (substitua pelo seu)
```

---

## 🚀 Como Funciona

### 🔹 `vector.py`

* Lê um **PDF** (`serenatto_cafes_especiais.pdf`) página por página com `pdfplumber`.
* Extrai os textos e transforma cada página em um `Document`.
* Usa `OllamaEmbeddings` com o modelo `mxbai-embed-large` para gerar embeddings vetoriais.
* Armazena os dados vetorizados localmente com `Chroma`.
* Cria um **retriever** que permite buscar os 5 documentos mais relevantes relacionados à pergunta feita pelo usuário.

> **Obs.:** Há também uma versão comentada para trabalhar com arquivos CSV, caso prefira.

---

### 🔹 `main.py`

* Carrega o modelo LLM (`llama3.2`) via `OllamaLLM`.
* Define um prompt com instruções específicas: o modelo deve agir como um especialista em WMS.
* Conecta o prompt ao modelo criando uma **chain**.
* Inicia um loop interativo no terminal, onde:

  * O usuário digita uma pergunta.
  * O sistema busca os documentos mais relevantes com o retriever.
  * O modelo responde com base no conteúdo retornado e na pergunta.

---

## ▶️ Como Executar

1. Certifique-se de que os pacotes `langchain`, `langchain_ollama`, `langchain_chroma`, `pdfplumber` e `pandas` (se usar CSV) estão instalados.
2. Inicie o servidor do modelo `llama3.2` no Ollama:

```bash
ollama run llama3.2
```

3. Execute o programa:

```bash
python main.py
```

---

## 💡 Exemplo de Uso

```bash
📌 Digite sua pergunta ou comentário abaixo.
🔸 Caso deseje encerrar, digite apenas a letra 'q' e pressione Enter.
✏️ Sua entrada: O que é picking em um WMS?
```

O modelo irá buscar no PDF e responder de forma contextualizada.

---

## 📝 Notas Finais

* O chatbot responde com base nos dados do PDF. Quanto mais completo o documento, mais eficaz será a resposta.
* Para reprocessar um novo documento, delete o diretório `./chrome_langchain_db`.

---

Se quiser, posso gerar esse README em `.md` ou `.pdf`. Deseja isso?
