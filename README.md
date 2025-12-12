# Mini Q&A over Docs --- LangChain + Anthropic

A simple demo project showcasing how to build a **document-based Q&A
application** using **LangChain**, **Anthropic**, **TF-IDF retrieval**,
and a lightweight **Streamlit** frontend.

The app allows you to: - load text/Markdown documents, - split the text
into manageable chunks, - search for relevant passages using TF-IDF, -
pass the retrieved context to Anthropic via LangChain, - display the
answer using a clean UI.

Perfect as a small, portfolio-friendly project demonstrating practical
LLM integration.

------------------------------------------------------------------------

## 🔧 Tech Stack

-   **Python 3.10+**
-   **LangChain**
-   **Anthropic API**
-   **scikit-learn** (TF-IDF retriever)
-   **Streamlit**
-   **python-dotenv**

------------------------------------------------------------------------

## 🚀 Getting Started

### 1. Clone the repository

``` bash
git clone <REPO_URL>
cd <FOLDER>
```

### 2. Create and activate a virtual environment

``` bash
python -m venv .venv
source .venv/bin/activate      # Linux/Mac
.venv\Scripts\activate       # Windows
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Add your API key

Create a `.env` file:

    ANTHROPIC_API_KEY=your_key_here

### 5. Run the app

``` bash
streamlit run app.py
```

------------------------------------------------------------------------

## 📁 Project Structure

    langchain-anthropic-mini-qa/
    ├── app.py
    ├── loader.py
    ├── splitter.py
    ├── retriever.py
    ├── llm_chain.py
    ├── docs/
    │   └── sample.md
    ├── tests/
    │   └── test_retriever.py
    ├── requirements.txt
    └── README.md

------------------------------------------------------------------------

## 🧠 How It Works

1.  **Loader** imports documents from the `docs/` folder.
2.  **Splitter** breaks the content into smaller chunks.
3.  **TF-IDF retriever** finds the most relevant passages for a given
    question.
4.  **LangChain + Anthropic** receives the context and generates the
    answer.
5.  **Streamlit UI** presents:
    -   the retrieved text chunks,
    -   the generated answer.

------------------------------------------------------------------------

## 📝 Prompt Template Example

    Use ONLY the provided context to answer the question.
    If the answer is not in the context, reply: "No information available in the provided documents."

    CONTEXT:
    {context}

    QUESTION:
    {question}

------------------------------------------------------------------------

## ✔️ Development Checklist

### Setup

-   [ ] Create the GitHub repository
-   [ ] Add `.gitignore`
-   [ ] Initialize Python environment
-   [ ] Add `requirements.txt`

### Configuration

-   [ ] Add `.env` with `ANTHROPIC_API_KEY`
-   [ ] Ensure `.env` is ignored

### Backend Modules

#### Loader

-   [ ] Implement `load_documents()`
-   [ ] Add sample docs

#### Splitter

-   [ ] Implement chunking logic (\~300--500 chars)

#### Retriever (TF-IDF)

-   [ ] Build TF-IDF matrix
-   [ ] Implement cosine similarity
-   [ ] Add `retrieve(question, top_k=3)`
-   [ ] Add tests

#### LLM Chain

-   [ ] Configure Anthropic with LangChain
-   [ ] Add prompt template
-   [ ] Implement `answer_question()`

### UI (Streamlit)

-   [ ] Create `app.py`
-   [ ] Add input field for questions
-   [ ] Load/upload documents
-   [ ] Display retrieved chunks
-   [ ] Display final answer

### Tests & CI

-   [ ] Add minimal tests
-   [ ] (Optional) GitHub Actions for CI

### Documentation

-   [ ] Finalize README
-   [ ] Add architecture diagram
-   [ ] Add screenshots or a short demo video

### Deployment (Optional)

-   [ ] Deploy on Streamlit Cloud / Railway / Render
-   [ ] Add demo link

------------------------------------------------------------------------

## 💡 Future Enhancements

-   Move from TF-IDF to vector search (Chroma, LanceDB)
-   Add chat history
-   Add highlighting for source passages
-   Add caching for repeated queries

------------------------------------------------------------------------

## 📜 License

You may use **MIT License** or any license of your choice.
