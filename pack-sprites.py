# 3D版用：キャラ画像を lib/sprites-data.js にまとめる
# index.html をダブルクリックで開く（file://）と、ブラウザの制限で PNG を 3D の
# テクスチャとして使えないため、画像を埋め込んだ JS を用意しておく。
# キャラ画像を差し替えたら、このフォルダで `python pack-sprites.py` を実行する。
import base64, json, os

here = os.path.dirname(os.path.abspath(__file__))
ids = ['hero', 'haruka', 'bag', 'duo', 'iwama', 'ogosho', 'setsuka', 'ai', 'mee',
       'haruka_rage', 'bag_rage', 'duo_rage', 'iwama_rage', 'ogosho_rage',
       'jitensha', 'ame', 'cart', 'queen', 'jitensha_rage', 'ame_rage', 'cart_rage', 'queen_rage', 'ui_icons', 'props', 'cutin', 'police', 'reaper', 'reaper_rage', 'reaper2', 'reaper2_rage', 'reaper3', 'reaper3_rage', 'ui_icons2', 'demo', 'demo_rage', 'senyo', 'senyo_rage', 'warikomi', 'warikomi_rage',
       # 耐えるゲーム（taeru.html）用：主人公の踏ん張りと、おばさんの被害者面
       'hero_brace', 'haruka_victim', 'bag_victim', 'iwama_victim', 'ogosho_victim', 'jitensha_victim', 'ame_victim',
       'cart_victim', 'queen_victim', 'demo_victim', 'senyo_victim', 'warikomi_victim',
       'haruka_fly', 'bag_fly', 'iwama_fly', 'ogosho_fly', 'jitensha_fly', 'ame_fly', 'cart_fly', 'queen_fly',
       'demo_fly', 'senyo_fly', 'warikomi_fly',
       # 通行人（後ろ姿の歩きと、逆走おばさんへの嫌な顔）
       'ped_ol', 'ped_koukou', 'ped_daigaku', 'ped_ojii', 'ped_girl',
       'ped_salary_mad', 'ped_ol_mad', 'ped_koukou_mad', 'ped_daigaku_mad', 'ped_ojii_mad', 'ped_girl_mad']
data = {}
for i in ids:
    with open(os.path.join(here, i + '.png'), 'rb') as f:
        data[i] = 'data:image/png;base64,' + base64.b64encode(f.read()).decode()
os.makedirs(os.path.join(here, 'lib'), exist_ok=True)
with open(os.path.join(here, 'lib', 'sprites-data.js'), 'w', encoding='utf8') as f:
    f.write('window.SPRITE_DATA=' + json.dumps(data) + '\n')
print('lib/sprites-data.js を書き出しました（%d 枚）' % len(ids))
