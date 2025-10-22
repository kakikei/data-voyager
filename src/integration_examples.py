"""
PandasとFoliumを組み合わせた実践例
CSVデータを読み込んで地図上に可視化
"""

import pandas as pd
import folium
from folium import plugins
import os

def create_maps_directory():
    """地図保存用のディレクトリを作成"""
    os.makedirs('data/maps', exist_ok=True)

def load_and_explore_data():
    """データの読み込みと探索"""
    print("=" * 50)
    print("1. データの読み込みと探索")
    print("=" * 50)

    # CSVファイルを読み込み
    df = pd.read_csv('data/cities_data.csv', encoding='utf-8-sig')

    print("【データの最初の5行】")
    print(df.head())
    print()

    print("【データの基本情報】")
    print(df.info())
    print()

    print("【基本統計量】")
    print(df.describe())
    print()

    return df

def visualize_all_cities(df):
    """すべての都市をマーカーで表示"""
    print("=" * 50)
    print("2. すべての都市をマーカーで表示")
    print("=" * 50)

    # 日本の中心付近に地図を作成
    m = folium.Map(
        location=[36.5, 138.0],
        zoom_start=5,
        tiles='OpenStreetMap'
    )

    # 各都市にマーカーを追加
    for idx, row in df.iterrows():
        folium.Marker(
            location=[row['緯度'], row['経度']],
            popup=f"""
                <b>{row['都市']}</b><br>
                人口: {row['人口']:,}人<br>
                観光スコア: {row['観光スコア']}
            """,
            tooltip=row['都市'],
            icon=folium.Icon(color='blue', icon='info-sign')
        ).add_to(m)

    m.save('data/maps/integration_01_all_cities.html')
    print("すべての都市を表示した地図を作成しました: data/maps/integration_01_all_cities.html")
    print()

def visualize_population_circles(df):
    """人口を円の大きさで表現"""
    print("=" * 50)
    print("3. 人口を円の大きさで表現")
    print("=" * 50)

    m = folium.Map(
        location=[36.5, 138.0],
        zoom_start=5,
        tiles='CartoDB positron'
    )

    # 人口に応じた円形マーカーを追加
    for idx, row in df.iterrows():
        # 人口を適切なサイズに変換（100万人 = 半径10km相当）
        radius = (row['人口'] / 100000) * 1000

        folium.Circle(
            location=[row['緯度'], row['経度']],
            radius=radius,
            popup=f"{row['都市']}: {row['人口']:,}人",
            color='blue',
            fill=True,
            fill_color='blue',
            fill_opacity=0.3
        ).add_to(m)

        # 都市名を表示
        folium.Marker(
            location=[row['緯度'], row['経度']],
            icon=folium.DivIcon(html=f"""
                <div style="font-size: 10pt; color: black; font-weight: bold;">
                    {row['都市']}
                </div>
            """)
        ).add_to(m)

    m.save('data/maps/integration_02_population_circles.html')
    print("人口を円で表現した地図を作成しました: data/maps/integration_02_population_circles.html")
    print()

