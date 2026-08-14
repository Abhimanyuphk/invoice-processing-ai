import streamlit as st
from pathlib import Path


def show_contact():

    st.markdown(
        """
        <style>
        .developer-heading {
            color: #166534 !important;
            font-size: 36px;
            font-weight: 800;
            margin-bottom: 8px;
        }

        .developer-subtitle {
            color: #111827 !important;
            font-size: 17px;
            margin-bottom: 20px;
        }

        .contact-bio,
        .contact-bio h2,
        .contact-bio p,
        .contact-bio div {
            color: #111827 !important;
        }

        .contact-heading {
            color: #166534 !important;
            font-size: 28px;
            font-weight: 800;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="developer-heading">Developer</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="developer-subtitle">Meet the developer behind InvoiceAI</div>',
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns([1, 2], gap="large")

    with col1:
        image_path = Path(__file__).parent / "assets" / "abhimanyu.jpg"

        if image_path.exists():
            st.image(str(image_path), width=280)
        else:
            st.info("Profile image not found.")

    with col2:
        st.markdown(
            """
            <div class="contact-bio">
                <h2>Abhimanyu Kumar</h2>
                <p><b>AI/ML Student | Founder @ Event Dev X</b></p>
                <p>🎓 Gulzar Group of Institutions (GGI)</p>
                <p>
                    AI/ML student passionate about Artificial Intelligence,
                    Machine Learning, Generative AI, automation and
                    emerging technologies.
                </p>
                <p>🚀 Founder @ Event Dev X - 8K+ Community</p>
                <p>☁️ Google Cloud Arcade Facilitator 2026</p>
                <p>👥 Community Builder</p>
                <p>💡 Tech Events | Hackathons | AI</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    # LinkedIn — unchanged
    st.link_button(
        "LinkedIn - Abhimanyu Kumar",
        "https://www.linkedin.com/in/abhimanyu143/",
        use_container_width=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            '<div class="contact-heading">Email</div>',
            unsafe_allow_html=True,
        )
        st.write("abhimanyu@eventdevx.com")

    with col2:
        st.markdown(
            '<div class="contact-heading">Mobile</div>',
            unsafe_allow_html=True,
        )
        st.markdown('<div style="color:#111827; font-size:18px; font-weight:500;">+91 9693771319</div>', unsafe_allow_html=True)

    st.divider()

    st.markdown(
        """
        <div style="text-align:center; margin-top:20px;">
            <div style="color:#ec4899; font-size:16px; font-weight:600;">
                Created by Abhimanyu Kumar | InvoiceAI
            </div>
            <div style="color:#ec4899; font-size:14px; margin-top:8px;">
                © 2026 InvoiceAI. All rights reserved.
            </div>
            <div style="color:#ec4899; font-size:15px; font-weight:800; margin-top:6px;">
                by EVENT DEV X
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

