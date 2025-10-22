# Data Voyager

PandasとFoliumの基本的な使い方を学ぶための学習プロジェクトです。

## 概要

このプロジェクトでは、Pythonの2つの重要なライブラリを学習できます：

- **Pandas**: データ分析・処理のための強力なライブラリ
- **Folium**: インタラクティブな地図を作成するためのライブラリ

## プロジェクト構成

```
data-voyager/
├── README.md              # このファイル
├── requirements.txt       # 必要なライブラリ
├── data/                  # データファイル
│   ├── sample_data.csv    # Pandas学習用サンプルデータ
│   ├── cities_data.csv    # 都市データ（統合例用）
│   └── maps/              # 生成された地図ファイル
├── src/                   # Pythonスクリプト
│   ├── pandas_examples.py         # Pandasの基本例
│   ├── folium_examples.py         # Foliumの基本例
│   └── integration_examples.py    # Pandas + Foliumの統合例
└── notebooks/             # Jupyter Notebook用（将来的に追加）
```

## セットアップ

このプロジェクトは2つの方法で実行できます：
1. **Docker を使う方法（推奨）** - 環境構築不要で簡単に始められます
2. **ローカル環境を使う方法** - Python環境を直接使用します

### 方法1: Docker を使う（推奨）

#### 必要なもの
- Docker
- Docker Compose

Dockerがインストールされているか確認：
```bash
$ docker --version
$ docker compose version
```

#### クイックスタート

```bash
# 1. イメージをビルド
$ docker compose build

# 2. サンプルを実行（簡単な方法）
$ ./run.sh pandas      # Pandasの基本例
$ ./run.sh folium      # Foliumの基本例
$ ./run.sh integration # 統合例
$ ./run.sh all         # すべて実行

# 3. コンテナのbashに入る（自由に操作したい場合）
$ ./run.sh bash
```

#### Docker Compose を直接使う

```bash
# Pandasの例を実行
$ docker compose run --rm data-voyager python src/pandas_examples.py

# Foliumの例を実行
$ docker compose run --rm data-voyager python src/folium_examples.py

# 統合例を実行
$ docker compose run --rm data-voyager python src/integration_examples.py

# コンテナに入って自由に操作
$ docker compose run --rm data-voyager /bin/bash
```

生成された地図ファイルは `data/maps/` ディレクトリに保存され、ホストマシンから直接ブラウザで開けます。

### 方法2: ローカル環境を使う

#### 1. 環境準備

Python 3.9以上がインストールされていることを確認してください。
（Docker環境ではPython 3.13を使用しています）

```bash
$ python --version
```

#### 2. 仮想環境の作成（推奨）

```bash
# 仮想環境を作成
$ python -m venv venv

# 仮想環境を有効化
# macOS/Linux:
$ source venv/bin/activate
# Windows:
$ venv\Scripts\activate
```

#### 3. ライブラリのインストール

```bash
$ pip install -r requirements.txt
```

## 使い方

### Dockerを使う場合

#### Pandasの学習

Pandasの基本的な操作を学びます：

```bash
$ ./run.sh pandas
# または
$ docker compose run --rm data-voyager python src/pandas_examples.py
```

学習内容：
- DataFrameの作成
- データの選択と抽出
- データの分析（統計量、集計）
- データの操作（追加、削除、ソート）
- データの結合

#### Foliumの学習

Foliumを使った地図作成を学びます：

```bash
$ ./run.sh folium
# または
$ docker compose run --rm data-voyager python src/folium_examples.py
```

学習内容：
- 基本的な地図の作成
- マーカーの追加
- 円形マーカー
- 異なる地図タイル
- ポリライン（線）の描画
- ポリゴン（多角形）の描画
- ヒートマップ

実行後、`data/maps/` ディレクトリにHTMLファイルが生成されます。ブラウザで開いて確認できます。

#### Pandas + Foliumの統合例

実践的な例として、CSVデータを読み込んで地図上に可視化します：

