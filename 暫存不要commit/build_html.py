# -*- coding: utf-8 -*-
import os, base64, io
from PIL import Image

folder = "C:/Users/User/Downloads/新增資料夾"

# ── 整張卡牌裁切座標 ─────────────────────────────────
# 每欄的 x 範圍（卡牌左邊框到右邊框）
COL_FULL = [(5, 280), (292, 565), (577, 850)]
# 食材卡行距 320px（480→800），保留 6px 間距
CARD_H_FOOD = 314
# 調料/工具卡行距 290px（480→770），保留 4px 間距
CARD_H_ITEM = 286

ROW_Y_FOOD = [480, 800, 1120, 1440]
ROW_Y_ITEM = [480, 770, 1060, 1350]

def crop(img, fname, row, col, ry, typ):
    x1, x2 = COL_FULL[col]
    h = CARD_H_FOOD if typ == "food" else CARD_H_ITEM
    y = ry[row]
    return img.crop((x1, y, x2, y + h))

def b64img(pil_img, w=80, h=92):
    # 維持卡牌直向比例（275:314 ≈ 0.875）
    pil_img = pil_img.resize((w, h), Image.LANCZOS)
    buf = io.BytesIO()
    pil_img.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii")

CARDS_DEF = [
    ("S__82583614_0.jpg", 0, 0, "煙燻培根", "food"),
    ("S__82583614_0.jpg", 0, 1, "椒鹽雞翅", "food"),
    ("S__82583614_0.jpg", 0, 2, "番茄炒蛋", "food"),
    ("S__82583614_0.jpg", 1, 0, "清蒸南瓜", "food"),
    ("S__82583614_0.jpg", 1, 1, "月光貝肉", "food"),
    ("S__82583614_0.jpg", 1, 2, "琥光魚片", "food"),
    ("S__82583614_0.jpg", 2, 0, "全麥吐司", "food"),
    ("S__82583614_0.jpg", 2, 1, "法棍",     "food"),
    ("S__82583614_0.jpg", 2, 2, "咕嚕煎蛋", "food"),
    ("S__82583614_0.jpg", 3, 0, "龍紋牛肋", "food"),
    ("S__82583614_0.jpg", 3, 1, "紅酒牛排", "food"),
    ("S__82583615_0.jpg", 0, 0, "巨葉捲心", "food"),
    ("S__82583615_0.jpg", 1, 0, "日式壽司", "food"),
    ("S__82583615_0.jpg", 1, 1, "咖哩飯糰", "food"),
    ("S__82583615_0.jpg", 1, 2, "奶香蛋捲", "food"),
    ("S__82583617_0.jpg", 0, 0, "白砂糖",   "item"),
    ("S__82583617_0.jpg", 0, 1, "花生油",   "item"),
    ("S__82583617_0.jpg", 0, 2, "食鹽",     "item"),
    ("S__82583617_0.jpg", 1, 0, "辣椒油",   "item"),
    ("S__82583617_0.jpg", 1, 1, "番茄醬",   "item"),
    ("S__82583617_0.jpg", 1, 2, "奶油",     "item"),
    ("S__82583617_0.jpg", 3, 1, "烏拉肉醬", "item"),
    ("S__82583618_0.jpg", 1, 0, "戰廚手套", "item"),
    ("S__82583618_0.jpg", 1, 1, "倒刺鉗",   "item"),
    ("S__82583618_0.jpg", 1, 2, "木柄勺",   "item"),
    ("S__82583618_0.jpg", 2, 1, "大廚上衣", "item"),
]

loaded = {}
ICONS = {}
for fname, row, col, name, typ in CARDS_DEF:
    if fname not in loaded:
        loaded[fname] = Image.open(os.path.join(folder, fname))
    ry = ROW_Y_FOOD if typ == "food" else ROW_Y_ITEM
    ICONS[name] = b64img(crop(loaded[fname], fname, row, col, ry, typ))

print(f"Loaded {len(ICONS)} icons")

def img_tag(name, cls="card-icon"):
    d = ICONS.get(name, "")
    if d:
        return f'<img src="data:image/png;base64,{d}" class="{cls}" alt="{name}">'
    return f'<div class="{cls}" style="background:#333;display:flex;align-items:center;justify-content:center;color:#888;">?</div>'

