import streamlit as st
from functions import clean_for_embedding ,user_text_embed,recommend_cuisines,model,get_cuisine_image
import pandas as pd

st.set_page_config(layout="centered")
UNSPLASH_ACCESS_KEY = "ssndriT-rIh-RnaF5vIMk8jlPoqHMqbUPl3ut-5ZQjQ"
st.title("Mood-Food-Recommandation")

st.markdown(
    """
    <h1 style="
        font-size:45 px;
        font-weight: 700;
        white-space: nowrap;
    ">
        The Spice of the Moment: Introducing Mood Bhārat
    </h1>
    """,
    unsafe_allow_html=True
)
df = pd.read_parquet("cuisine_embeddings.parquet")
st.text("""
Mood Bhārat is an innovative culinary app designed to eliminate decision 
fatigue by acting as your personal guide to Indian cuisine, matching authentic,
regionally diverse dishes directly to your current emotional state. Users simply select a mood—such as Spicy, Sweet ,vegeterian,non-vegeterian,region of India (south indian, bengali etc) and the app's Smart Recommendation Engine, utilizing machine learning principles,instantly  recommand you dishes according to your mood. This deep personalization provides both emotional satisfaction and culinary education, ensuring you stop searching and start savoring the perfect meal for the moment.""")

title = st.text_input("", placeholder="Describe your mood here")
st.write("Cusine Recommanded")
results = recommend_cuisines(title,df)
access_key = "ssndriT-rIh-RnaF5vIMk8jlPoqHMqbUPl3ut-5ZQjQ"
if st.button("Recommend Cuisines 🍽️"):
    if title.strip() == "":
        st.warning("Please enter your mood or craving")
    else:
        with st.spinner("Finding the best dishes for you..."):
            results = recommend_cuisines(
                user_text=title,
                df=df,
                model=model,
                embedding_col="new_embeddings",   # change if needed
                top_k=5
            )

        st.subheader("Recommended Cuisines 🇮🇳")

        for _, row in results.iterrows():
            col1, col2 = st.columns([1, 2])

            with col1:
                image_url = get_cuisine_image(
                    cuisine_name=row["name"],
                    access_key=UNSPLASH_ACCESS_KEY
                )

                if image_url:
                    st.image(image_url, use_container_width=True)
                else:
                    st.info("Image not available")

            with col2:
                st.markdown(f"### {row['name']}")
                

            st.divider()
    