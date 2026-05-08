import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import rcParams

# ================= seaborn风格 =================
sns.set_theme(style="whitegrid")

# ================= 中文字体 =================
rcParams['font.sans-serif'] = ['Microsoft YaHei']
rcParams['axes.unicode_minus'] = False

plt.rcParams['font.family'] = 'Microsoft YaHei'

# ================= 图表配色 =================
sns.set_palette("Set2")

# 读取数据
df = pd.read_csv("movies.csv")

# 数据清洗
df["影片评分"] = pd.to_numeric(df["影片评分"], errors="coerce")
df["上映年份"] = pd.to_numeric(df["上映年份"], errors="coerce")
df = df.dropna(subset=["影片评分", "上映年份", "所属国家", "类型"])

# 拆分电影类型
type_df = df.assign(
    类型=df["类型"].str.split("/")
).explode("类型")
type_df["类型"] = type_df["类型"].str.strip()

# 生成年代列
df["年代"] = (df["上映年份"] // 10 * 10).astype(int).astype(str) + "s"


# =========================
# 图1：Top10 国家电影数量横向柱状图
# =========================
country_count = df["所属国家"].value_counts().head(10).sort_values()

plt.figure(figsize=(10, 6))
country_count.plot(kind="barh")
plt.title("Top10 国家电影数量分布", fontsize=16, fontweight="bold")
plt.xlabel("电影数量")
plt.ylabel("国家")
plt.tight_layout()
plt.savefig("01_country_count_top10.png", dpi=300)
plt.show()


# =========================
# 图2：电影类型占比环形图
# =========================
genre_count = type_df["类型"].value_counts().head(8)

plt.figure(figsize=(8, 8))
plt.pie(
    genre_count,
    labels=genre_count.index,
    autopct="%1.1f%%",
    startangle=140,
    pctdistance=0.85
)

centre_circle = plt.Circle((0, 0), 0.60, fc="white")
fig = plt.gcf()
fig.gca().add_artist(centre_circle)

plt.title("Top8 电影类型占比", fontsize=16, fontweight="bold")
plt.tight_layout()
plt.savefig("02_genre_donut.png", dpi=300)
plt.show()


# =========================
# 图3：不同年代平均评分折线图
# =========================
decade_rating = df.groupby("年代")["影片评分"].mean().reset_index()

plt.figure(figsize=(10, 6))
plt.plot(
    decade_rating["年代"],
    decade_rating["影片评分"],
    marker="o",
    linewidth=3
)

plt.title("不同年代电影平均评分变化", fontsize=16, fontweight="bold")
plt.xlabel("年代")
plt.ylabel("平均评分")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("03_decade_rating_line.png", dpi=300)
plt.show()


# =========================
# 图4：Top10 类型平均评分横向柱状图
# =========================
genre_rating = (
    type_df.groupby("类型")["影片评分"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))
genre_rating.plot(kind="barh")
plt.title("Top10 高评分电影类型", fontsize=16, fontweight="bold")
plt.xlabel("平均评分")
plt.ylabel("电影类型")
plt.tight_layout()
plt.savefig("04_genre_rating_top10.png", dpi=300)
plt.show()


# =========================
# 图5：评分分布直方图
# =========================
plt.figure(figsize=(10, 6))
plt.hist(df["影片评分"], bins=12, edgecolor="black", alpha=0.8)

plt.title("豆瓣Top250电影评分分布", fontsize=16, fontweight="bold")
plt.xlabel("评分")
plt.ylabel("电影数量")
plt.tight_layout()
plt.savefig("05_rating_distribution.png", dpi=300)
plt.show()


# =========================
# 图6：年代与类型热力图
# =========================
top_genres = type_df["类型"].value_counts().head(8).index
heatmap_df = type_df[type_df["类型"].isin(top_genres)].copy()
heatmap_df["年代"] = (heatmap_df["上映年份"] // 10 * 10).astype(int).astype(str) + "s"

pivot_table = pd.pivot_table(
    heatmap_df,
    values="影片名",
    index="类型",
    columns="年代",
    aggfunc="count",
    fill_value=0
)

plt.figure(figsize=(12, 6))
sns.heatmap(
    pivot_table,
    annot=True,
    fmt="d",
    cmap="YlGnBu",
    linewidths=0.5
)

plt.title("不同年代与电影类型数量关系热力图", fontsize=16, fontweight="bold")
plt.xlabel("年代")
plt.ylabel("电影类型")
plt.tight_layout()
plt.savefig("06_decade_genre_heatmap.png", dpi=300)
plt.show()


print("数据分析完成！已生成以下图片：")
print("1. 01_country_count_top10.png")
print("2. 02_genre_donut.png")
print("3. 03_decade_rating_line.png")
print("4. 04_genre_rating_top10.png")
print("5. 05_rating_distribution.png")
print("6. 06_decade_genre_heatmap.png")