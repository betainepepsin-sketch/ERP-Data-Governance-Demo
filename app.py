
import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path
import base64

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="T100 Enterprise ERP System",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# 2. BACKGROUND IMAGE LOADER
# ============================================================

BG_PATH = Path(__file__).parent / "assets" / "bg-dock.webp"

BACKGROUND_FALLBACK = """
    linear-gradient(
        135deg,
        #080d16 0%,
        #101c2c 50%,
        #080d16 100%
    )
"""

if BG_PATH.is_file():
    try:
        image_bytes = BG_PATH.read_bytes()
        image_base64 = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        BACKGROUND_CSS = f"""
            linear-gradient(
                rgba(5, 10, 18, 0.58),
                rgba(5, 10, 18, 0.76)
            ),
            url("data:image/webp;base64,{image_base64}")
        """

    except OSError:
        BACKGROUND_CSS = BACKGROUND_FALLBACK
else:
    BACKGROUND_CSS = BACKGROUND_FALLBACK

# ============================================================
# 3. GLOBAL CONSTANTS
# ============================================================

DEPT_MASTER = [
    "資材部 (INV)",
    "採購部 (PUR)",
    "生管部 (PMC)",
    "銷售部 (SAL)",
    "製造部 (MFG)",
    "品管部 (QC)",
    "研發部 (R&D)",
    "財務部 (FIN)",
    "管理部 (ADM)",
    "會計部 (ACC)",
    "總經理室 (GM)",
    "資訊部 (MIS)",
]


def get_dt(d=0):
    return (
        datetime.now() + timedelta(days=d)
    ).strftime("%Y-%m-%d %H:%M")


# ============================================================
# 4. GLOBAL SEARCH
# ============================================================

def render_table(rows, search_text=""):
    df = pd.DataFrame(rows)

    if search_text.strip():
        keyword = search_text.strip().casefold()

        mask = df.astype(str).apply(
            lambda column: column.str.casefold().str.contains(
                keyword,
                regex=False,
                na=False
            )
        ).any(axis=1)

        df = df.loc[mask]

    st.data_editor(
        df,
        use_container_width=True,
        hide_index=True,
        key=f"editor_{len(rows)}_{len(df.columns)}_{tuple(df.columns)}",
    )


# ============================================================
# 5. SINGLE GLOBAL CSS BLOCK
# ============================================================

