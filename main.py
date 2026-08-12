import streamlit as st

from config.settings import PAGE_TITLE, PAGE_ICON, APP_VERSION

from pages.dashboard import render_dashboard
from pages.price_analysis import render_price_analysis
from pages.price_trend import render_price_trend
from pages.data_management import render_data_management
from pages.settings import render_settings


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# SIDEBAR STYLE
# ============================================================

st.markdown(
    """
    <style>

    /* Sidebar width */
    section[data-testid="stSidebar"] {
        width: 270px !important;
    }

    /* Sidebar padding */
    section[data-testid="stSidebar"] > div {
        padding-top: 1.5rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    /* Navigation section */
    [data-testid="stSidebarNav"] {
        padding-top: 0.5rem;
    }

    /* Navigation links */
    [data-testid="stSidebarNav"] a {
        border-radius: 8px;
        margin-bottom: 4px;
    }

    /* Navigation link hover */
    [data-testid="stSidebarNav"] a:hover {
        background-color: rgba(128, 128, 128, 0.12);
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# NAVIGATION
# ============================================================

pages = {

    "MAIN": [
        st.Page(
            render_dashboard,
            title="Dashboard",
            icon="🏠",
            default=True
        ),
    ],

    "ANALYSIS": [
        st.Page(
            render_price_analysis,
            title="Price Analysis",
            icon="📊"
        ),

        st.Page(
            render_price_trend,
            title="Price Trend",
            icon="📈"
        ),
    ],

    "DATA": [
        st.Page(
            render_data_management,
            title="Data Management",
            icon="📋"
        ),
    ],

    "SYSTEM": [
        st.Page(
            render_settings,
            title="Settings",
            icon="⚙️"
        ),
    ],
}


# ============================================================
# RUN NAVIGATION
# ============================================================

pg = st.navigation(
    pages,
    position="sidebar",
    expanded=True
)

pg.run()


# ============================================================
# SIDEBAR FOOTER
# ============================================================

with st.sidebar:

    st.divider()

    st.caption("Price Dashboard")

    st.caption(f"Version {APP_VERSION}")