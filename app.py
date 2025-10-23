import streamlit as st
from streamlit_sortables import sort_items
import random

st.set_page_config(page_title="Environmental Jargon Drag-and-Drop", layout="wide")
st.title("🌍 Environmental Jargon Drag-and-Drop Game")

st.write("Drag the correct definition next to each term.")

# Terms and definitions
terms = [
    "Sustainability", "Net Zero", "Decarbonisation", "Biodiversity",
    "Climate change", "Climate neutral", "Ecological",
    "ESG (Environmental Social Governance)",
    "CSR (Corporate Social Responsibility)", "Regenerative"
]

definitions = {
    "Sustainability": "Meeting present needs without compromising future generations.",
    "Net Zero": "Balancing emitted greenhouse gases with removal or offsets.",
    "Decarbonisation": "Reducing carbon dioxide emissions from energy and industry.",
    "Biodiversity": "Variety of life in a particular habitat or ecosystem.",
    "Climate change": "Long-term alteration of temperature and weather patterns.",
    "Climate neutral": "Having no net effect on the climate.",
    "Ecological": "Relating to the relationships between living organisms and their environment.",
    "ESG (Environmental Social Governance)": "Framework for assessing a company's sustainability and ethical impact.",
    "CSR (Corporate Social Responsibility)": "Business approach contributing to sustainable development.",
    "Regenerative": "Processes that restore, renew, or revitalize ecosystems."
}

# Shuffle definitions for drag-and-drop
shuffled_defs = list(definitions.values())
random.shuffle(shuffled_defs)

# Display draggable list
st.subheader("Drag and reorder the definitions to match the terms (top to bottom)")
sorted_defs = sort_items(shuffled_defs, direction="vertical", key="sortable_defs")

# Check answers
if st.button("✅ Check Answers"):
    score = 0
    feedback = []
    for i, term in enumerate(terms):
        correct_def = definitions[term]
        user_def = sorted_defs[i]
        if user_def == correct_def:
            score += 1
            feedback.append(f"✔️ {term}")
        else:
            feedback.append(f"❌ {term} (Correct: {correct_def})")
    st.write(f"### Your Score: {score} / {len(terms)}")
    st.write("### Feedback:")
    for fb in feedback:
        st.write(fb)
