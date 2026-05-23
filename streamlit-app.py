# import streamlit as st
# import ollama
# import time

# # ============================================
# # PAGE CONFIG
# # ============================================

# st.set_page_config(
#     page_title="AI Cat Facts Chatbot",
#     page_icon="🐱",
#     layout="wide"
# )

# # ============================================
# # CUSTOM CSS
# # ============================================

# st.markdown("""
# <style>

# .main {
#     background-color: #0e1117;
#     color: white;
# }

# .stTextInput input {
#     border-radius: 12px;
#     border: 2px solid #4CAF50;
#     padding: 12px;
#     background-color: #262730;
#     color: white;
# }

# .stButton button {
#     width: 100%;
#     border-radius: 12px;
#     background: linear-gradient(90deg,#4CAF50,#00C853);
#     color: white;
#     font-weight: bold;
#     border: none;
#     padding: 12px;
#     transition: 0.3s;
# }

# .stButton button:hover {
#     transform: scale(1.02);
#     background: linear-gradient(90deg,#00C853,#4CAF50);
# }

# .chat-box {
#     padding: 20px;
#     border-radius: 15px;
#     background-color: #1c1f26;
#     margin-bottom: 15px;
#     border: 1px solid #333;
# }

# .answer-box {
#     padding: 20px;
#     border-radius: 15px;
#     background-color: #16213E;
#     border: 1px solid #0F3460;
# }

# .title-style {
#     text-align: center;
#     font-size: 42px;
#     font-weight: bold;
#     color: #4CAF50;
# }

# .subtitle {
#     text-align: center;
#     font-size: 18px;
#     color: #BBBBBB;
#     margin-bottom: 30px;
# }

# </style>
# """, unsafe_allow_html=True)

# # ============================================
# # HEADER
# # ============================================

# st.markdown(
#     "<div class='title-style'>🐱 AI Cat Facts RAG Chatbot</div>",
#     unsafe_allow_html=True
# )

# st.markdown(
#     "<div class='subtitle'>Powered by Ollama + Streamlit + Vector Embeddings</div>",
#     unsafe_allow_html=True
# )

# # ============================================
# # LOAD DATASET
# # ============================================

# @st.cache_resource
# def load_dataset():

#     dataset = []

#     with open('cat-facts.txt', 'r', encoding='utf-8') as file:
#         dataset = file.readlines()

#     return dataset

# dataset = load_dataset()

# # ============================================
# # MODELS
# # ============================================

# EMBEDDING_MODEL = 'hf.co/CompendiumLabs/bge-base-en-v1.5-gguf'
# LANGUAGE_MODEL = 'hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF'

# # ============================================
# # VECTOR DATABASE
# # ============================================

# @st.cache_resource
# def build_vector_db(dataset):

#     VECTOR_DB = []

#     progress_bar = st.progress(0)

#     status = st.empty()

#     for i, chunk in enumerate(dataset):

#         embedding = ollama.embed(
#             model=EMBEDDING_MODEL,
#             input=chunk
#         )['embeddings'][0]

#         VECTOR_DB.append((chunk, embedding))

#         progress = (i + 1) / len(dataset)

#         progress_bar.progress(progress)

#         status.text(f'Embedding chunk {i+1}/{len(dataset)}')

#     status.success("Vector Database Ready ✅")

#     return VECTOR_DB

# VECTOR_DB = build_vector_db(dataset)

# # ============================================
# # COSINE SIMILARITY
# # ============================================

# def cosine_similarity(a, b):

#     dot_product = sum(x * y for x, y in zip(a, b))

#     norm_a = sum(x ** 2 for x in a) ** 0.5

#     norm_b = sum(x ** 2 for x in b) ** 0.5

#     return dot_product / (norm_a * norm_b)

# # ============================================
# # RETRIEVAL FUNCTION
# # ============================================

# def retrieve(query, top_n=3):

#     query_embedding = ollama.embed(
#         model=EMBEDDING_MODEL,
#         input=query
#     )['embeddings'][0]

#     similarities = []

#     for chunk, embedding in VECTOR_DB:

#         similarity = cosine_similarity(query_embedding, embedding)

#         similarities.append((chunk, similarity))

#     similarities.sort(
#         key=lambda x: x[1],
#         reverse=True
#     )

#     return similarities[:top_n]

