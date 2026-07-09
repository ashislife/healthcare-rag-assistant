# from langchain_huggingface import HuggingFaceEmbeddings


# def get_embedding_model():
#     embedding_model = HuggingFaceEmbeddings(
#         model_name="sentence-transformers/all-MiniLM-L6-v2"
#     )

#     return embedding_model


import os
from dotenv import load_dotenv
from langchain_community.embeddings import JinaEmbeddings

load_dotenv()


def get_embedding_model():
    embedding_model = JinaEmbeddings(
        jina_api_key=os.getenv("JINA_API_KEY"),
        model_name="jina-embeddings-v5-text-small"
    )

    return embedding_model