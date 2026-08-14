import streamlit as st
import requests
import pandas as pd
import json
import time
from datetime import datetime
from contact import show_contact
from src.auth.login import require_admin_login, logout

# ============================================================
# CONFIG
# ============================================================

API_BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="InvoiceAI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
require_admin_login()

# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    /* ---------- GLOBAL ---------- */

    .stApp {
        background:
            radial-gradient(circle at 15% 10%, rgba(99,102,241,.10), transparent 28%),
            radial-gradient(circle at 85% 20%, rgba(14,165,233,.08), transparent 25%),
            #f8fafc;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        max-width: 1400px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    /* ---------- SIDEBAR ---------- */

    section[data-testid="stSidebar"] {
        background: #0f172a;
        border-right: 1px solid rgba(255,255,255,.08);
    }

    section[data-testid="stSidebar"] * {
        color: #e2e8f0;
    }

    .brand {
        padding: 8px 5px 25px 5px;
    }

    .brand-title {
        font-size: 25px;
        font-weight: 800;
        color: white;
        letter-spacing: -0.7px;
    }

    .brand-subtitle {
        color: #94a3b8;
        font-size: 12px;
        margin-top: 3px;
    }

    .sidebar-card {
        background: rgba(255,255,255,.05);
        border: 1px solid rgba(255,255,255,.08);
        border-radius: 14px;
        padding: 14px;
        margin-top: 20px;
    }

    /* ---------- HEADER ---------- */

    .hero {
        background: linear-gradient(
            135deg,
            #111827 0%,
            #1e293b 50%,
            #312e81 100%
        );
        border-radius: 24px;
        padding: 34px 38px;
        color: white;
        margin-bottom: 28px;
        box-shadow: 0 20px 50px rgba(15,23,42,.15);
    }

    .hero-title {
        font-size: 38px;
        font-weight: 800;
        letter-spacing: -1.2px;
        margin-bottom: 8px;
    }

    .hero-text {
        color: #cbd5e1;
        font-size: 16px;
        max-width: 700px;
        line-height: 1.6;
    }

    .badge {
        display: inline-block;
        background: rgba(255,255,255,.10);
        border: 1px solid rgba(255,255,255,.15);
        padding: 6px 12px;
        border-radius: 999px;
        font-size: 12px;
        margin-bottom: 16px;
    }

    /* ---------- CARDS ---------- */

    .metric-card {
        background: white;
        border: 1px solid #e2e8f0;
        border-radius: 18px;
        padding: 20px;
        box-shadow: 0 8px 25px rgba(15,23,42,.05);
        min-height: 110px;
    }

    .metric-label {
        color: #64748b;
        font-size: 13px;
        margin-bottom: 8px;
    }

    .metric-value {
        color: #0f172a;
        font-size: 27px;
        font-weight: 800;
    }

    .section-title {
        font-size: 22px;
        font-weight: 750;
        color: #0f172a;
        margin: 30px 0 14px;
    }

    /* ---------- UPLOAD ---------- */

    .upload-card {
        background: white;
        border: 2px dashed #cbd5e1;
        border-radius: 22px;
        padding: 24px;
        text-align: center;
        box-shadow: 0 10px 30px rgba(15,23,42,.04);
    }

    .upload-icon {
        font-size: 42px;
        margin-bottom: 8px;
    }

    .upload-title {
        font-size: 20px;
        font-weight: 750;
        color: #0f172a;
    }

    .upload-subtitle {
        color: #64748b;
        font-size: 13px;
        margin-top: 5px;
    }

    /* ---------- RESULT ---------- */

    .result-card {
        background: white;
        border: 1px solid #e2e8f0;
        border-radius: 18px;
        padding: 22px;
        margin-bottom: 18px;
        box-shadow: 0 8px 25px rgba(15,23,42,.05);
    }

    .result-header {
        font-size: 18px;
        font-weight: 750;
        color: #0f172a;
        margin-bottom: 14px;
    }

    .field-label {
        color: #64748b;
        font-size: 12px;
        margin-bottom: 4px;
    }

    .field-value {
        color: #0f172a;
        font-size: 15px;
        font-weight: 650;
    }

    /* ---------- STATUS ---------- */

    .status-online {
        color: #16a34a;
        font-weight: 700;
    }

    .status-offline {
        color: #dc2626;
        font-weight: 700;
    }

    /* ---------- FOOTER ---------- */

    .footer {
        text-align: center;
        color: #94a3b8;
        font-size: 12px;
        padding-top: 35px;
    }

    /* ---------- BUTTON ---------- */

    .stButton > button {
        border-radius: 12px;
        min-height: 45px;
        font-weight: 700;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# SESSION STATE
# ============================================================

if "processing_history" not in st.session_state:
    st.session_state.processing_history = []

if "current_result" not in st.session_state:
    st.session_state.current_result = None


# ============================================================
# API HELPERS
# ============================================================

def check_api_health():
    try:
        response = requests.get(
            f"{API_BASE_URL}/",
            timeout=5,
        )

        if response.status_code == 200:
            return True, response.json()

        return False, None

    except Exception as exc:
        return False, str(exc)


def process_invoice(file):
    try:
        files = {
            "file": (
                file.name,
                file.getvalue(),
                file.type or "application/octet-stream",
            )
        }

        response = requests.post(
            f"{API_BASE_URL}/process-invoice",
            files=files,
            timeout=120,
        )

        try:
            data = response.json()
        except Exception:
            data = {"message": response.text}

        return response.status_code == 200, data

    except requests.exceptions.Timeout:
        return False, {
            "message": "Request timed out. Please try again."
        }

    except requests.exceptions.ConnectionError:
        return False, {
            "message": "Cannot connect to InvoiceAI backend."
        }

    except Exception as exc:
        return False, {
            "message": str(exc)
        }


# ============================================================
# DATA HELPERS
# ============================================================

def safe_value(value, default="—"):
    if value is None:
        return default

    if isinstance(value, str) and not value.strip():
        return default

    return value


def flatten_dict(data, prefix=""):
    rows = []

    if not isinstance(data, dict):
        return rows

    for key, value in data.items():

        label = f"{prefix} {key}".strip()

        if isinstance(value, dict):
            rows.extend(
                flatten_dict(
                    value,
                    label,
                )
            )

        elif isinstance(value, list):

            if all(isinstance(item, dict) for item in value):
                for index, item in enumerate(value):
                    rows.extend(
                        flatten_dict(
                            item,
                            f"{label} {index + 1}",
                        )
                    )
            else:
                rows.append(
                    {
                        "Field": label,
                        "Value": ", ".join(
                            map(str, value)
                        ),
                    }
                )

        else:
            rows.append(
                {
                    "Field": label,
                    "Value": safe_value(value),
                }
            )

    return rows


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="brand">
            <div class="brand-title">📄 InvoiceAI</div>
            <div class="brand-subtitle">
                Intelligent invoice processing
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    page = st.radio(
    "Navigation",
    [
        "Dashboard",
        "Invoice Processor",
        "History",
        "Contact",
    ],label_visibility="collapsed",
    )

    st.markdown("---")

    online, health = check_api_health()

    if online:
        st.markdown(
            '<span class="status-online">● API Connected</span>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<span class="status-offline">● API Offline</span>',
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="sidebar-card">
            <b>Supported files</b><br><br>
            PDF<br>
            PNG<br>
            JPG / JPEG<br>
            TIFF<br>
            GIF
            <br><br>
            <small>Maximum size: 10 MB</small>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="sidebar-card">
            <b>Powered by</b><br><br>
            Google Document AI<br>
            FastAPI<br>
            Python
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# DASHBOARD
# ============================================================

if page == "Dashboard":

    st.markdown(
        """
        <div class="hero">
            <div class="badge">AI-POWERED DOCUMENT AUTOMATION</div>
            <div class="hero-title">
                Turn invoices into structured data.
            </div>
            <div class="hero-text">
                Upload an invoice and let InvoiceAI extract important
                information automatically using intelligent document
                processing.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    total_processed = len(
        st.session_state.processing_history
    )

    successful = sum(
        1
        for item in st.session_state.processing_history
        if item.get("success")
    )

    failed = total_processed - successful

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Invoices Processed</div>
                <div class="metric-value">{total_processed}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Successful</div>
                <div class="metric-value">{successful}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Failed</div>
                <div class="metric-value">{failed}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col4:
        status = "Online" if online else "Offline"

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Backend Status</div>
                <div class="metric-value">{status}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="section-title">Quick Start</div>',
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
            <div class="result-card">
                <div class="result-header">
                    🚀 Process an Invoice
                </div>
                Upload an invoice and automatically extract
                vendor details, dates, totals and other
                structured information.
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.button(
            "Open Invoice Processor",
            use_container_width=True,
        ):
            st.session_state["navigate_processor"] = True
            st.rerun()

    with col2:

        st.markdown(
            """
            <div class="result-card">
                <div class="result-header">
                    📊 View Processing History
                </div>
                Review invoices processed during this
                session and inspect their results.
            </div>
            """,
            unsafe_allow_html=True,
        )


# ============================================================
# INVOICE PROCESSOR
# ============================================================

elif page == "Invoice Processor":

    st.markdown(
        """
        <div class="hero">
            <div class="badge">INVOICE PROCESSOR</div>
            <div class="hero-title">
                Upload your invoice
            </div>
            <div class="hero-text">
                Our AI will analyze the document and extract
                structured invoice information automatically.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="upload-card">
            <div class="upload-icon">📤</div>
            <div class="upload-title">
                Drop your invoice here
            </div>
            <div class="upload-subtitle">
                PDF, PNG, JPG, JPEG, TIFF or GIF · Max 10 MB
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")

    uploaded_file = st.file_uploader(
        "Choose invoice",
        type=[
            "pdf",
            "png",
            "jpg",
            "jpeg",
            "tiff",
            "gif",
        ],
        label_visibility="collapsed",
    )

    if uploaded_file:

        file_size_mb = uploaded_file.size / (
            1024 * 1024
        )

        col1, col2 = st.columns([3, 1])

        with col1:
            st.success(
                f"✓ {uploaded_file.name} selected"
            )

        with col2:
            st.info(
                f"{file_size_mb:.2f} MB"
            )

        if file_size_mb > 10:
            st.error(
                "File is larger than the 10 MB limit."
            )
            st.stop()

        st.markdown("")

        if st.button(
            "✨ Process Invoice",
            type="primary",
            use_container_width=True,
        ):

            progress = st.progress(0)

            status_box = st.empty()

            status_box.info(
                "Uploading invoice..."
            )
            progress.progress(20)

            time.sleep(0.3)

            status_box.info(
                "Sending document to AI processor..."
            )
            progress.progress(45)

            success, result = process_invoice(
                uploaded_file
            )

            progress.progress(100)

            if success:

                st.session_state.current_result = result

                st.session_state.processing_history.append(
                    {
                        "filename": uploaded_file.name,
                        "time": datetime.now().strftime(
                            "%d %b %Y, %I:%M %p"
                        ),
                        "success": result.get(
                            "success",
                            True,
                        ),
                        "result": result,
                    }
                )

                if result.get("success"):

                    status_box.success(
                        "Invoice processed successfully."
                    )

                    st.balloons()

                else:

                    status_box.warning(
                        "Request completed, but invoice processing failed."
                    )

            else:

                status_box.error(
                    "Invoice processing request failed."
                )

                st.session_state.processing_history.append(
                    {
                        "filename": uploaded_file.name,
                        "time": datetime.now().strftime(
                            "%d %b %Y, %I:%M %p"
                        ),
                        "success": False,
                        "result": result,
                    }
                )

    # --------------------------------------------------------
    # RESULTS
    # --------------------------------------------------------

    result = st.session_state.current_result

    if result:

        st.markdown(
            '<div class="section-title">Processing Result</div>',
            unsafe_allow_html=True,
        )

        if not result.get("success"):

            st.error(
                result.get(
                    "message",
                    "Processing failed.",
                )
            )

            st.code(
                json.dumps(
                    result,
                    indent=2,
                    default=str,
                ),
                language="json",
            )

        else:

            extracted = result.get(
                "extracted_data"
            ) or {}

            confidence = result.get(
                "confidence_scores"
            ) or {}

            processing_time = result.get(
                "processing_time"
            )

            # Summary cards

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown(
                    f"""
                    <div class="metric-card">
                        <div class="metric-label">
                            Processing Status
                        </div>
                        <div class="metric-value">
                            ✓ Complete
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            with col2:
                value = (
                    f"{processing_time:.2f}s"
                    if isinstance(
                        processing_time,
                        (int, float),
                    )
                    else safe_value(
                        processing_time
                    )
                )

                st.markdown(
                    f"""
                    <div class="metric-card">
                        <div class="metric-label">
                            Processing Time
                        </div>
                        <div class="metric-value">
                            {value}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            with col3:

                if confidence:

                    numeric_scores = [
                        float(v)
                        for v in confidence.values()
                        if isinstance(
                            v,
                            (int, float),
                        )
                    ]

                    avg = (
                        sum(numeric_scores)
                        / len(numeric_scores)
                        if numeric_scores
                        else 0
                    )

                    if avg <= 1:
                        avg *= 100

                    confidence_text = (
                        f"{avg:.1f}%"
                    )

                else:
                    confidence_text = "—"

                st.markdown(
                    f"""
                    <div class="metric-card">
                        <div class="metric-label">
                            Average Confidence
                        </div>
                        <div class="metric-value">
                            {confidence_text}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            # Extracted data

            st.markdown(
                '<div class="section-title">Extracted Information</div>',
                unsafe_allow_html=True,
            )

            rows = flatten_dict(
                extracted
            )

            if rows:

                df = pd.DataFrame(rows)

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True,
                )

            else:

                st.info(
                    "No structured data was returned."
                )

            # Confidence

            if confidence:

                st.markdown(
                    '<div class="section-title">Confidence Scores</div>',
                    unsafe_allow_html=True,
                )

                confidence_rows = []

                for key, value in confidence.items():

                    try:
                        score = float(value)

                        if score <= 1:
                            score *= 100

                        confidence_rows.append(
                            {
                                "Field": key,
                                "Confidence": round(
                                    score,
                                    2,
                                ),
                            }
                        )

                    except Exception:
                        pass

                if confidence_rows:

                    confidence_df = pd.DataFrame(
                        confidence_rows
                    )

                    st.dataframe(
                        confidence_df,
                        use_container_width=True,
                        hide_index=True,
                    )

                    st.bar_chart(
                        confidence_df.set_index(
                            "Field"
                        )
                    )

            # Raw JSON

            with st.expander(
                "🔍 View Raw API Response"
            ):

                st.code(
                    json.dumps(
                        result,
                        indent=2,
                        default=str,
                    ),
                    language="json",
                )


# ============================================================
# HISTORY
# ============================================================

elif page == "History":

    st.markdown(
        """
        <div class="hero">
            <div class="badge">PROCESSING HISTORY</div>
            <div class="hero-title">
                Your recent invoices
            </div>
            <div class="hero-text">
                Review invoice processing activity from
                this session.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    history = (
        st.session_state.processing_history
    )

    if not history:

        st.info(
            "No invoices processed yet."
        )

    else:

        for index, item in enumerate(
            reversed(history)
        ):

            result = item.get(
                "result",
                {},
            )

            success = item.get(
                "success",
                False,
            )

            status = (
                "✅ Successful"
                if success
                else "❌ Failed"
            )

            with st.expander(
                f"{status}  •  {item.get('filename', 'Invoice')}"
            ):

                col1, col2 = st.columns(2)

                with col1:
                    st.write(
                        "**File:**",
                        item.get(
                            "filename",
                            "—",
                        ),
                    )

                with col2:
                    st.write(
                        "**Processed:**",
                        item.get(
                            "time",
                            "—",
                        ),
                    )

                st.json(
                    result
                )

        if st.button(
            "Clear History",
            use_container_width=True,
        ):

            st.session_state.processing_history = []

            st.session_state.current_result = None

            st.rerun()


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        InvoiceAI · Intelligent Invoice Processing
        <br>
        FastAPI · Google Document AI · Streamlit
    </div>
    """,
    unsafe_allow_html=True,
)




# ============================================================
# CONTACT
# ============================================================

if page == "Contact":
    show_contact()







