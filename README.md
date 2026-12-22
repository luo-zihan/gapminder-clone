
# 練習專案一：兩百個國家、兩百年、四分鐘

## 簡介

本專案以 Hans Rosling 的《200 Countries, 200 Years, 4 Minutes》為靈感，呈現全球各國人均 GDP、預期壽命及人口數的歷年變化。

使用 Pandas 與 SQLite 建立資料庫，利用 Matplotlib 進行概念驗證，最後以 Plotly Express 製作互動式資料視覺化網頁。

## 成果展示

### Plotly 互動式圖表

[點此開啟互動式圖表](gapminder_clone.html)

## 如何重現

- 安裝 [Miniconda](https://docs.anaconda.com/miniconda/)。
- 完成 environment.yml 環境設定檔後，建立並啟用環境。

```bash
conda env create -f environment.yml
conda activate gapminder_clone
```

- 將四個 CSV 檔案放入 data 資料夾。
- 建立 SQLite 資料庫。

```bash
python create_gapminder_db.py
```

- 產生 Matplotlib 動畫及 Plotly 互動式圖表。

```bash
python proof_of_concept.py
python plot_with_px.py
```

## 資料來源

[Gapminder](https://www.gapminder.org/)

## 學習來源

Hahow 課程學習實作。
