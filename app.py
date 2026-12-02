import streamlit as st
import pandas as pd
import torch
from transformers import pipeline

# Hugging Face model repository
MODEL_ID = "Mahnazfazal/ner-customer-entity-recognition"


st.set_page_config(
    page_title="NER - Entity Recognition",
    page_icon="🔍",
    layout="wide"
)


@st.cache_resource
def load_ner_model():
    """Load the trained NER model from Hugging Face."""
    device = 0 if torch.cuda.is_available() else -1

    return pipeline(
        "token-classification",
        model=MODEL_ID,
        tokenizer=MODEL_ID,
        aggregation_strategy="simple",
        device=device
    )


st.title("🔍 Named Entity Recognition")
st.write(
    "Enter text below to identify people, organizations, locations, "
    "dates, and other named entities."
)

try:
    with st.spinner("Loading NER model..."):
        ner_model = load_ner_model()

    st.success("NER model loaded successfully!")

    user_text = st.text_area(
        "Enter your text:",
        height=180,
        placeholder="Example: Sara works at Microsoft in London."
    )

    if st.button("Extract Entities"):
        if user_text.strip():
            with st.spinner("Identifying entities..."):
                results = ner_model(user_text)

            if results:
                data = [
                    {
                        "Entity": entity["word"],
                        "Label": entity["entity_group"],
                        "Confidence": round(float(entity["score"]), 4)
                    }
                    for entity in results
                ]

                df = pd.DataFrame(data)
                st.subheader("Identified Entities")
                st.dataframe(df, use_container_width=True)
                st.success(f"Found {len(results)} named entities.")
            else:
                st.info("No named entities were identified.")
        else:
            st.warning("Please enter some text first.")

except Exception as error:
    st.error("Unable to load or run the NER model.")
    st.exception(error)

st.markdown("---")
st.caption("NER Application | Powered by Hugging Face Transformers")