def visualize_tourism_score(df):
    """観光スコアを色分けして表示"""
    print("=" * 50)
    print("4. 観光スコアを色分けして表示")
    print("=" * 50)

    m = folium.Map(
        location=[36.5, 138.0],
        zoom_start=5
    )

    # 観光スコアに応じて色を決定
    def get_color(score):
        if score >= 90:
            return 'red'
        elif score >= 80:
            return 'orange'
        elif score >= 70:
            return 'blue'
        else:
            return 'green'

    # 各都市にカラーマーカーを追加
    for idx, row in df.iterrows():
        color = get_color(row['観光スコア'])

        folium.CircleMarker(
            location=[row['緯度'], row['経度']],
            radius=15,
            popup=f"""
                <b>{row['都市']}</b><br>
                観光スコア: {row['観光スコア']}<br>
                人口: {row['人口']:,}人
            """,
            tooltip=f"{row['都市']} (スコア: {row['観光スコア']})",
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.7
        ).add_to(m)

    # 凡例を追加
    legend_html = '''
    <div style="position: fixed;
                bottom: 50px; right: 50px; width: 150px; height: 120px;
                background-color: white; border:2px solid grey; z-index:9999;
                font-size:14px; padding: 10px">
        <p><b>観光スコア</b></p>
        <p><i class="fa fa-circle" style="color:red"></i> 90以上</p>
        <p><i class="fa fa-circle" style="color:orange"></i> 80-89</p>
        <p><i class="fa fa-circle" style="color:blue"></i> 70-79</p>
        <p><i class="fa fa-circle" style="color:green"></i> 70未満</p>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(legend_html))

    m.save('data/maps/integration_03_tourism_score.html')
    print("観光スコアを色分けした地図を作成しました: data/maps/integration_03_tourism_score.html")
    print()

def analyze_and_visualize_top_cities(df):
    """データ分析：上位都市の可視化"""
    print("=" * 50)
    print("5. データ分析：人口上位5都市")
    print("=" * 50)

    # 人口でソートして上位5都市を取得
    top_cities = df.nlargest(5, '人口')
    print("【人口上位5都市】")
    print(top_cities[['都市', '人口', '観光スコア']])
    print()

    # 地図を作成
    m = folium.Map(
        location=[36.5, 138.0],
        zoom_start=5
    )

    # 上位5都市を強調表示
    for idx, row in top_cities.iterrows():
        folium.Marker(
            location=[row['緯度'], row['経度']],
            popup=f"""
                <b>{row['都市']}</b><br>
                <b style="color: red;">人口上位5位</b><br>
                人口: {row['人口']:,}人<br>
                観光スコア: {row['観光スコア']}
            """,
            tooltip=f"上位都市: {row['都市']}",
            icon=folium.Icon(color='red', icon='star')
        ).add_to(m)

    # その他の都市は小さいマーカーで表示
    other_cities = df[~df['都市'].isin(top_cities['都市'])]
    for idx, row in other_cities.iterrows():
        folium.CircleMarker(
            location=[row['緯度'], row['経度']],
            radius=5,
            popup=row['都市'],
            color='gray',
            fill=True,
            fill_opacity=0.3
        ).add_to(m)

    m.save('data/maps/integration_04_top_cities.html')
    print("人口上位5都市を強調表示した地図を作成しました: data/maps/integration_04_top_cities.html")
    print()

def create_tourist_route(df):
    """観光ルートの作成"""
    print("=" * 50)
    print("6. 観光スコアの高い都市を結ぶルート")
    print("=" * 50)

    # 観光スコアが85以上の都市を抽出
    tourist_cities = df[df['観光スコア'] >= 85].sort_values('観光スコア', ascending=False)
    print("【観光スコア85以上の都市】")
    print(tourist_cities[['都市', '観光スコア']])
    print()

    # 地図を作成
    m = folium.Map(
        location=[36.5, 138.0],
        zoom_start=5
    )

    # ルートの座標リストを作成
    route_coords = [[row['緯度'], row['経度']] for _, row in tourist_cities.iterrows()]

    # ルートを描画
    folium.PolyLine(
        route_coords,
        color='red',
        weight=3,
        opacity=0.8,
        popup='おすすめ観光ルート'
    ).add_to(m)

    # 各都市にマーカーを追加
    for idx, row in tourist_cities.iterrows():
        folium.Marker(
            location=[row['緯度'], row['経度']],
            popup=f"""
                <b>{row['都市']}</b><br>
                観光スコア: {row['観光スコア']}<br>
                人口: {row['人口']:,}人
            """,
            tooltip=row['都市'],
            icon=folium.Icon(color='green', icon='star')
        ).add_to(m)

    m.save('data/maps/integration_05_tourist_route.html')
    print("観光ルート地図を作成しました: data/maps/integration_05_tourist_route.html")
    print()

def create_heatmap_from_data(df):
    """データからヒートマップを作成"""
    print("=" * 50)
    print("7. 人口密度ヒートマップ")
    print("=" * 50)

    m = folium.Map(
        location=[36.5, 138.0],
        zoom_start=5
    )

    # 人口データを正規化してヒートマップ用に変換
    max_population = df['人口'].max()
    heat_data = [
        [row['緯度'], row['経度'], row['人口'] / max_population]
        for _, row in df.iterrows()
    ]

    # ヒートマップを追加
    plugins.HeatMap(heat_data, radius=30, blur=25, max_zoom=13).add_to(m)

    m.save('data/maps/integration_06_heatmap.html')
    print("人口密度ヒートマップを作成しました: data/maps/integration_06_heatmap.html")
    print()

def statistical_analysis(df):
    """統計分析"""
    print("=" * 50)
    print("8. 統計分析")
    print("=" * 50)

    print("【人口と観光スコアの相関】")
    correlation = df['人口'].corr(df['観光スコア'])
    print(f"相関係数: {correlation:.3f}")
    print()

    print("【観光スコアの分布】")
    print(f"平均: {df['観光スコア'].mean():.1f}")
    print(f"中央値: {df['観光スコア'].median():.1f}")
    print(f"最大: {df['観光スコア'].max()}")
    print(f"最小: {df['観光スコア'].min()}")
    print()

    print("【人口の分布】")
    print(f"平均: {df['人口'].mean():,.0f}人")
    print(f"中央値: {df['人口'].median():,.0f}人")
    print(f"最大: {df['人口'].max():,}人")
    print(f"最小: {df['人口'].min():,}人")
    print()

if __name__ == "__main__":
    # mapsディレクトリを作成
    create_maps_directory()

    # データの読み込み
    df = load_and_explore_data()

    # 各種可視化を実行
    visualize_all_cities(df)
    visualize_population_circles(df)
    visualize_tourism_score(df)
    analyze_and_visualize_top_cities(df)
    create_tourist_route(df)
    create_heatmap_from_data(df)

    # 統計分析
    statistical_analysis(df)

    print("\n" + "=" * 50)
    print("すべての統合例を実行しました！")
    print("data/mapsフォルダ内のHTMLファイルをブラウザで開いてください。")
    print("=" * 50)