st.markdown(
    f"""
    <style>

    :root {{
        --bg-main: #080d16;
        --bg-panel: rgba(8, 16, 29, 0.91);
        --bg-card: rgba(13, 26, 43, 0.94);

        --cyan: #4ab1ff;
        --orange: #ff8e40;

        --border-cyan: rgba(74, 177, 255, 0.42);
        --border-orange: rgba(255, 142, 64, 0.28);

        --text-main: #edf5ff;
        --text-secondary: #b5c7dc;
    }}

    /* ==========================================
       BASE LAYERS
       ========================================== */

    html,
    body,
    [data-testid="stApp"],
    .stApp {{
        background: #080d16 !important;
        color: var(--text-main) !important;
    }}

    [data-testid="stAppViewContainer"] {{
        position: relative !important;
        isolation: isolate;

        background: transparent !important;
        background-color: transparent !important;
    }}

    /*
       Fixed background layer.
       The image is rendered independently from
       Streamlit's main content and header layers.
    */

    [data-testid="stAppViewContainer"]::before {{
        content: "";
        position: fixed;
        inset: 0;

        width: 100%;
        height: 100%;

        z-index: 0;
        pointer-events: none;

        background-image: {BACKGROUND_CSS} !important;

        background-size: cover !important;
        background-position: center center !important;
        background-repeat: no-repeat !important;

        /* Fixed pseudo-element also works as a
           fallback when fixed attachment is unsupported. */

        background-attachment: fixed;

        transform: translateZ(0);
    }}

    /*
       Keep actual Streamlit content above the background.
    */

    [data-testid="stAppViewContainer"] > header {{
        position: relative;
        z-index: 3;
        background: rgba(8, 13, 22, 0.45) !important;
    }}

    [data-testid="stMain"] {{
        position: relative;
        z-index: 1;

        background: transparent !important;
    }}

    [data-testid="stMainBlockContainer"] {{
        position: relative;
        z-index: 1;

        background:
            linear-gradient(
                135deg,
                rgba(8, 16, 29, 0.91),
                rgba(10, 20, 34, 0.86)
            ) !important;

        border: 1px solid rgba(74, 177, 255, 0.32);
        border-radius: 12px;

        padding: 2rem 1.5rem !important;

        box-shadow:
            0 0 24px rgba(74, 177, 255, 0.09),
            0 0 28px rgba(255, 142, 64, 0.045),
            inset 0 0 25px rgba(74, 177, 255, 0.025);

        backdrop-filter: blur(7px);
        -webkit-backdrop-filter: blur(7px);
    }}

    /* ==========================================
       INDUSTRIAL GRID
       ========================================== */

    [data-testid="stAppViewContainer"]::after {{
        content: "";
        position: fixed;
        inset: 0;

        z-index: 0;
        pointer-events: none;

        background-image:
            linear-gradient(
                rgba(74, 177, 255, 0.025) 1px,
                transparent 1px
            ),
            linear-gradient(
                90deg,
                rgba(74, 177, 255, 0.025) 1px,
                transparent 1px
            );

        background-size: 45px 45px;
    }}

    /* ==========================================
       TYPOGRAPHY
       ========================================== */

    html,
    body,
    p,
    label,
    li,
    [data-testid="stMarkdownContainer"] {{
        color: var(--text-main);
    }}

    h1,
    h2,
    h3,
    h4 {{
        color: #edf6ff !important;
        letter-spacing: 0.4px;
    }}

    h1 {{
        font-weight: 800 !important;

        text-shadow:
            0 0 18px rgba(74, 177, 255, 0.20);
    }}

    /* ==========================================
       SIDEBAR TERMINAL
       ========================================== */

    [data-testid="stSidebar"] {{
        position: relative;
        z-index: 4;

        background:
            linear-gradient(
                180deg,
                rgba(10, 20, 34, 0.98),
                rgba(5, 10, 18, 0.99)
            ) !important;

        border-right: 1px solid var(--border-cyan);

        box-shadow:
            4px 0 22px rgba(74, 177, 255, 0.10),
            3px 0 18px rgba(255, 142, 64, 0.045);
    }}

    [data-testid="stSidebar"] > div:first-child {{
        background: transparent !important;
    }}

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {{
        color: #e8f5ff !important;
    }}

    [data-testid="stSidebar"] hr {{
        border-color: rgba(74, 177, 255, 0.25) !important;
    }}

    [data-testid="stSidebar"] [data-testid="stAlert"] {{
        background: rgba(74, 177, 255, 0.09) !important;

        border: 1px solid rgba(74, 177, 255, 0.32) !important;
        border-left: 3px solid var(--cyan) !important;

        box-shadow:
            0 0 14px rgba(74, 177, 255, 0.08);

        border-radius: 7px !important;
    }}

    /* ==========================================
       INPUTS AND SELECTBOXES
       ========================================== */

    input,
    textarea,
    [data-baseweb="select"] > div {{
        background-color: #111e2e !important;
        color: var(--text-main) !important;

        border-color: rgba(100, 157, 205, 0.38) !important;
        border-radius: 6px !important;
    }}

    input:focus,
    textarea:focus {{
        border-color: var(--cyan) !important;

        box-shadow:
            0 0 0 1px rgba(74, 177, 255, 0.30),
            0 0 12px rgba(74, 177, 255, 0.12) !important;
    }}

    [data-baseweb="select"] span {{
        color: var(--text-main) !important;
    }}

    [data-baseweb="popover"],
    [data-baseweb="menu"] {{
        background: #101b2a !important;
        border: 1px solid var(--border-cyan) !important;
    }}

    [role="option"] {{
        color: var(--text-main) !important;
    }}

    [role="option"]:hover {{
        background: rgba(74, 177, 255, 0.16) !important;
    }}

    /* ==========================================
       TABS
       ========================================== */

    [data-testid="stTabs"] {{
        margin-top: 0.8rem;
    }}

    [data-testid="stTabs"] [data-baseweb="tab-list"] {{
        gap: 5px;

        background: rgba(8, 16, 29, 0.84);

        border: 1px solid rgba(74, 177, 255, 0.24);
        border-radius: 8px 8px 0 0;

        padding: 8px 5px 0;
    }}

    [data-testid="stTabs"] button[data-baseweb="tab"] {{
        color: #b8c8dc !important;
        background: rgba(15, 27, 42, 0.85) !important;

        border: 1px solid transparent !important;
        border-radius: 6px 6px 0 0 !important;

        padding: 9px 12px !important;

        transition: all 0.2s ease;
    }}

    [data-testid="stTabs"] button[data-baseweb="tab"]:hover {{
        color: #ffffff !important;

        background: rgba(74, 177, 255, 0.12) !important;

        border-color: rgba(74, 177, 255, 0.30) !important;
    }}

    [data-testid="stTabs"] button[aria-selected="true"] {{
        color: #ffffff !important;

        background:
            linear-gradient(
                135deg,
                rgba(74, 177, 255, 0.19),
                rgba(255, 142, 64, 0.10)
            ) !important;

        border: 1px solid rgba(74, 177, 255, 0.42) !important;
        border-bottom: 2px solid var(--cyan) !important;

        box-shadow:
            0 0 12px rgba(74, 177, 255, 0.10);
    }}

    /* ==========================================
       DATA TABLE FRAME
       ========================================== */

    [data-testid="stDataFrame"],
    [data-testid="stDataEditor"] {{
        background: rgba(8, 16, 29, 0.96) !important;

        border: 1px solid rgba(74, 177, 255, 0.40) !important;
        border-radius: 8px !important;

        overflow: hidden !important;

        box-shadow:
            0 0 16px rgba(74, 177, 255, 0.08),
            0 0 18px rgba(255, 142, 64, 0.035);

        --gdg-bg-cell: #101b2a;
        --gdg-bg-cell-medium: #142235;
        --gdg-bg-header: #17283b;
        --gdg-bg-header-hovered: #20364e;
        --gdg-bg-header-has-focus: #20364e;

        --gdg-text-dark: #eaf3ff;
        --gdg-text-medium: #c3d4e8;
        --gdg-text-light: #9db1c8;

        --gdg-border-color: #30445a;
        --gdg-accent-color: #4ab1ff;
        --gdg-link-color: #4ab1ff;
    }}

    /* ==========================================
       BUTTONS
       ========================================== */

    [data-testid="stMainBlockContainer"] button[kind="primary"] {{
        background:
            linear-gradient(
                110deg,
                rgba(74, 177, 255, 0.20),
                rgba(255, 142, 64, 0.13)
            ) !important;

        color: #ffffff !important;

        border: 1px solid var(--border-cyan) !important;

        box-shadow:
            0 0 10px rgba(74, 177, 255, 0.10);
    }}

    [data-testid="stMainBlockContainer"] button:hover {{
        border-color: var(--cyan) !important;

        box-shadow:
            0 0 12px rgba(74, 177, 255, 0.15),
            0 0 10px rgba(255, 142, 64, 0.07);
    }}

    /* ==========================================
       DIVIDERS AND FOOTER
       ========================================== */

    hr {{
        border-color: rgba(100, 157, 205, 0.24) !important;
    }}

    [data-testid="stCaptionContainer"] {{
        color: #91a8c1 !important;
        letter-spacing: 0.5px;
    }}

    /* ==========================================
       SCROLLBAR
       ========================================== */

    ::-webkit-scrollbar {{
        width: 9px;
        height: 9px;
    }}

    ::-webkit-scrollbar-track {{
        background: #080d16;
    }}

    ::-webkit-scrollbar-thumb {{
        background: #29415b;
        border-radius: 8px;
        border: 2px solid #080d16;
    }}

    ::-webkit-scrollbar-thumb:hover {{
        background: #4ab1ff;
    }}

    /* ==========================================
       MOBILE RESPONSIVE
       ========================================== */

    @media (max-width: 768px) {{

        [data-testid="stMainBlockContainer"] {{
            padding: 1rem 0.7rem !important;
            border-radius: 6px;
        }}

        h1 {{
            font-size: 1.6rem !important;
        }}

        [data-testid="stTabs"] button[data-baseweb="tab"] {{
            padding: 7px 9px !important;
            font-size: 0.8rem !important;
        }}

        [data-testid="stAppViewContainer"]::before {{
            background-position: center center !important;
            background-attachment: scroll !important;
        }}
    }}

    @media (prefers-reduced-motion: reduce) {{
        *,
        *::before,
        *::after {{
            transition-duration: 0.01ms !important;
        }}
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 6. SIDEBAR CONTROL
# ============================================================

st.sidebar.header("T100 System Terminal")

u_id = st.sidebar.selectbox(
    "Active User",
    ["SYS_ADMIN_01", "MGR_YANG_05", "OP_SFC_12"]
)

current_dept = st.sidebar.selectbox(
    "Access Department Scope",
    DEPT_MASTER
)

st.sidebar.divider()

st.sidebar.info(
    "Database: T100_PROD\n"
    "Node: TW-North-01\n"
    "Encryption: AES-256"
)


# ============================================================
# 7. GLOBAL HEADER AND FILTERS
# ============================================================

st.title("T100 ERP Integrated Enterprise Management")

h1, h2, h3 = st.columns([2, 1, 1])

with h1:
    global_search = st.text_input(
        "🔍 Global Search (Doc No / Lot No / Part No / Vendor / Customer)",
        ""
    )

with h2:
    order_ts = st.selectbox(
        "訂單時間 (Order Period)",
        ["2026-04", "2026-03", "2026-Q1", "2025-Q4"]
    )

with h3:
    factory_site = st.selectbox(
        "Operational Site",
        ["一廠 (台北)", "二廠 (桃園)", "三廠 (越南)", "外包加工倉"]
    )

st.divider()


# ============================================================
# 8. MODULE TABS
# ============================================================

tabs = st.tabs([
    "📦 庫存資材",
    "🛒 採購供應",
    "⚙️ 生產管制",
    "💰 財務應付",
    "📊 銷售管理",
    "🧪 品質檢驗",
    "🛠️ 研發工程",
    "📂 人事薪資",
    "🚚 物流配送",
    "📐 固定資產",
    "📈 成本會計",
    "📝 稽核紀錄"
])


# ============================================================
# 9. INVENTORY & MATERIAL
# ============================================================

with tabs[0]:

    inv_rows = []

    for i in range(15):
        inv_rows.append({
            "料號代碼": f"YF-P-{500+i}",
            "品名規格": f"Component-X{i}",
            "類別": "半成品",
            "儲位": f"WH-A{i}",
            "現有庫存": 1500+i,
            "預計領用": 200,
            "安全水位": 500,
            "在途量": 100,
            "外包商": "N/A",
            "一廠庫存": 800,
            "二廠庫存": 700,
            "批號控制": f"BN-{202604+i}",
            "單位": "PCS",
            "建立者": u_id,
            "建立日期": get_dt(-10),
            "修改日期": get_dt(),
            "狀態": "Active"
        })

    render_table(inv_rows, global_search)


# ============================================================
# 10. PROCUREMENT
# ============================================================

with tabs[1]:

    pur_rows = []

    for i in range(15):
        pur_rows.append({
            "採購單號": f"PO-{20260400+i}",
            "供應商代號": f"V{100+i}",
            "供應商名稱": f"Vendor-Steel-{i}",
            "採購類型": "一般採購",
            "付款方式": "T/T 60D",
            "票期": "60D",
            "幣別": "TWD",
            "稅率": "5%",
            "交貨日期": get_dt(i+7),
            "負責人": "PUR-MGR",
            "核价單號": f"PRI-{i}",
            "已交量": 1000,
            "未交量": 200,
            "備註": "Urgent",
            "修改人": u_id,
            "時間戳": get_dt()
        })

    render_table(pur_rows, global_search)


# ============================================================
# 11. SHOP FLOOR CONTROL
# ============================================================

with tabs[2]:

    sfc_rows = []

    for i in range(15):
        sfc_rows.append({
            "工單編號": f"WO-{i:03d}",
            "產品料號": f"FIN-A{i}",
            "計畫產量": 5000,
            "報工數量": 4200,
            "製程站別": "組裝段",
            "產線": "LINE-01",
            "機台代號": f"MC-{i}",
            "良率": "99.2%",
            "預計開工": get_dt(-1),
            "預計完工": get_dt(2),
            "班別": "Day-Shift",
            "作業員": f"OP-{i}",
            "工時紀錄": "8.5H",
            "缺料狀態": "None",
            "更新者": u_id
        })

    render_table(sfc_rows, global_search)


# ============================================================
# 12. FINANCIAL (A/P)
# ============================================================

with tabs[3]:

    fin_rows = []

    for i in range(15):
        fin_rows.append({
            "應付單號": f"AP-{i:03d}",
            "對帳單號": f"ST-{i}",
            "來源單號": f"PO-{i}",
            "金額": 150000+i,
            "發票號碼": f"GUV-{i}",
            "科目代碼": "2141",
            "對象": "Vendor-A",
            "票據日期": get_dt(30),
            "付款條件": "月結",
            "銀行帳號": "008-123XXX",
            "幣別": "TWD",
            "匯率": 1.0,
            "審核": "Approved"
        })

    render_table(fin_rows, global_search)


# ============================================================
# 13. SALES MANAGEMENT
# ============================================================

with tabs[4]:

    sal_rows = []

    for i in range(15):
        sal_rows.append({
            "銷單號": f"SO-{i:03d}",
            "客戶代號": f"C-{i}",
            "客戶名稱": "Global-Tech",
            "預計交期": get_dt(10),
            "訂單總額": 500000,
            "出貨倉庫": factory_site,
            "運送方式": "Truck",
            "業務": "SALES-A",
            "付款協議": "O/A 30",
            "信用額度": 1000000,
            "已出貨": 0,
            "未出貨": 500000,
            "修改": u_id
        })

    render_table(sal_rows, global_search)


# ============================================================
# 14. QUALITY CONTROL
# ============================================================

with tabs[5]:

    qc_rows = []

    for i in range(15):
        qc_rows.append({
            "檢驗單": f"QC-{i}",
            "來源": "IQC",
            "判定": "Pass",
            "不良數": 0,
            "檢驗員": "QC-MGR",
            "AQL標準": "0.65",
            "抽樣數": 80,
            "異常代碼": "N/A",
            "處理建議": "Release",
            "時間": get_dt()
        })

    render_table(qc_rows, global_search)


# ============================================================
# 15. R&D ENGINEERING
# ============================================================

with tabs[6]:

    rd_rows = []

    for i in range(15):
        rd_rows.append({
            "BOM編號": f"BOM-{i}",
            "主料號": f"FIN-{i}",
            "版本": f"REV-{i}",
            "設計者": "ENG-WANG",
            "ECN單號": f"ECN-{i}",
            "圖面編號": f"DWG-{i}",
            "研發狀態": "Production",
            "發行日期": get_dt(-100)
        })

    render_table(rd_rows, global_search)


# ============================================================
# 16. HUMAN RESOURCES
# ============================================================

with tabs[7]:

    hr_rows = []

    for i in range(15):
        hr_rows.append({
            "工號": f"EMP-{i:03d}",
            "姓名": f"Staff-{i}",
            "職位": "Senior Eng",
            "到職日": "2022-01-01",
            "考勤": "Normal",
            "薪資卡號": "822-000XXX",
            "保險狀態": "Insured",
            "合約": "Permanent"
        })

    render_table(hr_rows, global_search)


# ============================================================
# 17. LOGISTICS
# ============================================================

with tabs[8]:

    log_rows = []

    for i in range(15):
        log_rows.append({
            "配送單": f"DEL-{i}",
            "承運商": "SF-Exp",
            "車號": f"CAR-{i}",
            "司機": "Driver-A",
            "路徑": "Plant -> Port",
            "預計抵達": get_dt(1),
            "狀態": "In-Transit",
            "簽收": "Pending"
        })

    render_table(log_rows, global_search)


# ============================================================
# 18. FIXED ASSETS
# ============================================================

with tabs[9]:

    fam_rows = []

    for i in range(15):
        fam_rows.append({
            "資產ID": f"FA-{i}",
            "名稱": "CNC Machine",
            "原值": 1200000,
            "累計折舊": 200000,
            "淨值": 1000000,
            "保管人": "MFG-MGR",
            "存放點": "Workshop-A",
            "購買日": "2024-01-01"
        })

    render_table(fam_rows, global_search)


# ============================================================
# 19. COST ACCOUNTING
# ============================================================

with tabs[10]:

    cost_rows = []

    for i in range(15):
        cost_rows.append({
            "產品": f"P-{i}",
            "料工費合計": 450.5,
            "材料費": 300,
            "人工費": 100,
            "製費": 50.5,
            "標準": 440,
            "差異": 10.5,
            "分析日期": "2026-03-31",
            "結算人": "FIN-ACC"
        })

    render_table(cost_rows, global_search)


# ============================================================
# 20. AUDIT SYSTEM LOGS
# ============================================================

with tabs[11]:

    sys_rows = []

    for i in range(15):
        sys_rows.append({
            "ID": i,
            "Action": "UPDATE",
            "Table": "TB_PUR_01",
            "User": u_id,
            "IP": "10.2.14.5",
            "Result": "SUCCESS",
            "Time": get_dt(),
            "Payload": f"DocID={20260400+i}"
        })

    audit_df = pd.DataFrame(sys_rows)

    if global_search.strip():
        keyword = global_search.strip().casefold()

        mask = audit_df.astype(str).apply(
            lambda column: column.str.casefold().str.contains(
                keyword,
                regex=False,
                na=False
            )
        ).any(axis=1)

        audit_df = audit_df.loc[mask]

    st.dataframe(
        audit_df,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# 21. SYSTEM FOOTER
# ============================================================

st.divider()

st.caption(
    "Terminal Cluster: AS-HOST-01 | "
    "Instance: PRD_T100 | "
    "Kernel: v5.8.22"
)
