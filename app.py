import streamlit as st
import pandas as pd
import joblib

# Load saved files
books = joblib.load("books.pkl")
popular_df = joblib.load("popular_df.pkl")
user_book_matrix = joblib.load("user_book_matrix.pkl")
user_similarity_df = joblib.load("user_similarity.pkl")

# Page Configuration
st.set_page_config(
    page_title="User Based Book Recommendation System",
    page_icon="📚",
    layout="wide"
)

# Title
st.title("📚 User Based Book Recommendation System")

# Sidebar
menu = st.sidebar.selectbox(
    "Menu",
    ["Home", "Popular Books"]
)

# Home Page
if menu == "Home":
    st.header("Welcome")
    st.write("This project recommends books using User-Based Collaborative Filtering.")

# Popular Books Page
if menu == "Popular Books":
    st.header("Top Popular Books")
    st.dataframe(popular_df)
    