```bash
$ ./run.sh integration
# または
$ docker compose run --rm data-voyager python src/integration_examples.py
```

学習内容：
- CSVデータの読み込みと分析
- データに基づくマーカー配置
- 人口を円の大きさで表現
- 観光スコアの色分け表示
- 上位都市の強調表示
- 観光ルートの作成
- ヒートマップの作成
- 統計分析

### ローカル環境を使う場合

#### Pandasの学習

```bash
$ cd src
$ python pandas_examples.py
```

#### Foliumの学習

```bash
$ cd src
$ python folium_examples.py
```

#### Pandas + Foliumの統合例

```bash
$ cd src
$ python integration_examples.py
```

## 各ライブラリについて

### Pandas

Pandasは、データ分析に特化したPythonライブラリです。

主な機能：
- データの読み込み・書き込み（CSV, Excel, SQLなど）
- データの整形・クリーニング
- データの集計・グループ化
- 時系列データの処理
- データの結合・マージ

公式ドキュメント: https://pandas.pydata.org/

### Folium

Foliumは、Leaflet.jsを使ってPythonでインタラクティブな地図を作成できるライブラリです。

主な機能：
- 様々な地図タイルの利用
- マーカーやポップアップの追加
- 図形（円、線、多角形）の描画
- ヒートマップの作成
- プラグインによる拡張

公式ドキュメント: https://python-visualization.github.io/folium/

## 学習の進め方

1. **Pandasから始める**: `pandas_examples.py` を実行して、データ処理の基本を理解
2. **Foliumを学ぶ**: `folium_examples.py` を実行して、地図作成の基本を理解
3. **統合例で実践**: `integration_examples.py` で両方を組み合わせた実践的な使い方を学ぶ
4. **自分で試す**: `data/cities_data.csv` を編集したり、新しいデータを追加して実験

## カスタマイズ

### データの変更

`data/cities_data.csv` を編集して、自分の興味のあるデータに変更できます：

```csv
都市,緯度,経度,人口,観光スコア
あなたの都市,緯度,経度,人口,スコア
```

### 地図スタイルの変更

`folium.Map()` の `tiles` パラメータを変更することで、地図のスタイルを変更できます：

- `'OpenStreetMap'` - 標準的な地図
- `'Stamen Terrain'` - 地形図
- `'Stamen Toner'` - モノクロ地図
- `'CartoDB positron'` - シンプルな地図
- `'CartoDB dark_matter'` - ダークモード

## トラブルシューティング

### Docker関連

#### Dockerイメージを再ビルドしたい

```bash
$ docker compose build --no-cache
```

#### コンテナが起動しない

```bash
# 実行中のコンテナを確認
$ docker ps -a

# 不要なコンテナを削除
$ docker compose down

# ログを確認
$ docker compose logs
```

#### 生成されたファイルの権限問題

Dockerコンテナ内で生成されたファイルの権限を変更：

```bash
# macOS/Linux
$ sudo chown -R $USER:$USER data/maps/

# または
$ chmod -R 755 data/maps/
```

### ローカル環境関連

#### ライブラリがインストールできない

```bash
# pipをアップグレード
$ pip install --upgrade pip

# 再度インストール
$ pip install -r requirements.txt
```

### 共通

#### 地図が表示されない

生成されたHTMLファイルがブラウザで開けることを確認してください：

```bash
# macOS
$ open data/maps/01_basic_map.html

# Linux
$ xdg-open data/maps/01_basic_map.html

# Windows
$ start data/maps/01_basic_map.html
```

## 参考資料

- [Pandas公式チュートリアル](https://pandas.pydata.org/docs/getting_started/intro_tutorials/)
- [Folium公式ドキュメント](https://python-visualization.github.io/folium/)
- [Python公式ドキュメント](https://docs.python.org/ja/3/)

## ライセンス

このプロジェクトは学習目的で作成されています。自由に使用・改変してください。

## 貢献

改善案やバグ報告は歓迎します！
