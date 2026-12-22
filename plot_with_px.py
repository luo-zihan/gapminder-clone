
import sqlite3
import pandas as pd
import plotly.express as px

connection = sqlite3.connect("data/gapminder.db")

plotting_df = pd.read_sql(
    """SELECT * FROM plotting ORDER BY dt_year;""",
    con=connection
)

connection.close()

# 自動取得資料年份
start_year = plotting_df["dt_year"].min()
end_year = plotting_df["dt_year"].max()

fig = px.scatter(
    plotting_df,
    x="gdp_per_capita",
    y="life_expectancy",
    animation_frame="dt_year",
    animation_group="country_name",
    size="population",
    color="continent",
    hover_name="country_name",
    size_max=100,
    range_x=[500, 100000],
    range_y=[20, 90],
    log_x=True,
    title=f"Gapminder Clone {start_year}-{end_year}"
)

fig.write_html("gapminder_clone.html", auto_open=True)