import streamlit as st

# ==========================================
# 1. 网页全局设置
# ==========================================
st.set_page_config(
    page_title="智能焊接专家系统",
    page_icon="👨‍🏭",
    layout="centered"
)

# ==========================================
# 2. 设定标准工艺参数 (WPS)
# ==========================================
TARGET_CURRENT = 120.0  # 理想电流 (A)
TARGET_ANGLE = 45.0     # 理想角度 (度)
TARGET_SPEED = 5.0      # 理想速度 (mm/s)

TOL_CURRENT = 5.0       # 电流允许误差
TOL_ANGLE = 5.0         # 角度允许误差
TOL_SPEED = 0.5         # 速度允许误差

# ==========================================
# 3. 网页界面 (UI) 设计
# ==========================================
st.title("👨‍🏭 智能焊接工艺实时指导系统")
st.markdown("只需输入您当前的焊接参数，系统将自动对标工艺卡(WPS)并给出指导建议。")

# 提示框：显示标准参数
st.info(f"📋 **标准工艺参考**：\n\n"
        f"✅ 电流: **{TARGET_CURRENT} A** | "
        f"✅ 角度: **{TARGET_ANGLE} °** | "
        f"✅ 速度: **{TARGET_SPEED} mm/s**")

st.write("---")
st.subheader("📥 请输入实时参数")

# 使用三列布局让输入框并排显示，更加美观
col1, col2, col3 = st.columns(3)

with col1:
    # number_input自带防错机制，用户只能输入数字
    current = st.number_input("焊接电流 (A)", value=120.0, step=1.0)
with col2:
    angle = st.number_input("焊接角度 (°)", value=45.0, step=1.0)
with col3:
    speed = st.number_input("焊接速度 (mm/s)", value=5.0, step=0.1)

st.write("---")

# ==========================================
# 4. 逻辑分析与反馈
# ==========================================
# 当用户点击这个按钮时，下方的代码才会运行
if st.button("🔍 智能分析与诊断", type="primary", use_container_width=True):
    
    warnings = []

    # 1. 分析电流
    if current > TARGET_CURRENT + TOL_CURRENT:
        warnings.append("🔥 **【电流过大】**: 容易造成烧穿或咬边，飞溅变大。👉 **建议：调小发电机电流**。")
    elif current < TARGET_CURRENT - TOL_CURRENT:
        warnings.append("❄️ **【电流过小】**: 容易导致未焊透或夹渣，电弧不稳定。👉 **建议：调大发电机电流**。")

    # 2. 分析角度
    if angle > TARGET_ANGLE + TOL_ANGLE:
        warnings.append("📐 **【角度过大】**: 保护气体覆盖变差，易产生气孔。👉 **建议：适当压低焊枪**。")
    elif angle < TARGET_ANGLE - TOL_ANGLE:
        warnings.append("📏 **【角度过小】**: 熔池观察困难，容易引起未熔合。👉 **建议：适当抬高焊枪**。")

    # 3. 分析速度
    if speed > TARGET_SPEED + TOL_SPEED:
        warnings.append("🐇 **【速度过快】**: 焊缝会变窄，容易出现未焊透。👉 **建议：放慢运条速度**。")
    elif speed < TARGET_SPEED - TOL_SPEED:
        warnings.append("🐢 **【速度过慢】**: 焊缝会过宽，余高增加，容易烧穿。👉 **建议：加快运条速度**。")

    # 展示结果
    if not warnings:
        # 如果没有警告，显示满屏的绿色成功提示
        st.success("✅ **诊断结果：当前各项参数非常完美，请保持当前手法！**", icon="🎯")
        st.balloons() # 放个气球特效鼓励一下
    else:
        # 如果有警告，显示红色错误提示框，并逐条列出建议
        st.error("⚠️ **发现工艺偏差，请参考以下建议进行调整：**")
        for w in warnings:
            st.warning(w)
