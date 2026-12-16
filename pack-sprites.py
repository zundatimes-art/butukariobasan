# 3D版用：キャラ画像を lib/sprites-data.js にまとめる
# index.html をダブルクリックで開く（file://）と、ブラウザの制限で PNG を 3D の
# テクスチャとして使えないため、画像を埋め込んだ JS を用意しておく。
# キャラ画像を差し替えたら、このフォルダで `python pack-sprites.py` を実行する。
import base64, json, os

here = os.path.dirname(os.path.abspath(__file__))
ids = ['hero', 'haruka', 'bag', 'duo', 'iwama', 'ogosho', 'setsuka', 'ai', 'mee',
       'haruka_rage', 'bag_rage', 'duo_rage', 'iwama_rage', 'ogosho_rage',
       'jitensha', 'ame', 'cart', 'queen', 'jitensha_rage', 'ame_rage', 'cart_rage', 'queen_rage', 'ui_icons', 'props', 'cutin', 'police', 'reaper', 'reaper_rage', 'reaper2', 'reaper2_rage', 'reaper3', 'reaper3_rage', 'ui_icons2', 'demo', 'demo_rage', 'senyo', 'senyo_rage', 'warikomi', 'warikomi_rage']
data = {}
for i in ids:
    with open(os.path.join(here, i + '.png'), 'rb') as f:
        data[i] = 'data:image/png;base64,' + base64.b64encode(f.read()).decode()
os.makedirs(os.path.join(here, 'lib'), exist_ok=True)
with open(os.path.join(here, 'lib', 'sprites-data.js'), 'w', encoding='utf8') as f:
    f.write('window.SPRITE_DATA=' + json.dumps(data) + '\n')
print('lib/sprites-data.js を書き出しました（%d 枚）' % len(ids))
