#!/bin/bash

# Data Voyager 実行スクリプト

# 色付き出力用
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Data Voyager - Pandas & Folium 学習${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# 引数をチェック
if [ -z "$1" ]; then
    echo -e "${YELLOW}使い方:${NC}"
    echo "  ./run.sh pandas      - Pandasの基本例を実行"
    echo "  ./run.sh folium      - Foliumの基本例を実行"
    echo "  ./run.sh integration - Pandas+Foliumの統合例を実行"
    echo "  ./run.sh all         - すべての例を実行"
    echo "  ./run.sh bash        - コンテナのbashに入る"
    echo ""
    exit 1
fi

case "$1" in
    pandas)
        echo -e "${GREEN}Pandasの基本例を実行します...${NC}"
        docker-compose run --rm data-voyager python src/pandas_examples.py
        ;;
    folium)
        echo -e "${GREEN}Foliumの基本例を実行します...${NC}"
        docker-compose run --rm data-voyager python src/folium_examples.py
        ;;
    integration)
        echo -e "${GREEN}統合例を実行します...${NC}"
        docker-compose run --rm data-voyager python src/integration_examples.py
        ;;
    all)
        echo -e "${GREEN}すべての例を順番に実行します...${NC}"
        echo ""
        echo -e "${BLUE}[1/3] Pandasの例${NC}"
        docker-compose run --rm data-voyager python src/pandas_examples.py
        echo ""
        echo -e "${BLUE}[2/3] Foliumの例${NC}"
        docker-compose run --rm data-voyager python src/folium_examples.py
        echo ""
        echo -e "${BLUE}[3/3] 統合例${NC}"
        docker-compose run --rm data-voyager python src/integration_examples.py
        ;;
    bash)
        echo -e "${GREEN}コンテナのbashに入ります...${NC}"
        docker-compose run --rm data-voyager /bin/bash
        ;;
    *)
        echo -e "${YELLOW}エラー: 不明なコマンド '$1'${NC}"
        echo "使用可能なコマンド: pandas, folium, integration, all, bash"
        exit 1
        ;;
esac

echo ""
echo -e "${GREEN}完了！${NC}"
if [ "$1" != "bash" ]; then
    echo -e "生成された地図は ${BLUE}data/maps/${NC} ディレクトリにあります。"
fi
