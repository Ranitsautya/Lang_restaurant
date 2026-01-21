import streamlit as st
import langchain_helper

# page configuration
st.set_page_config(
    page_title="Restaurant Name and Menu Generator",
    page_icon="🍽️",
    layout="centered"
)

# -- Sidebar Section --
st.sidebar.title("Select Cuisine Type")

# ✅ Change sidebar image (better)
st.sidebar.image(
    "https://images.unsplash.com/photo-1555939594-58d7cb561ad1",
    use_container_width=True
)

# Cuisine options
cuisine = st.sidebar.selectbox(
    "Choose a cuisine:",
    ("Italian", "Chinese", "Mexican", "Indian", "French", "Japanese", "Mediterranean", "Thai", "American", "Spanish")
)

# ✅ Background Image Map (Cuisine -> Image)
bg_map = {
    "Italian": "https://images.unsplash.com/photo-1523986371872-9d3ba2e2f642",
    "Chinese": "https://images.unsplash.com/photo-1553621042-f6e147245754",
    "Mexican": "https://images.unsplash.com/photo-1464219222984-216ebffaaf85",
    "Indian": "https://images.unsplash.com/photo-1604908176997-125f25cc500f",
    "French": "https://images.unsplash.com/photo-1551218808-94e220e084d2",
    "Japanese": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c",
    "Mediterranean": "https://images.unsplash.com/photo-1523986371872-9d3ba2e2f642",
    "Thai": "https://images.unsplash.com/photo-1559314809-0f31657def5e",
    "American": "https://images.unsplash.com/photo-1550547660-d9450f859349",
    "Spanish": "https://images.unsplash.com/photo-1540189549336-e6e99c3679fe"
}

bg_url = bg_map.get(cuisine, "https://images.unsplash.com/photo-1504674900247-0877df9cc836")

# ✅ Premium UI Styling + Dynamic Background
st.markdown(
    f"""
    <style>
    .stApp {{
        background: linear-gradient(rgba(0,0,0,0.78), rgba(0,0,0,0.78)),
                    url("{bg_url}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    h1, h2, h3, h4, h5, h6, p, label {{
        color: white !important;
    }}

    section[data-testid="stSidebar"] {{
        background: rgba(15,15,15,0.65);
        backdrop-filter: blur(12px);
        border-right: 1px solid rgba(255,255,255,0.12);
    }}

    section[data-testid="stSidebar"] * {{
        color: white !important;
    }}

    div[data-baseweb="select"] > div {{
        background-color: rgba(255,255,255,0.08) !important;
        border: 1px solid rgba(255,255,255,0.18) !important;
        border-radius: 12px !important;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# -- Header Section --
st.title("🍽️ Restaurant Name and Menu Generator")
st.markdown("""
Select a cuisine type from the sidebar and our AI will dream up **restaurant name ideas** and a **Signature Menu** for you!
""")

# -- Main Content Section --
if cuisine:
    with st.spinner(f"🧃 Our chef is crafting unique {cuisine} ideas for you..."):
        try:
            response = langchain_helper.generate_restaurant_name_and_items(cuisine)

            st.divider()
            st.markdown(f"## 🍴 Your {cuisine} Restaurant Ideas")

            # ✅ Restaurant names list
            names = response["restaurant_name"].split(",")

            st.markdown("### ✅ Restaurant Name Suggestions:")
            for n in names:
                st.write(f"🍽️ {n.strip()}")

            st.markdown("### 🍝 Signature Menu Items:")

            # ✅ menu items list
            menu_items = response["menu_items"].split(",")
            for item in menu_items:
                st.write(f"✅ {item.strip()}")

        except Exception as e:
            st.error(f"❌ An error occurred: {e}")
            st.exception(e)
