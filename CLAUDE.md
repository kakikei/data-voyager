# Data Voyager - Claude AI向けプロジェクト情報

## プロジェクト概要

このプロジェクトは、PandasとFoliumライブラリの基本的な使い方を学ぶための教育用プロジェクトです。

## 目的

- Pandasによるデータ分析の基礎を学ぶ
- Foliumによる地図可視化の基礎を学ぶ
- 2つのライブラリを統合して実践的なデータ可視化を行う

## 技術スタック

- **Python**: 3.13
- **Pandas**: 2.3.3（データ分析）
- **Folium**: 0.20.0（地図可視化）
- **NumPy**: 2.3.4（数値計算）
- **Matplotlib**: 3.10.7（グラフ作成）
- **Seaborn**: 0.13.2（統計的可視化）
- **Docker**: コンテナ化された環境

## プロジェクト構造

```
data-voyager/
├── src/                          # Pythonスクリプト
│   ├── pandas_examples.py        # Pandasの基本5項目
│   ├── folium_examples.py        # Foliumの基本7項目
│   └── integration_examples.py   # 統合例8項目
├── data/                         # データファイル
│   ├── sample_data.csv           # Pandas学習用データ
│   ├── cities_data.csv           # 地図可視化用データ
│   └── maps/                     # 生成された地図HTML
├── notebooks/                    # Jupyter Notebook用（将来的に使用）
├── Dockerfile                    # Dockerイメージ定義
├── docker-compose.yml            # Docker Compose設定
├── run.sh                        # 実行スクリプト
├── requirements.txt              # Python依存パッケージ
└── README.md                     # ユーザー向けドキュメント
```

## 学習コンテンツ

### Pandas（pandas_examples.py）
1. DataFrameの作成とCSV保存
2. データの選択と抽出
3. データの分析（統計量、集計）
4. データの操作（追加、削除、ソート）
5. データの結合

### Folium（folium_examples.py）
1. 基本的な地図の作成
2. マーカーの追加
3. 円形マーカー
4. 異なる地図タイル
5. ポリライン（線）の描画
6. ポリゴン（多角形）の描画
7. ヒートマップ

### 統合例（integration_examples.py）
1. CSVデータの読み込みと探索
2. 全都市のマーカー表示
3. 人口を円の大きさで表現
4. 観光スコアで色分け表示
5. 人口上位都市の分析と強調表示
6. 観光ルートの作成
7. 人口密度ヒートマップ
8. 統計分析

## クイックスタート

```bash
# Dockerイメージをビルド
docker compose build

# Pandasサンプルを実行
./run.sh pandas

# Foliumサンプルを実行
./run.sh folium

# 統合サンプルを実行
./run.sh integration

# すべてを実行
./run.sh all
```

## データファイル

### sample_data.csv
従業員データ（5レコード）
- 名前、年齢、都市、給料

### cities_data.csv
日本の主要都市データ（10レコード）
- 都市名、緯度、経度、人口、観光スコア

## 出力ファイル

サンプルを実行すると、`data/maps/` ディレクトリに以下のHTMLファイルが生成されます：

- `01_basic_map.html` - 基本的な地図
- `02_markers.html` - マーカー付き地図
- `integration_01_all_cities.html` - 全都市表示
- など、合計15個のインタラクティブな地図

## 開発ガイドライン

### コーディング規約
- Python 3.13の機能を活用
- docstringで関数の説明を記載
- print文で実行内容を明示

### ファイルパス
- Docker環境では作業ディレクトリが `/app`
- 相対パス: `data/sample_data.csv`（`../data/`ではない）

### 地図タイル
- Folium 0.20.0では一部のStamenタイルが非推奨
- 代替: `CartoDB positron`, `CartoDB dark_matter`, `OpenStreetMap`

## トラブルシューティング

### パスエラー
- 相対パスは `data/` から開始（`../data/` は使用しない）

### 地図が表示されない
- `data/maps/` ディレクトリにHTMLファイルが生成されているか確認
- ブラウザで直接HTMLファイルを開く

### パッケージバージョン
- 最新の安定版を使用（requirements.txt参照）

## 今後の拡張予定

- [ ] Jupyter Notebookの統合
- [ ] より複雑なデータセットの追加
- [ ] インタラクティブなダッシュボード
- [ ] 他の可視化ライブラリとの統合（Plotly等）

## ライセンス

このプロジェクトは学習目的で作成されています。自由に使用・改変してください。

## 作成日

2025-10-22

## 更新履歴

- 2025-10-22: プロジェクト作成、Docker環境構築
- 2025-10-22: Python 3.13対応、パッケージ最新化
