import streamlit as st

# ================== 页面基础设置 ==================
st.set_page_config(
    page_title="HEC / BA-201 / ECO 配比计算器",
    page_icon="🧪",
    layout="centered"
)

st.markdown(
    """
    <h1 style="text-align:center;">🧪 复合膜配比计算器</h1>
    <p style="text-align:center;color:gray;">
    基准比例：HEC 3.5% | BA-201 25% | ECO 3%
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# ================== 基准值 ==================
BASE = {
    "HEC": 3.5,
    "BA": 25,
    "ECO": 3
}

# ================== 扰动模式 ==================
st.subheader("① 选择比例扰动方式")

mode = st.selectbox(
    "请选择扰动模式：",
    [
        "模式 1：仅改变 HEC",
        "模式 2：仅改变 ECO",
        "模式 3：仅改变 BA-201"
    ]
)

st.divider()

# ================== 扰动选择 ==================
if mode == "模式 1：仅改变 HEC":
    st.caption("固定：BA-201 = 25%，ECO = 3%")
    hec_list = st.multiselect(
        "选择 HEC 质量分数 (%)：",
        [2.5, 3.5, 4.5, 5.0],
        default=[3.5]
    )
    ba = BASE["BA"]
    eco = BASE["ECO"]

elif mode == "模式 2：仅改变 ECO":
    st.caption("固定：HEC = 3.5%，BA-201 = 25%")
    eco_list = st.multiselect(
        "选择 ECO 质量分数 (%)：",
        [1, 3, 5, 6],
        default=[3]
    )
    hec = BASE["HEC"]
    ba = BASE["BA"]

elif mode == "模式 3：仅改变 BA-201":
    st.caption("固定：HEC = 3.5%，ECO = 3%")
    ba_list = st.multiselect(
        "选择 BA-201 质量分数 (%)：",
        [20, 25, 30, 35],
        default=[25]
    )
    hec = BASE["HEC"]
    eco = BASE["ECO"]

st.divider()

# ================== PEGDA & Irgacure ==================
st.subheader("② 功能助剂（占总溶液质量 %）")

pegda_percent = st.number_input(
    "PEGDA 占总溶液 (%)：",
    min_value=0.0,
    step=0.5
)

irg_percent = st.number_input(
    "Irgacure 2959 占总溶液 (%)：",
    min_value=0.0,
    step=0.1
)

st.divider()

# ================== 溶液总质量 ==================
st.subheader("③ 输入溶液总质量 (g)")
total_mass = st.number_input(
    "溶液总质量：",
    min_value=0.0,
    step=1.0
)

# ================== 计算 ==================
if total_mass > 0:
    st.subheader("④ 计算结果")

    def show_result(hec_p, ba_p, eco_p):
        m_hec = hec_p / 100 * total_mass
        m_ba = ba_p / 100 * total_mass
        m_eco = eco_p / 100 * total_mass
        m_pegda = pegda_percent / 100 * total_mass
        m_irg = irg_percent / 100 * total_mass

        m_water = total_mass - (
            m_hec + m_ba + m_eco + m_pegda + m_irg
        )

        st.success(
            f"HEC={hec_p:.2f}% | BA-201={ba_p:.2f}% | ECO={eco_p:.2f}%\n\n"
            f"m HEC = {m_hec:.4f} g\n"
            f"m BA-201 = {m_ba:.4f} g\n"
            f"m ECO = {m_eco:.4f} g\n"
            f"m PEGDA = {m_pegda:.4f} g\n"
            f"m Irgacure 2959 = {m_irg:.4f} g\n"
            f"m Water = {m_water:.4f} g"
        )

    if mode == "模式 1：仅改变 HEC":
        for h in hec_list:
            show_result(h, ba, eco)

    elif mode == "模式 2：仅改变 ECO":
        for e in eco_list:
            show_result(hec, ba, e)

    elif mode == "模式 3：仅改变 BA-201":
        for b in ba_list:
            show_result(hec, b, eco)