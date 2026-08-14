import hmac
import streamlit as st

from src.auth.config import (
    ADMIN_EMAIL,
    ADMIN_MOBILE,
    ADMIN_PASSWORD,
)


def logout():
    st.session_state["authenticated"] = False
    st.rerun()


def show_login():

    st.html("""
    <style>
        .login-wrapper {
            max-width: 560px;
            margin: 70px auto 25px;
            padding: 40px;
            border-radius: 24px;
            background: rgba(20, 25, 42, 0.96);
            border: 1px solid rgba(255,255,255,.12);
            box-shadow: 0 0 45px rgba(99,102,241,.25);
            animation: floatCard 4s ease-in-out infinite;
            text-align: center;
        }

        @keyframes floatCard {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-10px); }
        }

        .login-logo {
            width: 82px;
            height: 82px;
            margin: auto;
            border-radius: 22px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg,#6366f1,#06b6d4);
            color: white;
            font-size: 26px;
            font-weight: 900;
            box-shadow: 0 10px 30px rgba(99,102,241,.35);
        }

        .login-title {
            color: white;
            font-size: 38px;
            font-weight: 800;
            margin-top: 20px;
        }

        .login-subtitle {
            color: #94a3b8;
            font-size: 15px;
            margin-top: 5px;
        }

        .admin-badge {
            display: inline-block;
            margin-top: 20px;
            padding: 8px 18px;
            border-radius: 30px;
            background: rgba(99,102,241,.15);
            border: 1px solid rgba(99,102,241,.35);
            color: #a5b4fc;
            font-size: 13px;
            font-weight: 700;
        }

        .secure {
            text-align: center;
            color: #64748b;
            font-size: 12px;
            margin-top: 25px;
        }
    </style>

    <div class="login-wrapper">
        <div class="login-logo">IA</div>

        <div class="login-title">
            InvoiceAI
        </div>

        <div class="login-subtitle">
            Intelligent Invoice Processing
        </div>

        <div class="admin-badge">
            ADMIN ACCESS
        </div>
    </div>
    """)

    left, center, right = st.columns([1, 2, 1])

    with center:

        identifier = st.text_input(
            "Email or Mobile Number",
            placeholder="Enter admin email or mobile",
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter password",
        )

        login_clicked = st.button(
            "LOGIN",
            use_container_width=True,
            type="primary",
        )

        if login_clicked:

            valid_email = hmac.compare_digest(
                identifier.strip().lower(),
                ADMIN_EMAIL.lower(),
            )

            valid_mobile = hmac.compare_digest(
                identifier.strip(),
                ADMIN_MOBILE,
            )

            valid_password = hmac.compare_digest(
                password,
                ADMIN_PASSWORD,
            )

            if (valid_email or valid_mobile) and valid_password:
                st.session_state["authenticated"] = True
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid email/mobile or password.")

        st.caption("Secure Admin Portal | InvoiceAI 2026")


def require_admin_login():

    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False

    if not st.session_state["authenticated"]:
        show_login()
        st.stop()
