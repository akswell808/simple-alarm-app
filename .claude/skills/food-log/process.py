#!/usr/bin/env python3
"""
食事記録を diet_all.md に追記するスクリプト
"""
import sys
import re
from datetime import datetime
from pathlib import Path

# ファイルパス
DIET_FILE = Path(__file__).parent.parent.parent.parent / 'diet-data' / 'diet_all.md'

def get_weekday(date_str):
    """YYYY/MM/DD -> 曜日"""
    try:
        y, m, d = map(int, date_str.split('/'))
        weekdays = ['月', '火', '水', '木', '金', '土', '日']
        dt = datetime(y, m, d)
        return weekdays[dt.weekday()]
    except:
        return '？'

def parse_csv_line(line):
    """CSV形式の行をパース"""
    parts = [p.strip() for p in line.split(',')]
    if len(parts) >= 8:
        return {
            'date': parts[0],
            'meal_time': parts[1],
            'food': parts[2],
            'cal': parts[3],
            'protein': parts[4],
            'fat': parts[5],
            'carb': parts[6],
            'type': parts[7],
            'notes': parts[8] if len(parts) > 8 else ''
        }
    return None

def add_food_log(data):
    """食事記録を diet_all.md に追記"""
    if not DIET_FILE.exists():
        print(f'❌ ファイルが見つかりません: {DIET_FILE}')
        return False

    date = data['date']
    weekday = get_weekday(date)
    meal_time = data['meal_time']
    food = data['food']
    cal = data['cal']
    protein = data['protein']
    fat = data['fat']
    carb = data['carb']
    food_type = data['type']
    notes = data['notes']

    # テーブル行を作成
    row = f"| {date} | {weekday} | {meal_time} | {food} | {cal} | {protein} | {fat} | {carb} | {food_type} | {notes} | |"

    # ファイルに追記
    try:
        with open(DIET_FILE, 'a', encoding='utf-8') as f:
            f.write(row + '\n')

        print(f'✅ 追記完了: {date} {meal_time} - {food}')
        return True
    except Exception as e:
        print(f'❌ エラー: {e}')
        return False

def main():
    if len(sys.argv) < 2:
        print('使用法: process.py "2026/05/11,朝,卵,150,12,10,1,自炊,"')
        return False

    line = sys.argv[1]
    data = parse_csv_line(line)

    if not data:
        print(f'❌ パース失敗: {line}')
        return False

    success = add_food_log(data)
    return success

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
