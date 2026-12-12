import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import time
import textwrap

from PIL import Image
from io import BytesIO

from encryption import encrypt_image
from decryption import decrypt_image


# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="CipherVision | Image Security",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)


# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background-color: #111c32;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

h1, h2, h3 {
    color: #ffffff !important;
}

p, label {
    color: #cbd5e1;
}

.hero {
    background: linear-gradient(
        120deg,
        #172554,
        #1e40af,
        #312e81
    );

    padding: 35px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 25px;
    border: 1px solid #334155;
}

.hero h1 {
    font-size: 38px;
    color: white !important;
}

.hero p {
    font-size: 17px;
    color: #dbeafe;
}

.card {
    background: #17243b;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #334155;
    margin-bottom: 15px;
}

.card h3 {
    color: #60a5fa !important;
}

.stButton button {
    background: linear-gradient(
        90deg,
        #2563eb,
        #4f46e5
    );

    color: white;
    border: none;
    border-radius: 10px;
    height: 45px;
    font-weight: bold;
    width: 100%;
}

.stButton button:hover {
    background: #1d4ed8;
    color: white;
}

div[data-testid="stMetric"] {
    background: #17243b;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #334155;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 20px;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------
# SESSION STATE
# -----------------------------------

defaults = {
    "original": None,
    "encrypted": None,
    "decrypted": None,
    "encrypt_time": 0,
    "decrypt_time": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# -----------------------------------
# SIDEBAR
# -----------------------------------

st.sidebar.markdown(
    "<h2 style='text-align:center;'>🔐 CipherVision</h2>",
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Home",
        "🔒 Encrypt Image",
        "🔓 Decrypt Image",
        "📊 Image Analysis",
        "ℹ️ About Project"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    ### SYSTEM STATUS

    🟢 Application Active

    🔐 Image Processing Ready

    ⚡ Encryption Engine Ready
    """
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "CipherVision | Academic Project"
)

# -----------------------------------
# HOME PAGE
# -----------------------------------
# -----------------------------------
# HOME PAGE
# -----------------------------------

if page == "🏠 Home":

    # Main Heading
    st.title("🔐 CIPHERVISION")

    st.subheader("CHAOS-BASED IMAGE ENCRYPTION")

    st.write("Using Tent Map and Pixel Shuffling")

    st.markdown("---")

    # Welcome Section
    st.header("Welcome to CipherVision")

    st.write(
        "An Image Encryption and Decryption System "
        "designed to explore image security and pixel transformation."
    )

    st.markdown("---")

    # Features Section
    st.header("SYSTEM FEATURES")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            "🔒 IMAGE ENCRYPTION\n\n"
            "Transform original images into encrypted images."
        )

    with col2:
        st.success(
            "🔓 IMAGE DECRYPTION\n\n"
            "Restore encrypted images using the correct secret key."
        )

    with col3:
        st.warning(
            "📊 IMAGE ANALYSIS\n\n"
            "Examine image histograms and statistical properties."
        )

    st.markdown("---")

    # Navigation Instruction
    st.header("GET STARTED")

    st.write(
        "Choose an operation from the navigation menu "
        "on the left side."
    )

   

   

# -----------------------------------
# ENCRYPTION PAGE
# -----------------------------------

elif page == "🔒 Encrypt Image":

    st.title("🔒 Image Encryption")

    st.write(
        "Upload an image and provide a secret key "
        "to perform image encryption."
    )

    uploaded = st.file_uploader(
        "Choose Original Image",
        type=["png", "jpg", "jpeg"],
        key="encrypt_upload"
    )

    key = st.text_input(
        "Enter Secret Encryption Key",
        type="password",
        key="encrypt_key"
    )

    if uploaded:

        image = Image.open(uploaded).convert("RGB")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### ORIGINAL IMAGE")

            st.image(
                image,
                use_container_width=True
            )

        with col2:

            st.markdown("### IMAGE INFORMATION")

            st.metric(
                "Image Width",
                f"{image.width} px"
            )

            st.metric(
                "Image Height",
                f"{image.height} px"
            )

            st.metric(
                "Color Mode",
                "RGB"
            )

        if st.button("🔐 ENCRYPT IMAGE"):

            if not key:

                st.error("Please enter an encryption key.")

            else:

                start = time.perf_counter()

                encrypted = encrypt_image(
                    image,
                    key
                )

                end = time.perf_counter()

                st.session_state.original = np.array(image)

                st.session_state.encrypted = encrypted

                st.session_state.encrypt_time = end - start

                st.success(
                    "Image encrypted successfully!"
                )

    if st.session_state.encrypted is not None:

        st.markdown("---")

        st.markdown("## ENCRYPTION RESULT")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### Original")

            st.image(
                st.session_state.original,
                use_container_width=True
            )

        with col2:

            st.markdown("### Encrypted")

            st.image(
                st.session_state.encrypted,
                use_container_width=True
            )

        st.metric(
            "Encryption Execution Time",
            f"{st.session_state.encrypt_time:.6f} seconds"
        )

        buffer = BytesIO()

        Image.fromarray(
            st.session_state.encrypted
        ).save(buffer, format="PNG")

        st.download_button(
            "📥 DOWNLOAD ENCRYPTED IMAGE",
            data=buffer.getvalue(),
            file_name="encrypted_image.png",
            mime="image/png"
        )


# -----------------------------------
# DECRYPTION PAGE
# -----------------------------------

elif page == "🔓 Decrypt Image":

    st.title("🔓 Image Decryption")

    st.write(
        "Upload an encrypted PNG image and enter "
        "the same secret key used during encryption."
    )

    uploaded = st.file_uploader(
        "Upload Encrypted Image",
        type=["png"],
        key="decrypt_upload"
    )

    key = st.text_input(
        "Enter Decryption Key",
        type="password",
        key="decrypt_key"
    )

    if uploaded:

        encrypted_image = Image.open(
            uploaded
        ).convert("RGB")

        st.markdown("### ENCRYPTED IMAGE")

        st.image(
            encrypted_image,
            width=450
        )

        if st.button("🔓 DECRYPT IMAGE"):

            if not key:

                st.error("Please enter the decryption key.")

            else:

                start = time.perf_counter()

                decrypted = decrypt_image(
                    encrypted_image,
                    key
                )

                end = time.perf_counter()

                st.session_state.decrypted = decrypted

                st.session_state.decrypt_time = end - start

                st.success(
                    "Decryption process completed!"
                )

    if st.session_state.decrypted is not None:

        st.markdown("---")

        st.markdown("## DECRYPTION RESULT")

        st.image(
            st.session_state.decrypted,
            use_container_width=True
        )

        st.metric(
            "Decryption Execution Time",
            f"{st.session_state.decrypt_time:.6f} seconds"
        )

        buffer = BytesIO()

        Image.fromarray(
            st.session_state.decrypted
        ).save(buffer, format="PNG")

        st.download_button(
            "📥 DOWNLOAD DECRYPTED IMAGE",
            data=buffer.getvalue(),
            file_name="decrypted_image.png",
            mime="image/png"
        )


# -----------------------------------
# IMAGE ANALYSIS PAGE
# -----------------------------------

elif page == "📊 Image Analysis":

    st.title("📊 Image Analysis Dashboard")

    if (
        st.session_state.original is not None
        and st.session_state.encrypted is not None
    ):

        original = st.session_state.original

        encrypted = st.session_state.encrypted

        def calculate_entropy(image):

            histogram = np.bincount(
                image.flatten(),
                minlength=256
            )

            probabilities = histogram / histogram.sum()

            probabilities = probabilities[
                probabilities > 0
            ]

            return -np.sum(
                probabilities * np.log2(probabilities)
            )

        original_entropy = calculate_entropy(original)

        encrypted_entropy = calculate_entropy(encrypted)

        st.markdown("## STATISTICAL RESULTS")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Original Entropy",
            f"{original_entropy:.4f}"
        )

        c2.metric(
            "Encrypted Entropy",
            f"{encrypted_entropy:.4f}"
        )

        c3.metric(
            "Encryption Time",
            f"{st.session_state.encrypt_time:.5f} s"
        )

        st.markdown("---")

        st.markdown("## IMAGE COMPARISON")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### ORIGINAL IMAGE")

            st.image(
                original,
                use_container_width=True
            )

        with col2:

            st.markdown("### ENCRYPTED IMAGE")

            st.image(
                encrypted,
                use_container_width=True
            )

        st.markdown("---")

        st.markdown("## HISTOGRAM ANALYSIS")

        channel_names = [
            "Red",
            "Green",
            "Blue"
        ]

        fig, axes = plt.subplots(
            1, 2,
            figsize=(14, 4)
        )

        for i, color in enumerate(
            ["red", "green", "blue"]
        ):

            axes[0].hist(
                original[:, :, i].flatten(),
                bins=256,
                alpha=0.4,
                color=color,
                label=channel_names[i]
            )

            axes[1].hist(
                encrypted[:, :, i].flatten(),
                bins=256,
                alpha=0.4,
                color=color,
                label=channel_names[i]
            )

        axes[0].set_title("Original Image Histogram")

        axes[1].set_title("Encrypted Image Histogram")

        axes[0].legend()

        axes[1].legend()

        st.pyplot(fig)

    else:

        st.warning(
            "Please encrypt an image first to view analysis."
        )


# -----------------------------------
# ABOUT PAGE
# -----------------------------------

elif page == "ℹ️ About Project":

    st.title("ℹ️ About CipherVision")

    st.markdown("""
    <div class="card">

    <h3>PROJECT TITLE</h3>

    A Simple Chaos Based Image Encryption Scheme
    Using Tent Map and Pixel Shuffling

    </div>
    """, unsafe_allow_html=True)

    st.markdown("## PROJECT OBJECTIVES")

    st.write("""
    - Develop an image encryption and decryption system.
    - Experiment with chaotic sequence generation.
    - Perform pixel permutation.
    - Implement pixel value diffusion.
    - Evaluate image statistical properties.
    """)

    st.markdown("## TECHNOLOGIES USED")

    st.write("""
    - Python
    - Streamlit
    - NumPy
    - Pillow
    - Matplotlib
    """)

    st.markdown("## ALGORITHM WORKFLOW")

    st.markdown("""
    <div class="card">

    Image Acquisition

    ⬇

    Chaotic Sequence Generation

    ⬇

    Pixel Permutation

    ⬇

    Pixel Value Diffusion

    ⬇

    Encrypted Image

    </div>
    """, unsafe_allow_html=True)


