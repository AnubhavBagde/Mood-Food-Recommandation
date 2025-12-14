🍽️ Mood Bhārat

An NLP-based Indian Cuisine Recommendation System

📌 Overview

Mood Bhārat is an intelligent food recommendation system that suggests Indian cuisines based on a user’s mood or craving.
The system uses sentence embeddings and cosine similarity to match user input (e.g., “spicy non-vegetarian craving”) with relevant Indian dishes.

Unlike generative AI systems, this project is built purely using transformer-based embeddings, ensuring interpretability, speed, and domain control.

🎯 Problem Statement

People often know what they feel like eating but not what dish to choose.
Mood Bhārat bridges this gap by converting textual cravings into semantic vectors and recommending the most relevant Indian cuisines.

🚀 Features

Mood-based cuisine recommendation

Supports Indian dishes only

Transformer-based semantic understanding

Fast similarity search using cosine similarity

Clean and interactive Streamlit UI


🧠 Methodology

Text Preprocessing

Lowercasing

Removal of punctuation and noise

Lemmatization and normalization

Embedding Generation

Sentence embeddings generated using
sentence-transformers/all-MiniLM-L6-v2

Similarity Computation

Cosine similarity between user mood embedding and cuisine embeddings

Recommendation

Top-K most similar Indian dishes are returned

🧾 Dataset

Source: Kaggle – Indian Food 101

Key fields used:

name

ingredients

diet

flavor_profile

course

state

region

Multiple text fields are combined into a unified tags column before embedding.

🖥️ Tech Stack

Python

Sentence Transformers

scikit-learn

pandas / numpy

Streamlit
