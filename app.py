import streamlit as st
import requests
import random
from urllib.parse import quote

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="AI Image Studio", page_icon="🎨")

st.title("🎨 AI Image Studio")
st.write("Generate amazing AI images with different art styles!")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("⚙️ Settings")

art_style = st.sidebar.selectbox(
    "Choose Art Style",
    [
        "Realistic",
        "Anime",
        "Cyberpunk",
        "Watercolor",
        "Pixel Art",
        "Oil Painting",
        "Fantasy"
    ]
)

width = st.sidebar.slider("Image Width", 256, 1024, 512, step=64)
height = st.sidebar.slider("Image Height", 256, 1024, 512, step=64)

magic_enhance = st.sidebar.checkbox("✨ Enable Magic Enhance")

# -----------------------------
# Prompt
# -----------------------------
prompt = st.text_input("Enter your image prompt")

generate = st.button("🎨 Generate Image")
surprise = st.button("🎲 Surprise Me!")

# -----------------------------
# Surprise Prompts
# -----------------------------
surprise_prompts = [
    "An astronaut riding a horse on Mars",
    "A cyberpunk street food vendor in Tokyo",
    "A dragon reading books in a library",
    "A floating castle above the clouds",
    "A futuristic underwater city"
]

# -----------------------------
# Function
# -----------------------------
def generate_image(final_prompt):

    encoded_prompt = quote(final_prompt)

    url = (
        f"https://image.pollinations.ai/prompt/{encoded_prompt}"
        f"?width={width}&height={height}"
    )

    st.image(url, caption="Generated Image", use_container_width=True)

    image = requests.get(url)

    st.download_button(
        "⬇️ Download Image",
        image.content,
        file_name=f"{art_style.lower()}_image.png",
        mime="image/png"
    )

# -----------------------------
# Generate
# -----------------------------
if generate:

    if prompt.strip() == "":
        st.warning("Please enter a prompt.")
    else:

        full_prompt = f"{prompt}, {art_style} style"

        if magic_enhance:
            full_prompt += ", masterpiece, 8k resolution, highly detailed, trending on artstation, unreal engine 5 render"

        with st.spinner("Generating Image..."):
            generate_image(full_prompt)

# -----------------------------
# Surprise
# -----------------------------
if surprise:

    full_prompt = random.choice(surprise_prompts)

    if magic_enhance:
        full_prompt += ", masterpiece, 8k resolution, highly detailed, trending on artstation, unreal engine 5 render"

    with st.spinner("Generating Surprise Image..."):
        generate_image(full_prompt)