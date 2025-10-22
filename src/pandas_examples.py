"""
Pandasの基本的な使い方を学ぶためのサンプルコード
"""

import pandas as pd
import numpy as np

def basics():
    """Pandasの基本操作"""
    print("=" * 50)
    print("1. DataFrameの作成")
    print("=" * 50)

    # 辞書からDataFrameを作成
    data = {
        '名前': ['太郎', '花子', '次郎', '桜', '健太'],
        '年齢': [25, 30, 35, 28, 32],
        '都市': ['東京', '大阪', '名古屋', '福岡', '札幌'],
        '給料': [400000, 450000, 500000, 420000, 480000]
    }
    df = pd.DataFrame(data)
    print(df)
    print()

    # CSVファイルとして保存
    df.to_csv('data/sample_data.csv', index=False, encoding='utf-8-sig')
    print("データをsample_data.csvに保存しました")
    print()

def data_selection():
    """データの選択と抽出"""
    print("=" * 50)
    print("2. データの選択と抽出")
    print("=" * 50)

    # CSVファイルから読み込み
    df = pd.read_csv('data/sample_data.csv', encoding='utf-8-sig')

    # 特定の列を選択
    print("【列の選択】")
    print(df['名前'])
    print()

    # 複数の列を選択
    print("【複数列の選択】")
    print(df[['名前', '年齢']])
    print()

    # 条件でフィルタリング
    print("【条件フィルタリング: 年齢が30以上】")
    print(df[df['年齢'] >= 30])
    print()

    # 複数条件
    print("【複数条件: 年齢が30以上かつ給料が450000以上】")
    print(df[(df['年齢'] >= 30) & (df['給料'] >= 450000)])
    print()

def data_analysis():
    """データの分析"""
    print("=" * 50)
    print("3. データの分析")
    print("=" * 50)

    df = pd.read_csv('data/sample_data.csv', encoding='utf-8-sig')

    # 基本統計量
    print("【基本統計量】")
    print(df.describe())
    print()

    # 平均値
    print("【年齢の平均】")
    print(f"平均年齢: {df['年齢'].mean():.1f}歳")
    print()

    # 最大値・最小値
    print("【給料の最大・最小】")
    print(f"最高給料: {df['給料'].max():,}円")
    print(f"最低給料: {df['給料'].min():,}円")
    print()

    # グループ化と集計
    print("【都市ごとの平均給料】")
    print(df.groupby('都市')['給料'].mean())
    print()

def data_manipulation():
    """データの操作"""
    print("=" * 50)
    print("4. データの操作")
    print("=" * 50)

    df = pd.read_csv('data/sample_data.csv', encoding='utf-8-sig')

    # 新しい列を追加
    df['ボーナス'] = df['給料'] * 2
    print("【ボーナス列を追加】")
    print(df)
    print()

    # 列の削除
    df_copy = df.copy()
    df_copy = df_copy.drop('ボーナス', axis=1)
    print("【ボーナス列を削除】")
    print(df_copy)
    print()

    # ソート
    print("【給料で降順ソート】")
    print(df.sort_values('給料', ascending=False))
    print()

def data_merging():
    """データの結合"""
    print("=" * 50)
    print("5. データの結合")
    print("=" * 50)

    # 2つのDataFrameを作成
    df1 = pd.DataFrame({
        '社員ID': [1, 2, 3, 4],
        '名前': ['太郎', '花子', '次郎', '桜']
    })

    df2 = pd.DataFrame({
        '社員ID': [1, 2, 3, 4],
        '部署': ['営業', '開発', '人事', '営業']
    })

    # 結合
    merged_df = pd.merge(df1, df2, on='社員ID')
    print("【データフレームの結合】")
    print(merged_df)
    print()

if __name__ == "__main__":
    # 各関数を実行
    basics()
    data_selection()
    data_analysis()
    data_manipulation()
    data_merging()

    print("\n" + "=" * 50)
    print("すべての例を実行しました！")
    print("=" * 50)
