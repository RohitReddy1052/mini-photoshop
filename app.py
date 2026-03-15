import streamlit as st
from PIL import Image, ImageEnhance, ImageFilter

# --- THE NINJA TRICK --- (Hides the Streamlit menu)
hide_menu_style = """
        <style>
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}
        </style>
        """
st.markdown(hide_menu_style, unsafe_allow_html=True)
# -----------------------

st.title("My Mini-Photoshop 📸")
st.write("Upload a photo and let's mess with the pixels using Python!")

# 1. Create a box for the user to upload an image
uploaded_file = st.file_uploader("Drop a photo here...", type=["jpg", "png", "jpeg"])

# 2. Only run the editing code IF an image is actually uploaded
if uploaded_file is not None:
    
    # Open the image using the Pillow library
    image = Image.open(uploaded_file)
    
    st.subheader("Original Image")
    st.image(image, use_container_width=True)
    
    st.divider() # Draws a nice clean line
    
    # 3. Create sliders for our editing tools
    st.subheader("Edit Controls 🎛️")
    
    # Sliders take 3 numbers: Minimum, Maximum, and Default Starting Value
    brightness = st.slider("Brightness", 0.1, 3.0, 1.0) 
    contrast = st.slider("Contrast", 0.1, 3.0, 1.0)
    blur_amount = st.slider("Blur", 0, 10, 0)
    
    # 4. Apply the edits based on the sliders!
    edited_image = image # Start with the original
    
    # Apply Brightness
    bright_enhancer = ImageEnhance.Brightness(edited_image)
    edited_image = bright_enhancer.enhance(brightness)
    
    # Apply Contrast
    contrast_enhancer = ImageEnhance.Contrast(edited_image)
    edited_image = contrast_enhancer.enhance(contrast)
    
    # Apply Blur (only if slider is greater than 0)
    if blur_amount > 0:
        edited_image = edited_image.filter(ImageFilter.GaussianBlur(blur_amount))
        
    # 5. Show the final masterpiece
    st.divider()
    st.subheader("Edited Image ✨")
    st.image(edited_image, use_container_width=True)

# --- FOOTER ---
st.markdown("---") # This draws a clean line across the screen
st.markdown(
    "<p style='text-align: center; color: grey; font-size: 16px;'>Created by Rohit Reddy🚀</p>", 
    unsafe_allow_html=True
)