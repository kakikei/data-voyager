"""
Foliumの基本的な使い方を学ぶためのサンプルコード
"""

import folium
from folium import plugins

def basic_map():
    """基本的な地図の作成"""
    print("=" * 50)
    print("1. 基本的な地図の作成")
    print("=" * 50)

    # 東京を中心とした地図を作成
    m = folium.Map(
        location=[35.6812, 139.7671],  # 緯度、経度（東京駅）
        zoom_start=12,
        tiles='OpenStreetMap'
    )

    # HTMLファイルとして保存
    m.save('data/maps/01_basic_map.html')
    print("基本的な地図を作成しました: data/maps/01_basic_map.html")
    print()

def add_markers():
    """マーカーの追加"""
    print("=" * 50)
    print("2. マーカーの追加")
    print("=" * 50)

    # 地図を作成
    m = folium.Map(
        location=[35.6812, 139.7671],
        zoom_start=11
    )

    # シンプルなマーカーを追加
    folium.Marker(
        location=[35.6812, 139.7671],
        popup='東京駅',
        tooltip='クリックしてください',
        icon=folium.Icon(color='red', icon='info-sign')
    ).add_to(m)

    # 別の場所にマーカーを追加
    folium.Marker(
        location=[35.6586, 139.7454],
        popup='東京タワー',
        tooltip='東京タワー',
        icon=folium.Icon(color='blue', icon='tower')
    ).add_to(m)

    # スカイツリー
    folium.Marker(
        location=[35.7101, 139.8107],
        popup='東京スカイツリー',
        tooltip='東京スカイツリー',
        icon=folium.Icon(color='green', icon='star')
    ).add_to(m)

    m.save('data/maps/02_markers.html')
    print("マーカー付き地図を作成しました: data/maps/02_markers.html")
    print()

def circle_markers():
    """円形マーカーの追加"""
    print("=" * 50)
    print("3. 円形マーカーの追加")
    print("=" * 50)

    m = folium.Map(
        location=[35.6812, 139.7671],
        zoom_start=11
    )

    # 円形マーカーを追加
    folium.CircleMarker(
        location=[35.6812, 139.7671],
        radius=30,
        popup='東京駅周辺',
        color='red',
        fill=True,
        fill_color='red',
        fill_opacity=0.6
    ).add_to(m)

    # 別の円形マーカー
    folium.CircleMarker(
        location=[35.6586, 139.7454],
        radius=20,
        popup='東京タワー周辺',
        color='blue',
        fill=True,
        fill_color='blue',
        fill_opacity=0.4
    ).add_to(m)

    m.save('data/maps/03_circle_markers.html')
    print("円形マーカー付き地図を作成しました: data/maps/03_circle_markers.html")
    print()

def different_tiles():
    """異なる地図タイルの使用"""
    print("=" * 50)
    print("4. 異なる地図タイルの使用")
    print("=" * 50)

    # OpenStreetMap (デフォルト)
    m1 = folium.Map(
        location=[35.6812, 139.7671],
        zoom_start=12,
        tiles='OpenStreetMap'
    )
    m1.save('data/maps/04_tile_openstreetmap.html')
    print("OpenStreetMap: data/maps/04_tile_openstreetmap.html")

    # CartoDB Dark Matter
    m2 = folium.Map(
        location=[35.6812, 139.7671],
        zoom_start=12,
        tiles='CartoDB dark_matter'
    )
    m2.save('data/maps/04_tile_darkmatter.html')
    print("CartoDB Dark Matter: data/maps/04_tile_darkmatter.html")

    # CartoDB Positron
    m3 = folium.Map(
        location=[35.6812, 139.7671],
        zoom_start=12,
        tiles='CartoDB positron'
    )
    m3.save('data/maps/04_tile_positron.html')
    print("CartoDB Positron: data/maps/04_tile_positron.html")
    print()

def add_polyline():
    """ポリライン（線）の追加"""
    print("=" * 50)
    print("5. ポリライン（線）の追加")
    print("=" * 50)

    m = folium.Map(
        location=[35.6812, 139.7671],
        zoom_start=12
    )

    # 複数のポイントを結ぶ線を描画
    points = [
        [35.6812, 139.7671],  # 東京駅
        [35.6586, 139.7454],  # 東京タワー
        [35.7101, 139.8107],  # スカイツリー
        [35.6812, 139.7671]   # 東京駅（戻る）
    ]

    folium.PolyLine(
        points,
        color='red',
        weight=3,
        opacity=0.8,
        popup='観光ルート'
    ).add_to(m)

    # 各ポイントにマーカーも追加
    for point in points[:-1]:
        folium.CircleMarker(
            location=point,
            radius=5,
            color='blue',
            fill=True,
            fill_color='blue'
        ).add_to(m)

    m.save('data/maps/05_polyline.html')
    print("ポリライン付き地図を作成しました: data/maps/05_polyline.html")
    print()

def add_polygon():
    """ポリゴン（多角形）の追加"""
    print("=" * 50)
    print("6. ポリゴン（多角形）の追加")
    print("=" * 50)

    m = folium.Map(
        location=[35.6812, 139.7671],
        zoom_start=13
    )

    # エリアを表すポリゴンを作成
    points = [
        [35.6812, 139.7671],
        [35.6812, 139.8000],
        [35.7000, 139.8000],
        [35.7000, 139.7671]
    ]

    folium.Polygon(
        points,
        color='green',
        weight=2,
        fill=True,
        fill_color='green',
        fill_opacity=0.3,
        popup='指定エリア'
    ).add_to(m)

    m.save('data/maps/06_polygon.html')
    print("ポリゴン付き地図を作成しました: data/maps/06_polygon.html")
    print()

def heatmap_example():
    """ヒートマップの作成"""
    print("=" * 50)
    print("7. ヒートマップの作成")
    print("=" * 50)

    m = folium.Map(
        location=[35.6812, 139.7671],
        zoom_start=11
    )

    # ヒートマップ用のデータ（緯度、経度、重み）
    heat_data = [
        [35.6812, 139.7671, 0.8],
        [35.6586, 139.7454, 0.6],
        [35.7101, 139.8107, 0.9],
        [35.6762, 139.6503, 0.5],
        [35.6895, 139.6917, 0.7],
        [35.6940, 139.7036, 0.4],
        [35.6938, 139.7034, 0.3],
    ]

    # ヒートマッププラグインを追加
    plugins.HeatMap(heat_data, radius=15).add_to(m)

    m.save('data/maps/07_heatmap.html')
    print("ヒートマップを作成しました: data/maps/07_heatmap.html")
    print()

if __name__ == "__main__":
    # mapsディレクトリを作成
    import os
    os.makedirs('data/maps', exist_ok=True)

    # 各関数を実行
    basic_map()
    add_markers()
    circle_markers()
    different_tiles()
    add_polyline()
    add_polygon()
    heatmap_example()

    print("\n" + "=" * 50)
    print("すべての例を実行しました！")
    print("data/mapsフォルダ内のHTMLファイルをブラウザで開いてください。")
    print("=" * 50)