def tag(color, text):
    return f'<span class="tag tag-{color}">{text}</span>'

def game_card(card_cls, badge_cls, badge_text, name, tags_html, rating_html, note):
    return f"""
    <div class="game-card {card_cls}">
      {img_tag(name)}
      <div class="card-name">{name}</div>
      <div class="card-effect">{tags_html}</div>
      <div class="card-rating">{rating_html}</div>
      <div class="card-note">{note}</div>
    </div>"""

def deck_item(name, role, border_color):
    return f"""
      <div class="deck-item" style="border-left-color:{border_color}">
        {img_tag(name, "deck-icon")}
        <div class="dname">{name}</div>
        <div class="drole">{role}</div>
      </div>"""

def stars(n): return '<span class="stars">' + "⭐"*n + "</span>"
banned = '<span class="banned">❌ 不帶</span>'

# ── 食材卡 ──────────────────────────────────────────
food_section = ""
food_cards = [
    ("龍紋牛肋", tag("red","辛辣 30")+tag("purple","沉重"), stars(5), "🔑 最強食材，核心主力"),
    ("椒鹽雞翅", tag("red","辛辣 8"), stars(3), "辛辣補充"),
    ("番茄炒蛋", tag("blue","守護 1"), stars(3), "穩定防禦保理智"),
    ("煙燻培根", tag("purple","沉重"), stars(3), "墊底防攪亂必備"),
    ("咕嚕煎蛋", tag("orange","蓄力 2"), stars(3), "下回合補精力"),
    ("全麥吐司", tag("green","輕鬆"), stars(3), "降顧客煩躁必備"),
    ("日式壽司", tag("blue","抽牌 3")+tag("yellow","一次性"), stars(3), "手牌不足時救急"),
    ("月光貝肉", tag("green","分發 1"), stars(2), "同時餵所有料理台"),
    ("琥光魚片", tag("green","疊放 1"), stars(2), "快速疊食材"),
    ("巨葉捲心", tag("yellow","一次性")+tag("blue","保留觸發"), stars(2), "條件觸發，進階用"),
    ("清蒸南瓜", tag("yellow","一次性"), stars(2), "用完即銷毀"),
    ("法棍",     tag("orange","點綴 2"), stars(2), "點綴限制，新手少用"),
    ("奶香蛋捲", tag("green","觸發效果"), stars(2), "進階研究"),
    ("紅酒牛排", tag("red","辛辣 3")+tag("yellow","虛無"), banned, "虛無風險高"),
    ("咖哩飯糰", tag("red","壓力 5"), banned, "傷自己理智，絕對不帶"),
]
for name, tags_html, rating, note in food_cards:
    food_section += game_card("card-ingredient","badge-ingredient","食材卡",name,tags_html,rating,note)

# ── 調料卡 ──────────────────────────────────────────
season_section = ""
season_cards = [
    ("辣椒油",   tag("red","辛辣 45"), stars(5), "🔑 核心輸出必帶"),
    ("食鹽",     tag("blue","守護 1")+tag("blue","保留"), stars(4), "常駐手牌，穩定防禦"),
    ("烏拉肉醬", tag("orange","點綴 2")+tag("blue","守護 P5")+tag("yellow","一次性"), stars(4), "緊急護盾最強"),
    ("番茄醬",   tag("purple","鎮靜 3")+tag("yellow","一次性"), stars(3), "抱怨傷害 -25%"),
    ("奶油",     tag("orange","點綴 2")+tag("orange","蓄力"), stars(2), "需先有食材才能放"),
    ("花生油",   tag("orange","點綴 2")+tag("green","強效 18"), stars(2), "需先有食材才能放"),
    ("白砂糖",   tag("purple","純味觸發鎮靜"), stars(2), "條件觸發"),
]
for name, tags_html, rating, note in season_cards:
    season_section += game_card("card-seasoning","badge-seasoning","調料卡",name,tags_html,rating,note)

