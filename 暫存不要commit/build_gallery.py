# -*- coding: utf-8 -*-
import os, base64, io
from PIL import Image

folder = "C:/Users/User/Downloads/新增資料夾"

COL_FULL     = [(5, 280), (292, 565), (577, 850)]
CARD_H_FOOD  = 314
CARD_H_ITEM  = 286
ROW_Y_FOOD   = [480, 800, 1120, 1440]
ROW_Y_ITEM   = [480, 770, 1060, 1350]

def crop(img, row, col, ry, h):
    x1, x2 = COL_FULL[col]
    return img.crop((x1, ry[row], x2, ry[row] + h))

def b64img(pil_img, w=200, h=229):
    pil_img = pil_img.resize((w, h), Image.LANCZOS)
    buf = io.BytesIO()
    pil_img.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii")

# (file, row, col, name, type, rec, note, key_effect)
CARDS_DEF = [
    # ─── 食材卡 ───────────────────────────────────────
    ("S__82583614_0.jpg", 3, 0, "龍紋牛肋", "food", True,  "辛辣30＋沉重",  "🔥 核心主力"),
    ("S__82583614_0.jpg", 0, 1, "椒鹽雞翅", "food", True,  "辛辣8",         "🌶 辛辣補充"),
    ("S__82583614_0.jpg", 0, 0, "煙燻培根", "food", True,  "沉重",           "🛡 墊底必帶"),
    ("S__82583614_0.jpg", 0, 2, "番茄炒蛋", "food", True,  "守護1",          "❤ 保理智"),
    ("S__82583614_0.jpg", 2, 2, "咕嚕煎蛋", "food", True,  "蓄力2",          "⚡ 補精力"),
    ("S__82583614_0.jpg", 2, 0, "全麥吐司", "food", True,  "輕鬆",           "😌 降煩躁"),
    ("S__82583615_0.jpg", 1, 0, "日式壽司", "food", True,  "抽牌3・一次性", "🃏 補手牌"),
    ("S__82583614_0.jpg", 1, 1, "月光貝肉", "food", True,  "分發1",          "↔ 餵多台"),
    ("S__82583614_0.jpg", 1, 2, "琥光魚片", "food", True,  "疊放1",          "⬆ 快速疊"),
    ("S__82583615_0.jpg", 0, 0, "巨葉捲心", "food", True,  "一次性・保留觸發","✨ 觸發"),
    ("S__82583614_0.jpg", 1, 0, "清蒸南瓜", "food", False, "一次性",         "普通"),
    ("S__82583614_0.jpg", 2, 1, "法棍",     "food", False, "點綴2",          "點綴限制"),
    ("S__82583615_0.jpg", 1, 2, "奶香蛋捲", "food", False, "觸發效果",       "進階研究"),
    ("S__82583614_0.jpg", 3, 1, "紅酒牛排", "food", False, "辛辣3・虛無",   "❌ 虛無"),
    ("S__82583615_0.jpg", 1, 1, "咖哩飯糰", "food", False, "壓力5",          "❌ 傷自己"),
    # ─── 調料卡 ───────────────────────────────────────
    ("S__82583617_0.jpg", 1, 0, "辣椒油",   "item", True,  "辛辣45",         "🔥 核心輸出"),
    ("S__82583617_0.jpg", 0, 2, "食鹽",     "item", True,  "守護1・保留",    "🛡 常駐防禦"),
    ("S__82583617_0.jpg", 3, 1, "烏拉肉醬", "item", True,  "守護P5・一次性", "🛡 緊急護盾"),
    ("S__82583617_0.jpg", 1, 1, "番茄醬",   "item", True,  "鎮靜3・一次性",  "😌 降抱怨傷"),
    ("S__82583617_0.jpg", 1, 2, "奶油",     "item", False, "點綴2・蓄力",    "點綴限制"),
    ("S__82583617_0.jpg", 0, 1, "花生油",   "item", False, "點綴2・強效18",  "點綴限制"),
    ("S__82583617_0.jpg", 0, 0, "白砂糖",   "item", False, "純味觸發鎮靜",   "條件觸發"),
    # ─── 工具卡 ───────────────────────────────────────
    ("S__82583618_0.jpg", 1, 0, "戰廚手套", "item", True,  "守護1",          "🛡 基礎防禦"),
    ("S__82583618_0.jpg", 1, 2, "木柄勺",   "item", True,  "提鮮6・中和2",   "✨ 提升美味"),
    ("S__82583618_0.jpg", 2, 1, "大廚上衣", "item", False, "備防3・派生",    "初期少用"),
    ("S__82583618_0.jpg", 1, 1, "倒刺鉗",   "item", False, "壓力10",         "❌ 傷自己"),
]

