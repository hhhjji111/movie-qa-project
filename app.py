import streamlit as st

st.set_page_config(
    page_title="豆瓣Top250电影智能分析系统",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f6f8fc 0%, #eef2ff 100%);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827, #1f2937);
}

[data-testid="stSidebar"] * {
    color: white;
}

.hero {
    background: linear-gradient(135deg, #1e293b, #2563eb);
    padding: 35px;
    border-radius: 26px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.18);
}

.metric-card {
    background: white;
    padding: 24px;
    border-radius: 22px;
    text-align: center;
    box-shadow: 0 8px 22px rgba(0,0,0,0.08);
}

.metric-card h2 {
    color: #2563eb;
    font-size: 34px;
    margin: 0;
}

.card {
    background: white;
    padding: 28px;
    border-radius: 24px;
    box-shadow: 0 10px 26px rgba(0,0,0,0.08);
    margin-top: 25px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🎬 豆瓣Top250电影智能分析系统</h1>
    <p>基于豆瓣Top250电影数据，展示电影国家、类型、评分和年代之间的关系。</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("## 🎞 数据分析导航")

option = st.sidebar.radio(
    "请选择分析模块",
    [
        "国家电影数量",
        "电影类型占比",
        "年代评分变化",
        "类型平均评分",
        "评分分布",
        "年代与类型热力图"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🛠 技术栈")
st.sidebar.markdown("""
- Python
- Pandas
- Matplotlib
- Seaborn
- Streamlit
- CSS
""")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <h2>250</h2>
        <p>电影数据</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <h2>6</h2>
        <p>分析图表</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <h2>Top250</h2>
        <p>数据来源</p>
    </div>
    """, unsafe_allow_html=True)

image_map = {
    "国家电影数量": {
        "title": "Top10 国家电影数量分布",
        "desc": "该图使用横向柱状图展示豆瓣Top250中电影数量最多的国家。",
        "image": "01_country_count_top10.png"
    },
    "电影类型占比": {
        "title": "Top8 电影类型占比",
        "desc": "该图使用环形图展示主要电影类型的占比。",
        "image": "02_genre_donut.png"
    },
    "年代评分变化": {
        "title": "不同年代电影平均评分变化",
        "desc": "该图使用折线图展示不同年代电影的平均评分变化趋势。",
        "image": "03_decade_rating_line.png"
    },
    "类型平均评分": {
        "title": "Top10 高评分电影类型",
        "desc": "该图展示不同电影类型的平均评分，用于分析电影类型与评分之间的关系。",
        "image": "04_genre_rating_top10.png"
    },
    "评分分布": {
        "title": "豆瓣Top250电影评分分布",
        "desc": "该图使用直方图展示电影评分集中在哪些区间。",
        "image": "05_rating_distribution.png"
    },
    "年代与类型热力图": {
        "title": "不同年代与电影类型数量关系热力图",
        "desc": "该图展示不同年代中主要电影类型的数量分布。",
        "image": "06_decade_genre_heatmap.png"
    }
}

current = image_map[option]

st.markdown('<div class="card">', unsafe_allow_html=True)

st.markdown(f"## {current['title']}")
st.markdown(current["desc"])

st.image(current["image"], use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div class="card">
    <h2>📌 分析说明</h2>
    <p>
    本模块主要完成豆瓣Top250电影数据的关联关系分析与可视化展示，
    包括国家分布、类型占比、评分分布、年代趋势以及年代与电影类型之间的关系。
    </p>
</div>
""", unsafe_allow_html=True)