# ── 工具卡 ──────────────────────────────────────────
tool_section = ""
tool_cards = [
    ("戰廚手套", tag("blue","守護 1"), stars(3), "簡單好用"),
    ("木柄勺",   tag("green","提鮮 6")+tag("green","中和 2"), stars(3), "提升全部食材美味"),
    ("大廚上衣", tag("blue","備防 3")+tag("purple","派生"), stars(2), "初期用處不大"),
    ("倒刺鉗",   tag("red","壓力 10")+tag("orange","蓄力 1")+tag("green","提鮮 6"), banned, "壓力傷自己，絕對不帶"),
]
for name, tags_html, rating, note in tool_cards:
    tool_section += game_card("card-tool","badge-tool","工具卡",name,tags_html,rating,note)

# ── 推薦牌組 ──────────────────────────────────────
deck_food_items = [
    ("龍紋牛肋","辛辣30＋沉重","#4a7a1e"),("椒鹽雞翅","補辛辣輸出","#4a7a1e"),
    ("番茄炒蛋","守護保理智","#4a7a1e"), ("咕嚕煎蛋","蓄力補精力","#4a7a1e"),
    ("煙燻培根","沉重墊底防攪亂","#4a7a1e"),("全麥吐司","輕鬆降顧客煩躁","#4a7a1e"),
    ("日式壽司","抽牌3補手牌","#4a7a1e"), ("月光貝肉","分發餵多台","#4a7a1e"),
    ("琥光魚片","疊放快速疊材","#4a7a1e"),("巨葉捲心","觸發補充效果","#4a7a1e"),
]
deck_item_items = [
    ("辣椒油",  "辛辣45 核心輸出","#8b1a5a"),  ("食鹽",    "守護＋保留 常駐","#8b1a5a"),
    ("烏拉肉醬","守護P5 緊急護盾","#8b1a5a"),  ("木柄勺",  "提鮮＋中和 提升","#1a5a8b"),
    ("戰廚手套","守護1 基礎防禦","#1a5a8b"),   ("番茄醬",  "鎮靜 降抱怨傷害","#8b1a5a"),
]
deck_food_html = "".join(deck_item(n,r,c) for n,r,c in deck_food_items)
deck_item_html = "".join(deck_item(n,r,c) for n,r,c in deck_item_items)

formula_html = f"""
    <div class="formula-box">
      <div class="formula-label">🔥 核心出牌公式</div>
      <div class="formula-row">
        <div class="formula-card">{img_tag("煙燻培根","fml-icon")}<span>沉重墊底</span></div>
        <div class="formula-plus">＋</div>
        <div class="formula-card">{img_tag("龍紋牛肋","fml-icon")}<span>辛辣 30</span></div>
        <div class="formula-plus">＋</div>
        <div class="formula-card">{img_tag("辣椒油","fml-icon")}<span>辛辣 45</span></div>
        <div class="formula-plus">＝</div>
        <div class="formula-result">辛辣 75<br>秒殺顧客 🔥</div>
      </div>
      <div class="formula-sub">備用：{img_tag("椒鹽雞翅","fml-icon-sm")} 椒鹽雞翅（辛辣8）＋ {img_tag("辣椒油","fml-icon-sm")} 辣椒油（辛辣45）＝ 辛辣 53</div>
    </div>"""