loaded = {}
ICONS = {}
for fname, row, col, name, typ, rec, effect, badge in CARDS_DEF:
    if fname not in loaded:
        loaded[fname] = Image.open(os.path.join(folder, fname))
    ry = ROW_Y_FOOD if typ == "food" else ROW_Y_ITEM
    h  = CARD_H_FOOD if typ == "food" else CARD_H_ITEM
    ICONS[name] = dict(b64=b64img(crop(loaded[fname], row, col, ry, h)),
                       rec=rec, effect=effect, badge=badge, typ=typ)

def card_html(name):
    d = ICONS[name]
    rec_class = "rec" if d["rec"] else "norec"
    badge_html = f'<div class="badge">{d["badge"]}</div>' if d["rec"] else ""
    return f"""<div class="card {rec_class}">
  {badge_html}
  <img src="data:image/png;base64,{d['b64']}" alt="{name}" loading="lazy">
  <div class="card-bottom">
    <div class="cname">{name}</div>
    <div class="ceff">{d['effect']}</div>
  </div>
</div>"""

def tab_section(tab_id, names):
    return '<div class="tab-content" id="' + tab_id + '">' + \
           '<div class="grid">' + "".join(card_html(n) for n in names) + "</div></div>"

food_names   = [n for _,_,_,n,t,*_ in CARDS_DEF if t=="food"]
season_names = [n for f,_,_,n,t,*_ in CARDS_DEF if t=="item" and "617" in f]
tool_names   = [n for f,_,_,n,t,*_ in CARDS_DEF if t=="item" and "618" in f]

HTML = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,user-scalable=no">
<title>烏拉餐廳 圖鑑</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#f2ece4;font-family:'Noto Sans TC',sans-serif;min-height:100vh}

/* Header */
.hdr{background:linear-gradient(135deg,#7a3010,#c05818);color:#FFD700;text-align:center;padding:10px 0 4px;font-size:1.1em;font-weight:900;letter-spacing:3px;position:sticky;top:0;z-index:100;box-shadow:0 2px 8px rgba(0,0,0,.4)}
.hdr small{display:block;font-size:.6em;color:#f0d090;font-weight:400;letter-spacing:1px;margin-top:2px}

/* Tabs */
.tabs{display:flex;position:sticky;top:44px;z-index:99;background:#3d1a08;box-shadow:0 2px 6px rgba(0,0,0,.3)}
.tab{flex:1;padding:9px 0;text-align:center;font-size:.82em;font-weight:700;color:#c8a060;cursor:pointer;border-bottom:3px solid transparent;transition:.2s}
.tab.active{color:#FFD700;border-bottom:3px solid #FFD700;background:#5c2d10}

/* Content */
.tab-content{display:none;padding:10px}
.tab-content.show{display:block}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}

/* Cards */
.card{border-radius:10px;overflow:hidden;position:relative;box-shadow:0 2px 8px rgba(0,0,0,.15);background:#fff}
.card.rec{border:3px solid #FFD700}
.card.norec{border:2px solid #bbb;opacity:.85}
.card img{width:100%;display:block}
.badge{position:absolute;top:5px;left:5px;background:rgba(0,0,0,.75);color:#FFD700;font-size:.65em;font-weight:700;padding:2px 6px;border-radius:10px;line-height:1.4}
.card-bottom{padding:5px 6px 6px;background:#fff}
.cname{font-weight:700;font-size:.82em;color:#2c1500}
.ceff{font-size:.68em;color:#666;margin-top:1px;line-height:1.3}

/* Legend */
.legend{text-align:center;font-size:.7em;color:#888;padding:6px 0 0}
.legend b{color:#B8860B}
</style>
</head>
<body>

<div class="hdr">🍳 烏拉餐廳 圖鑑<small>★金框 = 推薦帶的牌</small></div>

<div class="tabs">
  <div class="tab active" onclick="switchTab('food',this)">🥩 食材卡</div>
  <div class="tab" onclick="switchTab('season',this)">🧂 調料卡</div>
  <div class="tab" onclick="switchTab('tool',this)">🔧 工具卡</div>
</div>

""" + tab_section("food", food_names) + tab_section("season", season_names) + tab_section("tool", tool_names) + """

<script>
function switchTab(id, el) {
  document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('show'));
  document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
  document.getElementById(id).classList.add('show');
  el.classList.add('active');
  window.scrollTo(0,0);
}
document.getElementById('food').classList.add('show');
</script>
</body>
</html>"""

out = os.path.join(folder, "烏拉餐廳_圖鑑.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(HTML)

size_kb = os.path.getsize(out) // 1024
print(f"Gallery saved: {size_kb} KB")
