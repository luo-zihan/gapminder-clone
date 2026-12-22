
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1. 讀取資料庫
connection = sqlite3.connect("data/gapminder.db")
plotting_df = pd.read_sql_query(
    """SELECT * FROM plotting""", connection
)
connection.close()

# 2. 建立圖表畫布
fig, ax = plt.subplots()

# 3. 定義繪圖函式
def update_plot(year_to_plot: int):
    ax.clear()

    subset_df = plotting_df[
        plotting_df["dt_year"] == year_to_plot
    ]

    lex = subset_df["life_expectancy"].values
    gdp_per_capita = subset_df["gdp_per_capita"].values
    cont = subset_df["continent"].values

    color_map = {
        "asia": "r",
        "africa": "g",
        "europe": "b",
        "americas": "c"
    }

    for xi, yi, ci in zip(gdp_per_capita, lex, cont):
        ax.scatter(xi, yi, color=color_map[ci])

    ax.set_title(f"The world in {year_to_plot}")
    ax.set_xlabel("GDP Per Capita(in USD)")
    ax.set_ylabel("Life Expectancy")
    ax.set_ylim(20, 100)
    ax.set_xlim(0, 100000)

# 4. 呼叫函式
import matplotlib.animation as animation

ani = animation.FuncAnimation(
    fig,
    func=update_plot,
    frames=range(2000, 2024),
    interval=10
)

ani.save("animation.gif", fps=10)

plt.show()
