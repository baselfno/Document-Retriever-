# 🌐 Document Retriever from Web-Scraped Dataset

## 🛠️ Project Overview

This project focuses on building a **document retrieval system** using a web-scraped dataset. The system provides users with a sleek interface to query and retrieve relevant documents from a custom-built dataset.

---

## 📂 Directory Structure

```plaintext
.
├── Data
│   ├── embed_data.parquet      # Embedding data for search optimization
│   ├── geeksforgeeks_data.csv  # Scraped data from GeeksforGeeks
│   ├── medium_data.csv         # Scraped data from Medium
│   └── scraped_data.csv        # Combined scraped dataset
├── Images
│   └── website.png             # Visual representation of the interface
├── NoteBook
│   ├── 01_web_scraping.ipynb   # Notebook for web scraping implementation
│   ├── 02_embedding.ipynb      # Embedding generation for documents
│   ├── 03_search.ipynb         # Implementation of basic search techniques
│   ├── 04_hybrid_search.ipynb  # Implementation of hybrid search techniques
│   └── Expline.ipynb           # Explanation and visualization of the process
├── README.md                   # Project documentation (this file)
├── requirements.txt            # List of dependencies for the project
└── Scripts
    ├── app.py                  # Main Streamlit application
    ├── preprocessing.py        # Scripts for data preprocessing
    └── search_engine.py        # Core search engine implementation
```

---

## ✨ Key Features

- **Web Scraping**: Gather data from diverse sources like GeeksforGeeks and Medium.
- **Data Preprocessing**: Clean and tokenize text for high-quality indexing.
- **Advanced Search Techniques**:
  - **TF-IDF** for relevance-based retrieval.
  - **Hybrid Search**: Combine BM25 and embeddings for optimal results.
- **Interactive UI**: Built with Streamlit to ensure seamless user interaction.

---

## 🎯 Objectives

1. Understand and implement a **document retrieval system**.
2. Gain expertise in:
   - Web scraping to build datasets.
   - Text processing and embedding generation.
   - Developing a search engine with optimized retrieval mechanisms.
3. Deliver a scalable and intuitive querying interface.

---

## 🚀 Setup Instructions

1. **Clone the Repository**

   ```bash
   git clone https://github.com/AI-bootcamp/nlp-project-t1.git
   cd nlp-project-t1
   ```

2. **Set Up Environment**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**

   Launch the Streamlit app:

   ```bash
   cd Scripts
   streamlit run app.py
   ```

---

## ⚙️ How It Works

1. **Data Scraping**:

   - Use `01_web_scraping.ipynb` to scrape content from chosen sources.
   - Outputs are saved in the `Data` folder.

2. **Data Preprocessing**:

   - Clean and tokenize data with `preprocessing.py`.

3. **Embedding Generation**:

   - Generate document embeddings using methods outlined in `02_embedding.ipynb`.

4. **Search Engine**:

   - Build the retrieval system with `search_engine.py`.
   - Implement hybrid search techniques demonstrated in `04_hybrid_search.ipynb`.

5. **Interactive Interface**:

   - Deploy a user-friendly querying system using Streamlit (`app.py`).

---

## 📸 Screenshots

![Interface Screenshot](Images/website.png)

---

## 🔮 Future Enhancements

- **Expand Data Sources**: Integrate more websites or APIs.
- **Advanced Retrieval Models**: Incorporate neural search methods like DPR or ColBERT.
- **User Personalization**: Implement user-specific ranking.
- **Deployment**: Host the system on platforms like AWS or Heroku for public access.

---

## 👥 Team

This project was created by a collaborative team of five:

1. **Member 1**: Shaden 
2. **Member 2**: Rawan
3. **Member 3**: Basel
4. **Member 4**: Naif
5. **Member 5**: Mana Saleh

---

## 📜 Credits

Developed as part of a hands-on learning initiative for document retrieval systems. Special thanks to the contributors for their dedication and expertise in creating this project.