# # ============================================
# # CHAT INTERFACE
# # ============================================

# query = st.text_input(
#     "Ask anything about cats 🐱",
#     placeholder="Example: Why do cats sleep so much?"
# )

# if st.button("Generate Answer 🚀"):

#     if query:

#         with st.spinner("Searching knowledge base..."):

#             retrieved_knowledge = retrieve(query)

#         st.markdown("## 📚 Retrieved Knowledge")

#         for chunk, similarity in retrieved_knowledge:

#             st.markdown(f"""
#             <div class="chat-box">
#                 <b>Similarity:</b> {similarity:.2f}<br><br>
#                 {chunk}
#             </div>
#             """, unsafe_allow_html=True)

#         # Context creation
#         context_text = '\n'.join(
#             [f' - {chunk}' for chunk, similarity in retrieved_knowledge]
#         )

#         instruction_prompt = f'''
# You are a helpful AI chatbot.

# Use ONLY the following context to answer.
# Do not make up any new information.

# {context_text}
# '''

#         st.markdown("## 🤖 AI Response")

#         response_box = st.empty()

#         full_response = ""

#         stream = ollama.chat(
#             model=LANGUAGE_MODEL,
#             messages=[
#                 {
#                     'role': 'system',
#                     'content': instruction_prompt
#                 },
#                 {
#                     'role': 'user',
#                     'content': query
#                 },
#             ],
#             stream=True,
#         )

#         for chunk in stream:

#             content = chunk['message']['content']

#             full_response += content

#             response_box.markdown(f"""
#             <div class="answer-box">
#             {full_response}
#             </div>
#             """, unsafe_allow_html=True)

#             time.sleep(0.02)

# # ============================================
# # SIDEBAR
# # ============================================

# with st.sidebar:

#     st.title("⚡ About")

#     st.write("""
# This chatbot uses:

# - Ollama
# - Streamlit
# - Embedding Models
# - Vector Search
# - Cosine Similarity
# - RAG Architecture
# """)

#     st.success("Local AI Running Successfully")

#     st.info("Built with ❤️ using Python")


import streamlit as st
import ollama
import time

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🐱 AI Cat Facts Assistant",
    page_icon="🐱",
    layout="wide"
)

# =========================================================
# MODERN GLASSMORPHISM UI
# =========================================================

st.markdown("""
<style>

/* MAIN BACKGROUND */

[data-testid="stAppViewContainer"]{
background-image:
linear-gradient(rgba(0,0,0,0.72), rgba(0,0,0,0.72)),
url("https://images.unsplash.com/photo-1511044568932-338cba0ad803");

background-size: cover;
background-position: center;
background-attachment: fixed;
}

/* HEADER */

[data-testid="stHeader"]{
background: rgba(0,0,0,0);
}

/* SIDEBAR */

[data-testid="stSidebar"]{
background: rgba(17,17,17,0.75);
backdrop-filter: blur(12px);
}

/* TITLE */

.main-title{
text-align:center;
font-size:65px;
font-weight:bold;
color:white;
margin-top:20px;
text-shadow:0px 0px 25px #00ffaa;
}

.subtitle{
text-align:center;
font-size:22px;
color:#dddddd;
margin-bottom:35px;
}

/* GLASS CARD */

.glass{
background: rgba(255,255,255,0.08);
backdrop-filter: blur(14px);
border-radius:20px;
padding:25px;
border:1px solid rgba(255,255,255,0.1);
box-shadow:0 8px 32px rgba(0,0,0,0.4);
margin-bottom:20px;
}

/* INPUT */

.stTextInput input{
background: rgba(255,255,255,0.08);
color:white;
border-radius:15px;
border:2px solid #00ffaa;
padding:14px;
font-size:18px;
}

/* BUTTON */

.stButton button{
width:100%;
border-radius:15px;
background: linear-gradient(90deg,#00ffaa,#00c3ff);
color:black;
font-size:18px;
font-weight:bold;
padding:14px;
border:none;
transition:0.3s;
}

.stButton button:hover{
transform:scale(1.03);
box-shadow:0px 0px 25px #00ffaa;
}

/* RESPONSE */

.answer-box{
background: rgba(0,0,0,0.55);
backdrop-filter: blur(12px);
padding:25px;
border-radius:20px;
border-left:5px solid #00ffaa;
color:white;
font-size:18px;
line-height:1.8;
}

/* KNOWLEDGE CARDS */

.knowledge-card{
background: rgba(255,255,255,0.08);
padding:18px;
border-radius:15px;
margin-bottom:15px;
border-left:4px solid #00ffaa;
color:white;
}

/* FOOTER */

.footer{
text-align:center;
color:#cccccc;
margin-top:40px;
font-size:16px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="main-title">
🐱 AI Cat Facts Assistant
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="subtitle">
Modern RAG Chatbot using Ollama + Streamlit
</div>
""", unsafe_allow_html=True)

