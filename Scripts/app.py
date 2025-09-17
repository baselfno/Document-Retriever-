import streamlit as st
from streamlit_extras.add_vertical_space import add_vertical_space
from search_engine import search

# Ensure this is the very first Streamlit command
st.set_page_config(page_title="Hybrid Search", layout="wide")

# CSS for advanced animations, gradients, and modern design
st.markdown(
    """
    <style>
        body {
            background: linear-gradient(135deg, #2C2B30, #F2C4CE);
            color: #D6D6D6;
            font-family: 'Poppins', sans-serif;
        }

        /* Smooth fade-in effect */
        .fade-in {
            animation: fadeIn 1.5s;
        }

        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }

        /* Styled sidebar */
        .css-1d391kg {  /* Default Streamlit sidebar class */
            background-color: #4F4F51;
            color: white;
        }

        /* Modernize titles */
        h1, h2, h3, h4 {
            font-family: 'Poppins', sans-serif;
            font-weight: 700;
            color: #F58F7C;
        }

        /* Button hover effect */
        .stButton>button {
            background-color: #F58F7C;
            color: white;
            font-size: 16px;
            border-radius: 8px;
            transition: all 0.3s ease;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }

        .stButton>button:hover {
            background-color: #F2C4CE;
            transform: scale(1.05);
        }

        /* Styled results */
        .result {
            background: linear-gradient(135deg, #F2C4CE, #4F4F51);
            color: white;
            padding: 20px;
            margin-bottom: 15px;
            border-radius: 15px;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
            transition: transform 0.2s;
        }

        .result:hover {
            transform: translateY(-5px);
        }

        /* Highlight query */
        .highlight {
            color: #2C2B30;
            font-weight: bold;
        }

        /* Gradient divider */
        hr {
            border: 0;
            height: 1px;
            background: linear-gradient(to right, #2C2B30, #F58F7C);
            margin: 15px 0;
        }

        a {
            color: #2C2B30;
            text-decoration: none;
        }

        a:hover {
            text-decoration: underline;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🚀 Hybrid Search Engine")

add_vertical_space()

# Sidebar
st.sidebar.title("🔍 Query Configuration")
alpha = st.sidebar.slider("BM25 Weight (α)", 0.0, 1.0, 0.3)
query = st.sidebar.text_input("Enter Your Query", "What is natural language processing?")
top_k = st.sidebar.number_input("Number of Results", 1, 10, 3)

# Main Content
if st.sidebar.button("Search"):
    with st.spinner("Processing your query..."):
        results = search(query, alpha, top_k)

        st.markdown("<h3 class='fade-in'>🔎 Search Results:</h3>", unsafe_allow_html=True)
        for idx, result in enumerate(results):
            st.markdown(
                f"""
                <div class="result fade-in">
                    <h4>Document {idx + 1}</h4>
                    <p><strong>Meta:</strong> {result['meta']}</p>
                    <p><strong>Section Title:</strong> <span class='highlight'>{result['section_title']}</span></p>
                    <p><strong>Text:</strong> {result['text']}</p>
                    <p><strong>URL:</strong> <a href="{result['url']}" target="_blank">Link</a></p>
                </div>
                <hr>
                """,
                unsafe_allow_html=True
            )