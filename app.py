import streamlit as st
import plotly.graph_objects as go

# 页面基础设置
st.set_page_config(page_title="IIPS Explorer", layout="centered", initial_sidebar_state="expanded")

# 标题与免责声明
st.title("🧬 交互式 IIPS (综合炎症分布评分) 探索工具")
st.markdown("""
**📝 免责声明 (Note on the Calculator):**
这是一个**概念演示工具 (Conceptual Demonstrator)**，用于直观展示 IFN-γ、IL-2 和 IL-10 对 COPD 全身性炎症负荷的相对生物学贡献。

本工具基于 SPSS 自动线性建模 (ALM) 输出的“预测因子重要性 (Predictor Importance)”权重构建。请注意，本可视化工具并未完全复制 SPSS 内部复杂的自动数据预处理 (ADP) 算法（如离群值平滑、非线性转换等），因此**仅供学术探索、同行评议与机制演示，不可用于精确的临床诊断**。
""")

st.divider()

# 第一部分：用户输入
st.header("1. 输入患者的细胞因子水平 (Z-score)")
st.caption("请拖动滑块，调整标准化后的细胞因子浓度 (-3.0 到 +3.0)。Z-score 为 0 代表处于人群平均水平。")

# 滑动条控件
ifn_gamma = st.slider("🔴 IFN-γ (核心促炎因子)", min_value=-3.0, max_value=3.0, value=1.5, step=0.1)
il_2 = st.slider("🟠 IL-2 (辅助促炎因子)", min_value=-3.0, max_value=3.0, value=0.8, step=0.1)
il_10 = st.slider("🟢 IL-10 (免疫调节/抑炎因子)", min_value=-3.0, max_value=3.0, value=-0.5, step=0.1)

# SPSS 提取的重要性权重 (Predictor Importance)
w_ifn = 0.579
w_il2 = 0.271
w_il10 = 0.151

# 计算 IIPS 简易得分 (加权线性组合)
# 注意：在临床逻辑中，促炎升高推高病情，抑炎升高可能缓解病情（视具体模型而定）。
# 此处采用纯加权演示，直观展示绝对方差驱动力。
score = (ifn_gamma * w_ifn) + (il_2 * w_il2) + (il_10 * w_il10)

st.divider()

# 第二部分：结果展示
st.header("2. 实时综合评估结果")
col1, col2 = st.columns(2)

with col1:
    st.subheader("评分与严重程度")
    st.metric(label="IIPS 综合炎症得分", value=f"{score:.2f}")
    
    # 模拟 GOLD 分期预测 (演示阈值)
    gold_stage = 1
    if score > 1.2:
        gold_stage = 4
        severity_color = "🔴 极重度 (Very Severe)"
    elif score > 0.3:
        gold_stage = 3
        severity_color = "🟠 重度 (Severe)"
    elif score > -0.8:
        gold_stage = 2
        severity_color = "🟡 中度 (Moderate)"
    else:
        gold_stage = 1
        severity_color = "🟢 轻度 (Mild)"
        
    st.metric(label=f"预测 COPD 严重程度", value=f"GOLD {gold_stage} 级")
    st.caption(f"当前状态：{severity_color}")

with col2:
    st.subheader("炎症因子驱动力贡献比")
    # 计算当前数值下的绝对贡献份额
    abs_ifn = abs(ifn_gamma * w_ifn)
    abs_il2 = abs(il_2 * w_il2)
    abs_il10 = abs(il_10 * w_il10)
    
    # 避免全部为 0 时图表报错
    if abs_ifn + abs_il2 + abs_il10 == 0:
        abs_ifn = 0.001
        
    labels = ['IFN-γ (权重 57.9%)', 'IL-2 (权重 27.1%)', 'IL-10 (权重 15.1%)']
    values = [abs_ifn, abs_il2, abs_il10]
    colors = ['#ef553b', '#fdca26', '#00cc96']

    fig = go.Figure(data=[go.Pie(labels=labels, values=values, hole=.4, marker=dict(colors=colors))])
    fig.update_layout(
        margin=dict(t=10, b=10, l=10, r=10),
        showlegend=False,
        annotations=[dict(text='驱动力', x=0.5, y=0.5, font_size=16, showarrow=False)]
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.caption("Developed using Streamlit & Plotly. Interactive tool prepared for manuscript peer-review.")