# =========================================================
# LOAD DATASET
# =========================================================

@st.cache_resource
def load_dataset():

    dataset = []

    with open("cat-facts.txt", "r", encoding="utf-8") as file:
        dataset = file.readlines()

    return dataset

dataset = load_dataset()

# =========================================================
# MODELS
# =========================================================

EMBEDDING_MODEL = "hf.co/CompendiumLabs/bge-base-en-v1.5-gguf"

LANGUAGE_MODEL = "hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF"

# =========================================================
# VECTOR DATABASE
# =========================================================

@st.cache_resource
def build_vector_db(dataset):

    VECTOR_DB = []

    for chunk in dataset:

        embedding = ollama.embed(
            model=EMBEDDING_MODEL,
            input=chunk
        )["embeddings"][0]

        VECTOR_DB.append((chunk, embedding))

    return VECTOR_DB

with st.spinner("Loading AI Knowledge Base..."):

    VECTOR_DB = build_vector_db(dataset)

# =========================================================
# COSINE SIMILARITY
# =========================================================

def cosine_similarity(a, b):

    dot_product = sum(x * y for x, y in zip(a, b))

    norm_a = sum(x ** 2 for x in a) ** 0.5

    norm_b = sum(x ** 2 for x in b) ** 0.5

    return dot_product / (norm_a * norm_b)

# =========================================================
# RETRIEVE FUNCTION
# =========================================================

def retrieve(query, top_n=3):

    query_embedding = ollama.embed(
        model=EMBEDDING_MODEL,
        input=query
    )["embeddings"][0]

    similarities = []

    for chunk, embedding in VECTOR_DB:

        similarity = cosine_similarity(
            query_embedding,
            embedding
        )

        similarities.append((chunk, similarity))

    similarities.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return similarities[:top_n]

# =========================================================
# CHAT SECTION
# =========================================================

st.markdown('<div class="glass">', unsafe_allow_html=True)

query = st.text_input(
    "Ask something about cats 🐾",
    placeholder="Why do cats sleep so much?"
)

generate = st.button("✨ Generate Answer")

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# RESPONSE
# =========================================================

if generate and query:

    with st.spinner("Searching knowledge base..."):

        retrieved_knowledge = retrieve(query)

    st.markdown("## 📚 Retrieved Knowledge")

    for chunk, similarity in retrieved_knowledge:

        st.markdown(f"""
        <div class="knowledge-card">
        <b>Similarity:</b> {similarity:.2f}<br><br>
        {chunk}
        </div>
        """, unsafe_allow_html=True)

    context_text = "\n".join(
        [f"- {chunk}" for chunk, similarity in retrieved_knowledge]
    )

    instruction_prompt = f"""
You are a cat expert AI chatbot.

Answer ONLY using the context below.

Context:
{context_text}
"""

    st.markdown("## 🤖 AI Response")

    response_placeholder = st.empty()

    full_response = ""

    stream = ollama.chat(
        model=LANGUAGE_MODEL,
        messages=[
            {
                "role": "system",
                "content": instruction_prompt
            },
            {
                "role": "user",
                "content": query
            }
        ],
        stream=True
    )

    for chunk in stream:

        content = chunk["message"]["content"]

        full_response += content

        response_placeholder.markdown(f"""
        <div class="answer-box">
        {full_response}
        </div>
        """, unsafe_allow_html=True)

        time.sleep(0.01)

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.title("🐱 AI Features")

    st.write("""
✅ Ollama LLM  
✅ Embedding Search  
✅ Vector Database  
✅ RAG Architecture  
✅ Streamlit UI  
✅ Real-time Streaming  
""")

    st.success("AI Running Locally")

    st.info("Built using Python + Ollama")

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
Made with ❤️ using Streamlit + Ollama
</div>
""", unsafe_allow_html=True)