HTML = f"""<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>烏拉餐廳 新手攻略</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#1a0e08;color:#f0e6d3;font-family:'Noto Sans TC',sans-serif;padding:14px;background-image:radial-gradient(ellipse at top,#3d1f0a 0%,#1a0e08 60%)}}
.card-icon{{width:80px;height:92px;object-fit:cover;border-radius:6px;display:block;margin:0 auto 4px}}
.deck-icon{{width:65px;height:74px;object-fit:cover;border-radius:5px;display:block;margin:0 auto 4px}}
.fml-icon{{width:55px;height:63px;object-fit:cover;border-radius:5px;display:block;margin:0 auto 3px}}
.fml-icon-sm{{width:24px;height:28px;object-fit:cover;border-radius:3px;display:inline-block;vertical-align:middle}}
.page-title{{text-align:center;padding:22px 14px 14px;background:linear-gradient(135deg,#8B4513,#D2691E,#8B4513);border-radius:14px;margin-bottom:18px;border:3px solid #D2691E;box-shadow:0 4px 20px rgba(210,105,30,.4)}}
.page-title h1{{font-size:1.9em;font-weight:900;color:#FFD700;letter-spacing:4px;text-shadow:2px 2px 8px rgba(0,0,0,.8)}}
.page-title p{{color:#f0d090;margin-top:5px;font-size:.85em}}
.section{{margin-bottom:20px}}
.section-title{{display:flex;align-items:center;gap:8px;font-size:1.05em;font-weight:700;color:#FFD700;padding:8px 13px;margin-bottom:11px;background:linear-gradient(90deg,#3d2010,transparent);border-left:4px solid #D2691E;border-radius:0 8px 8px 0}}
.resource-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:7px}}
.resource-card{{background:linear-gradient(135deg,#2d1a0a,#1a0e08);border:2px solid #5c3317;border-radius:10px;padding:10px 7px;text-align:center}}
.resource-card .icon{{font-size:1.5em;margin-bottom:3px}}
.resource-card .name{{font-weight:700;color:#FFD700;font-size:.85em}}
.resource-card .desc{{font-size:.7em;color:#c8a882;margin-top:3px;line-height:1.4}}
.card-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:9px}}
.game-card{{border-radius:11px;padding:8px;border:2px solid;position:relative;overflow:hidden;text-align:center}}
.game-card::before{{content:'';position:absolute;top:0;left:0;right:0;height:3px}}
.card-ingredient{{background:linear-gradient(135deg,#1e2d10,#111a08);border-color:#4a7a1e}}
.card-ingredient::before{{background:linear-gradient(90deg,#4a7a1e,#7ab82e)}}
.card-seasoning{{background:linear-gradient(135deg,#2d1020,#1a0812);border-color:#8b1a5a}}
.card-seasoning::before{{background:linear-gradient(90deg,#8b1a5a,#cc3388)}}
.card-tool{{background:linear-gradient(135deg,#10182d,#080e1a);border-color:#1a5a8b}}
.card-tool::before{{background:linear-gradient(90deg,#1a5a8b,#3388cc)}}
.card-name{{font-weight:700;font-size:.85em;color:#fff;margin-bottom:3px}}
.card-effect{{font-size:.68em;color:#c8a882;line-height:1.5;margin-bottom:3px}}
.tag{{display:inline-block;font-size:.65em;padding:1px 5px;border-radius:4px;margin:1px;font-weight:700}}
.tag-red{{background:#5a1010;color:#ff8888;border:1px solid #aa3333}}
.tag-orange{{background:#5a3010;color:#ffb888;border:1px solid #aa6633}}
.tag-green{{background:#1a4010;color:#88ff88;border:1px solid #339933}}
.tag-blue{{background:#101a5a;color:#8888ff;border:1px solid #3333aa}}
.tag-purple{{background:#3a1060;color:#cc88ff;border:1px solid #7733aa}}
.tag-yellow{{background:#4a3a00;color:#FFD700;border:1px solid #aa8800}}
.stars{{color:#FFD700;font-size:.78em}}
.banned{{color:#ff4444;font-weight:700;font-size:.74em}}
.card-note{{font-size:.64em;color:#a0825a;margin-top:2px;font-style:italic}}
.deck-section{{background:linear-gradient(135deg,#1e1408,#120e04);border:2px solid #8B4513;border-radius:13px;padding:14px}}
.deck-title{{font-weight:700;color:#FFD700;font-size:.92em;margin-bottom:9px}}
.deck-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:7px}}
.deck-item{{background:rgba(255,255,255,.05);border-radius:8px;padding:7px;border-left:3px solid;text-align:center}}
.dname{{font-weight:700;color:#fff;font-size:.78em}}
.drole{{color:#a0825a;font-size:.68em;margin-top:2px}}
hr{{border:none;border-top:1px solid #3d2010;margin:10px 0}}
.formula-box{{background:#0d0a04;border:2px solid #D2691E;border-radius:12px;padding:13px;text-align:center;margin-top:11px}}
.formula-label{{color:#a0825a;font-size:.8em;margin-bottom:9px}}
.formula-row{{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:6px;font-size:.83em;margin-bottom:5px}}
.formula-card{{background:#2d1a0a;border:1px solid #8B4513;border-radius:8px;padding:6px 9px;color:#FFD700;font-weight:700;display:flex;flex-direction:column;align-items:center;gap:2px;font-size:.8em}}
.formula-plus{{color:#D2691E;font-size:1.2em;font-weight:900}}
.formula-result{{background:linear-gradient(135deg,#5a1010,#3d0a0a);border:2px solid #ff4444;border-radius:10px;padding:7px 13px;color:#ff8888;font-weight:900;font-size:.95em}}
.formula-sub{{color:#a0825a;font-size:.72em;margin-top:6px;display:flex;align-items:center;justify-content:center;gap:4px;flex-wrap:wrap}}
.priority-list{{display:flex;flex-direction:column;gap:7px}}
.priority-item{{display:flex;align-items:flex-start;gap:9px;background:linear-gradient(135deg,#1e1408,#120e04);border-radius:10px;padding:9px 11px;border:1px solid #3d2010}}
.priority-num{{min-width:32px;height:32px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:.95em;flex-shrink:0}}
.p1{{background:#8B0000;color:#ff9999;border:2px solid #ff4444}}
.p2{{background:#8B4500;color:#ffbb99;border:2px solid #ff8844}}
.p3{{background:#5a7a00;color:#ddff99;border:2px solid #aadd22}}
.p4{{background:#2d4080;color:#99bbff;border:2px solid #5588ff}}
.ptitle{{font-weight:700;font-size:.88em;margin-bottom:3px}}
.pdesc{{font-size:.76em;color:#a0825a;line-height:1.5}}
.intent-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:9px}}
.intent-card{{background:linear-gradient(135deg,#1e1408,#120e04);border-radius:12px;padding:11px;border:2px solid}}
.intent-danger{{border-color:#8B0000}}
.intent-warning{{border-color:#8B4500}}
.intent-header{{display:flex;align-items:center;gap:7px;margin-bottom:7px}}
.intent-icon{{font-size:1.3em}}
.intent-name{{font-weight:700;font-size:.92em}}
.intent-card ul{{padding-left:0;list-style:none}}
.intent-card li{{font-size:.77em;color:#c8a882;padding:2px 0 2px 12px;position:relative}}
.intent-card li::before{{content:'›';position:absolute;left:0;color:#D2691E;font-weight:700}}
.mistake-grid{{display:flex;flex-direction:column;gap:6px}}
.mistake-row{{display:grid;grid-template-columns:1fr 1fr;gap:7px}}
.mistake-bad,.mistake-good{{border-radius:8px;padding:7px 9px;font-size:.78em}}
.mistake-bad{{background:#200808;border:1px solid #5a1010;color:#ff9999}}
.mistake-good{{background:#081a08;border:1px solid #1a5a1a;color:#99ff99}}
.mistake-bad::before{{content:'❌ '}}
.mistake-good::before{{content:'✅ '}}
.glossary-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(185px,1fr));gap:6px}}
.glossary-item{{background:linear-gradient(135deg,#1e1408,#120e04);border-radius:8px;padding:8px 9px;border-left:3px solid #8B4513}}
.gname{{font-weight:700;color:#FFD700;font-size:.83em;margin-bottom:2px}}
.gdesc{{font-size:.73em;color:#a0825a;line-height:1.4}}
@media(max-width:480px){{.deck-grid{{grid-template-columns:repeat(3,1fr)}}.mistake-row{{grid-template-columns:1fr}}}}
</style>
</head>
<body>

<div class="page-title">
  <h1>🍳 烏拉餐廳</h1>
  <p>新手完整攻略 · 牌組 · 策略 · 顧客應對</p>
</div>

<div class="section">
  <div class="section-title">⚡ 核心資源</div>
  <div class="resource-grid">
    <div class="resource-card"><div class="icon">🔋</div><div class="name">精力</div><div class="desc">每回合恢復滿<br>用來打出卡牌</div></div>
    <div class="resource-card"><div class="icon">🧠</div><div class="name">理智</div><div class="desc">玩家血量<br>歸 0 就輸</div></div>
    <div class="resource-card"><div class="icon">🛡️</div><div class="name">堅定值</div><div class="desc">防禦值<br>抵擋傷害</div></div>
    <div class="resource-card"><div class="icon">😤</div><div class="name">煩躁值</div><div class="desc">每回合增長<br>太高觸發抱怨</div></div>
    <div class="resource-card"><div class="icon">🍽️</div><div class="name">饑餓值</div><div class="desc">顧客需求<br>扣到 0 就滿足</div></div>
  </div>
</div>

<div class="section">
  <div class="section-title">🥩 食材卡（已解鎖）</div>
  <div class="card-grid">{food_section}</div>
</div>

<div class="section">
  <div class="section-title">🧂 調料卡（已解鎖）</div>
  <div class="card-grid">{season_section}</div>
</div>

<div class="section">
  <div class="section-title">🔧 工具卡（已解鎖）</div>
  <div class="card-grid">{tool_section}</div>
</div>

<div class="section">
  <div class="section-title">🎴 新手推薦牌組</div>
  <div class="deck-section">
    <div class="deck-title">🥩 食材卡 10 張</div>
    <div class="deck-grid">{deck_food_html}</div>
    <hr>
    <div class="deck-title">🧂🔧 調料＋工具卡 6 張</div>
    <div class="deck-grid">{deck_item_html}</div>
    {formula_html}
  </div>
</div>

<div class="section">
  <div class="section-title">👥 顧客處理順序</div>
  <div class="priority-list">
    <div class="priority-item"><div class="priority-num p1">1</div><div><div class="ptitle">🌀 攪亂意圖 — 最優先！</div><div class="pdesc">會打亂場上所有食材<br>→ 立刻上菜給他<br>→ 上不了菜：放煙燻培根（沉重）墊底</div></div></div>
    <div class="priority-item"><div class="priority-num p2">2</div><div><div class="ptitle">😡 抱怨意圖＋高煩躁</div><div class="pdesc">煩躁越高扣理智越重<br>→ 能上菜就立刻上菜<br>→ 上不了菜：疊護盾（烏拉肉醬 / 食鹽 / 戰廚手套）</div></div></div>
    <div class="priority-item"><div class="priority-num p3">3</div><div><div class="ptitle">😐 低饑餓值顧客</div><div class="pdesc">隨便一道料理清掉，騰出料理台</div></div></div>
    <div class="priority-item"><div class="priority-num p4">4</div><div><div class="ptitle">😊 其他正常顧客</div><div class="pdesc">辛辣組合依序秒殺</div></div></div>
  </div>
</div>

<div class="section">
  <div class="section-title">🎯 意圖應對</div>
  <div class="intent-grid">
    <div class="intent-card intent-danger">
      <div class="intent-header"><div class="intent-icon">🌀</div><div class="intent-name" style="color:#ff6666">攪亂意圖</div></div>
      <ul>
        <li>立刻上菜（最優先）</li>
        <li>放<b>煙燻培根</b>墊底（沉重保護下方）</li>
        <li><b>龍紋牛肋</b>也有沉重效果</li>
        <li>沉重只保護自身和下方，上方還是會飛</li>
      </ul>
    </div>
    <div class="intent-card intent-warning">
      <div class="intent-header"><div class="intent-icon">😡</div><div class="intent-name" style="color:#ffaa66">抱怨意圖</div></div>
      <ul>
        <li>能上菜就上菜清掉</li>
        <li><b>烏拉肉醬</b>（守護P5）最強護盾</li>
        <li><b>食鹽</b>（守護1＋保留）常駐手牌</li>
        <li><b>番茄醬</b>（鎮靜）抱怨傷害 -25%</li>
        <li><b>全麥吐司</b>（輕鬆）降低煩躁值</li>
      </ul>
    </div>
  </div>
</div>

<div class="section">
  <div class="section-title">⚠️ 新手地雷</div>
  <div class="mistake-grid">
    <div class="mistake-row"><div class="mistake-bad">精力全花同一道菜</div><div class="mistake-good">留精力開第二台備菜</div></div>
    <div class="mistake-row"><div class="mistake-bad">調料卡放在空台</div><div class="mistake-good">先有食材卡才能放調料</div></div>
    <div class="mistake-row"><div class="mistake-bad">先服務最餓的顧客</div><div class="mistake-good">先服務最煩躁的顧客</div></div>
    <div class="mistake-row"><div class="mistake-bad">料理台全部塞滿</div><div class="mistake-good">保留至少一個空位</div></div>
    <div class="mistake-row"><div class="mistake-bad">帶紅酒牛排（虛無）</div><div class="mistake-good">新手不帶虛無牌</div></div>
    <div class="mistake-row"><div class="mistake-bad">帶咖哩飯糰/倒刺鉗（壓力）</div><div class="mistake-good">不帶傷自己的牌</div></div>
  </div>
</div>

<div class="section">
  <div class="section-title">📖 名詞速查</div>
  <div class="glossary-grid">
    <div class="glossary-item"><div class="gname">壓力</div><div class="gdesc">扣玩家理智</div></div>
    <div class="glossary-item"><div class="gname">冥想</div><div class="gdesc">恢復玩家理智</div></div>
    <div class="glossary-item"><div class="gname">提神</div><div class="gdesc">立即獲得精力</div></div>
    <div class="glossary-item"><div class="gname">蓄力</div><div class="gdesc">下回合獲得精力</div></div>
    <div class="glossary-item"><div class="gname">守護</div><div class="gdesc">立即獲得堅定值</div></div>
    <div class="glossary-item"><div class="gname">備防</div><div class="gdesc">下回合獲得堅定值</div></div>
    <div class="glossary-item"><div class="gname">一次性</div><div class="gdesc">打出後直接銷毀，不進棄牌堆</div></div>
    <div class="glossary-item"><div class="gname">虛無</div><div class="gdesc">回合結束仍在手牌則本局銷毀</div></div>
    <div class="glossary-item"><div class="gname">保留</div><div class="gdesc">回合結束仍在手牌不進棄牌堆</div></div>
    <div class="glossary-item"><div class="gname">沉重</div><div class="gdesc">保護自身及下方食材不被移動</div></div>
    <div class="glossary-item"><div class="gname">點綴</div><div class="gdesc">只能放在已有食材的料理上</div></div>
    <div class="glossary-item"><div class="gname">疊放 X</div><div class="gdesc">在目標料理台放置 X 次</div></div>
    <div class="glossary-item"><div class="gname">分發 X</div><div class="gdesc">在所有料理台放置 X 次</div></div>
    <div class="glossary-item"><div class="gname">辛辣 X</div><div class="gdesc">饑餓值 &lt; 辛辣值時饑餓直接歸 0</div></div>
    <div class="glossary-item"><div class="gname">輕鬆</div><div class="gdesc">降低顧客煩躁值</div></div>
    <div class="glossary-item"><div class="gname">鎮靜</div><div class="gdesc">抱怨傷害降低 25%</div></div>
    <div class="glossary-item"><div class="gname">飽腹</div><div class="gdesc">X 回合內煩躁值停止增長</div></div>
    <div class="glossary-item"><div class="gname">取悅</div><div class="gdesc">饑餓值扣除量 +25%</div></div>
    <div class="glossary-item"><div class="gname">過火</div><div class="gdesc">料理在 X 回合後消失</div></div>
    <div class="glossary-item"><div class="gname">禁錮</div><div class="gdesc">X 回合內無法對該料理操作</div></div>
    <div class="glossary-item"><div class="gname">中和</div><div class="gdesc">美味值 + X × 食材種類數</div></div>
    <div class="glossary-item"><div class="gname">提鮮</div><div class="gdesc">隨機一個食材美味值提高</div></div>
    <div class="glossary-item"><div class="gname">派生</div><div class="gdesc">將同星級指定卡牌加入棄牌堆</div></div>
    <div class="glossary-item"><div class="gname">辣炒</div><div class="gdesc">提高辛辣值；已有辛辣值則翻倍</div></div>
  </div>
</div>

<div style="text-align:center;color:#5c3317;font-size:.72em;padding:14px 0">
  烏拉餐廳 新手攻略 · 解鎖新卡歡迎更新
</div>
</body>
</html>"""

out_path = os.path.join(folder, "烏拉餐廳攻略.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(HTML)

size_kb = os.path.getsize(out_path) // 1024
print(f"HTML saved: {size_kb} KB")
