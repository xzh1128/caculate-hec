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
    自由输入各组分比例（单位：%）
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# ================== 输入比例 ==================
st.subheader("① 输入各组分质量分数 (%)")

col1, col2 = st.columns(2)

with col1:
    hec_p = st.number_input("HEC (%)", min_value=0.0, step=0.1)
    ba_p = st.number_input("BA-201 (%)", min_value=0.0, step=0.1)

with col2:
    eco_p = st.number_input("ECO (%)", min_value=0.0, step=0.1)
    pegda_p = st.number_input("PEGDA (%)", min_value=0.0, step=0.1)

irg_p = st.number_input("Irgacure 2959 (%)", min_value=0.0, step=0.1)

st.divider()

# ================== 溶液总质量 ==================
st.subheader("② 输入溶液总质量 (g)")
total_mass = st.number_input(
    "溶液总质量：",
    min_value=0.0,
    step=1.0
)

st.divider()

# ================== 计算 ==================
if total_mass > 0:
    st.subheader("③ 计算结果")

    total_percent = hec_p + ba_p + eco_p + pegda_p + irg_p

    if total_percent > 100:
        st.error("❌ 总比例超过 100%，请检查输入！")
    else:
        water_p = 100 - total_percent

        # 质量计算
        m_hec = hec_p / 100 * total_mass
        m_ba = ba_p / 100 * total_mass
        m_eco = eco_p / 100 * total_mass
        m_pegda = pegda_p / 100 * total_mass
        m_irg = irg_p / 100 * total_mass
        m_water = water_p / 100 * total_mass

        # ================== 输出 ==================
        st.success(
            f"HEC={hec_p:.2f}% | BA-201={ba_p:.2f}% | ECO={eco_p:.2f}%\n"
            f"PEGDA={pegda_p:.2f}% | Irgacure={irg_p:.2f}% | Water={water_p:.2f}%\n\n"
            f"m HEC = {m_hec:.4f} g\n"
            f"m BA-201 = {m_ba:.4f} g\n"
            f"m ECO = {m_eco:.4f} g\n"
            f"m PEGDA = {m_pegda:.4f} g\n"
            f"m Irgacure 2959 = {m_irg:.4f} g\n"
            f"m Water = {m_water:.4f} g"
        )
