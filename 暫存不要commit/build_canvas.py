# -*- coding: utf-8 -*-
import os, base64, io, json
from PIL import Image

folder = "C:/Users/User/Downloads/新增資料夾"

COL_FULL    = [(5, 280), (292, 565), (577, 850)]
CARD_H_FOOD = 314
CARD_H_ITEM = 286
ROW_Y_FOOD  = [480, 800, 1120, 1440]
ROW_Y_ITEM  = [480, 770, 1060, 1350]
ROW_Y_619   = [480, 712, 1002, 1292]  # 619 截圖捲動後的列位置

def crop(img, row, col, ry, h):
    x1, x2 = COL_FULL[col]
    return img.crop((x1, ry[row], x2, ry[row] + h))

def b64png(pil_img, w, h):
    pil_img = pil_img.resize((w, h), Image.LANCZOS)
    buf = io.BytesIO()
    pil_img.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")

# fname, row, col, name, typ, rec, locked, effect
CARDS_DEF = [
    # ── 食材卡（已解鎖）────────────────────────────────
    ("S__82583614_0.jpg", 0, 0, "煙燻培根", "food", True,  False, "沉重"),
    ("S__82583614_0.jpg", 0, 1, "椒鹽雞翅", "food", True,  False, "辛辣8"),
    ("S__82583614_0.jpg", 0, 2, "番茄炒蛋", "food", True,  False, "守護1"),
    ("S__82583614_0.jpg", 1, 0, "清蒸南瓜", "food", False, False, "一次性"),
    ("S__82583614_0.jpg", 1, 1, "月光貝肉", "food", True,  False, "分發1"),
    ("S__82583614_0.jpg", 1, 2, "琥光魚片", "food", True,  False, "疊放1"),
    ("S__82583614_0.jpg", 2, 0, "全麥吐司", "food", True,  False, "輕鬆"),
    ("S__82583614_0.jpg", 2, 1, "法棍",     "food", False, False, "點綴2"),
    ("S__82583614_0.jpg", 2, 2, "咕嚕煎蛋", "food", True,  False, "蓄力2"),
    ("S__82583614_0.jpg", 3, 0, "龍紋牛肋", "food", True,  False, "辛辣30＋沉重"),
    ("S__82583614_0.jpg", 3, 1, "紅酒牛排", "food", False, False, "辛辣3·虛無"),
    ("S__82583615_0.jpg", 0, 0, "巨葉捲心", "food", True,  False, "一次性·保留"),
    ("S__82583615_0.jpg", 1, 0, "日式壽司", "food", True,  False, "抽牌3·一次性"),
    ("S__82583615_0.jpg", 1, 1, "咖哩飯糰", "food", False, False, "壓力5"),
    ("S__82583615_0.jpg", 1, 2, "奶香蛋捲", "food", False, False, "觸發效果"),
    # ── 食材卡（未解鎖）────────────────────────────────
    ("S__82583614_0.jpg", 3, 2, "田園蔬粒", "food", False, True,  "點綴2·輕鬆1"),
    ("S__82583615_0.jpg", 0, 1, "海鮮燴飯", "food", False, True,  "若純味，觸發強效9"),
    ("S__82583615_0.jpg", 0, 2, "濃汐海螺", "food", False, True,  "分發1"),
    ("S__82583615_0.jpg", 2, 0, "九味大醺", "food", False, True,  "辛辣60"),
    ("S__82583615_0.jpg", 2, 1, "法式鵝肝", "food", False, True,  "若稼熱，觸發蓄力"),
    ("S__82583615_0.jpg", 2, 2, "清炒時蔬", "food", False, True,  "若主料，觸發守護"),
    ("S__82583615_0.jpg", 3, 0, "綜合野菜", "food", False, True,  "若放置後，觸發滋生"),
    ("S__82583615_0.jpg", 3, 1, "荷王蟹",   "food", False, True,  "辛辣68·沉重"),
    ("S__82583615_0.jpg", 3, 2, "陸地鱷塊", "food", False, True,  "若放置前，蓄力1"),
    ("S__82583616_0.jpg", 0, 0, "義大利麵", "food", False, True,  "分發1"),
    ("S__82583616_0.jpg", 0, 1, "奶油玉米", "food", False, True,  "點綴2·條件觸發"),
    ("S__82583616_0.jpg", 0, 2, "奶香布丁", "food", False, True,  "若滿足食材，守護1"),
    ("S__82583616_0.jpg", 1, 0, "炙烤火腿", "food", False, True,  "辛辣102"),
    ("S__82583616_0.jpg", 1, 1, "巨無霸堡", "food", False, True,  "分發2·條件強效52"),
    ("S__82583616_0.jpg", 1, 2, "天山雪運", "food", False, True,  "沉重"),
    ("S__82583616_0.jpg", 2, 0, "群英薈萃", "food", False, True,  "若滿足食材，觸發滋生"),
    ("S__82583616_0.jpg", 2, 1, "冰紋蝦仁", "food", False, True,  "若放置前，觸發效果"),
    ("S__82583616_0.jpg", 2, 2, "佛跳牆",   "food", False, True,  "分發2·沉重"),
    ("S__82583616_0.jpg", 3, 0, "番茄菠蘿", "food", False, True,  "若純味，觸發備防"),
    ("S__82583616_0.jpg", 3, 1, "黃金炒飯", "food", False, True,  "若料理提交，輕鬆2"),
    ("S__82583616_0.jpg", 3, 2, "月光乳酪", "food", False, True,  "若放置前，蓄力2"),
    # ── 調料卡（已解鎖）────────────────────────────────
    ("S__82583617_0.jpg", 0, 0, "白砂糖",   "item", False, False, "條件鎮靜"),
    ("S__82583617_0.jpg", 0, 1, "花生油",   "item", False, False, "點綴·強效"),
    ("S__82583617_0.jpg", 0, 2, "食鹽",     "item", True,  False, "守護1·保留"),
    ("S__82583617_0.jpg", 1, 0, "辣椒油",   "item", True,  False, "辛辣45"),
    ("S__82583617_0.jpg", 1, 1, "番茄醬",   "item", True,  False, "鎮靜3"),
    ("S__82583617_0.jpg", 1, 2, "奶油",     "item", False, False, "點綴·蓄力"),
    ("S__82583617_0.jpg", 3, 1, "烏拉肉醬", "item", True,  False, "守護P5·一次性"),
    # ── 調料卡（未解鎖）────────────────────────────────
    ("S__82583617_0.jpg", 2, 0, "秘製滷汁", "item", False, True,  "未解鎖"),
    ("S__82583617_0.jpg", 2, 1, "柑橘皮",   "item", False, True,  "備防5"),
    ("S__82583617_0.jpg", 2, 2, "黑胡椒粉", "item", False, True,  "辣炒20"),
    ("S__82583617_0.jpg", 3, 0, "風味果醬", "item", False, True,  "壓力10·中和2"),
    ("S__82583617_0.jpg", 3, 2, "晨露辣斑", "item", False, True,  "點綴2·輕鬆5"),
    ("S__82583618_0.jpg", 0, 0, "清爽薄荷", "item", False, True,  "點綴2"),
    ("S__82583618_0.jpg", 0, 1, "花粉蛋露", "item", False, True,  "守護P5"),
    ("S__82583618_0.jpg", 0, 2, "冰晶奶昔", "item", False, True,  "備防5·蓄力2"),
    # ── 工具卡（已解鎖）────────────────────────────────
    ("S__82583618_0.jpg", 1, 0, "戰廚手套", "item", True,  False, "守護1"),
    ("S__82583618_0.jpg", 1, 1, "倒刺鉗",   "item", False, False, "壓力10"),
    ("S__82583618_0.jpg", 1, 2, "木柄勺",   "item", True,  False, "提鮮6·中和2"),
    ("S__82583618_0.jpg", 2, 1, "大廚上衣", "item", False, False, "備防3·派生"),
    # ── 工具卡（未解鎖）────────────────────────────────
    ("S__82583618_0.jpg", 2, 0, "鐵鍋",     "item", False, True,  "陳炒8"),
    ("S__82583618_0.jpg", 2, 2, "收汁刷",   "item", False, True,  "过火2·調味12"),
    ("S__82583618_0.jpg", 3, 0, "大廚帽",   "item", False, True,  "守護1·備防5"),
    ("S__82583618_0.jpg", 3, 1, "保溫罩",   "item", False, True,  "慢燉·觸發蓄力"),
    ("S__82583618_0.jpg", 3, 2, "冰鎮飲料", "item", False, True,  "冥想5·一次性"),
    ("S__82583619_0.jpg", 3, 0, "星輝側匙", "item", False, True,  "中合12·虛無"),
    ("S__82583619_0.jpg", 3, 1, "深油炸鍋", "item", False, True,  "快炒·備防2"),
    ("S__82583619_0.jpg", 3, 2, "卡布奇諾", "item", False, True,  "備防5·蓄力1"),
]

loaded = {}
cards_data = []
for fname, row, col, name, typ, rec, locked, effect in CARDS_DEF:
    if fname not in loaded:
        loaded[fname] = Image.open(os.path.join(folder, fname))
    if fname == "S__82583619_0.jpg":
        ry = ROW_Y_619
    elif typ == "food":
        ry = ROW_Y_FOOD
    else:
        ry = ROW_Y_ITEM
    h = CARD_H_FOOD if typ == "food" else CARD_H_ITEM
    g_img = b64png(crop(loaded[fname], row, col, ry, h), 210, 240)
    d_w = 122 if typ == "food" else 200
    d_h = round(d_w * (h / 275))
    d_img = b64png(crop(loaded[fname], row, col, ry, h), d_w, d_h)
    cards_data.append({"name": name, "typ": typ, "rec": rec, "locked": locked,
                        "effect": effect, "gsrc": g_img, "dsrc": d_img,
                        "dw": d_w, "dh": d_h})

cards_json = json.dumps(cards_data, ensure_ascii=False)

# ── Tutorial static data ─────────────────────────────
RESOURCES = [
    ("🔋","精力","每回合恢復滿|用來打出卡牌"),
    ("🧠","理智","玩家血量|歸0就輸"),
    ("🛡","堅定值","防禦值|抵擋傷害"),
    ("😤","煩躁值","每回合增長|太高觸發抱怨"),
    ("🍽","饑餓值","顧客需求|扣到0滿足"),
]
DECK_FOOD   = ["龍紋牛肋","椒鹽雞翅","煙燻培根","番茄炒蛋","咕嚕煎蛋",
               "全麥吐司","日式壽司","月光貝肉","琥光魚片","巨葉捲心"]
DECK_SEASON = ["辣椒油","食鹽","烏拉肉醬"]
DECK_TOOL   = ["木柄勺","戰廚手套","大廚上衣"]
FORMULA     = ["煙燻培根","龍紋牛肋","辣椒油"]
# 目標牌組（解鎖後升級）
FUTURE_FOOD   = ["炙烤火腿","九味大醺","龍紋牛肋","佛跳牆","天山雪運",
                 "咕嚕煎蛋","日式壽司","黃金炒飯","番茄炒蛋","巨葉捲心"]
FUTURE_SEASON = ["辣椒油","黑胡椒粉","食鹽"]
FUTURE_TOOL   = ["木柄勺","大廚帽","卡布奇諾"]
FUTURE_FORMULA = ["天山雪運","炙烤火腿","黑胡椒粉","辣椒油"]
PRIORITY  = [
    ("#c00","1","攪亂意圖 — 最優先！",
     "打亂場上所有食材 → 立刻上菜 → 上不了：煙燻培根墊底（沉重）"),
    ("#8b0000","2","磨牙意圖",
     "使其他顧客饑餓值增加 → 盡快清掉，否則全場都更難搞"),
    ("#c05800","3","抱怨意圖＋高煩躁",
     "煩躁越高扣理智越重 → 立刻上菜 → 上不了：疊護盾（烏拉肉醬/食鹽/手套）"),
    ("#4a7000","4","低饑餓值顧客",
     "一道料理即可清掉 → 快速騰出料理台"),
    ("#1a4080","5","其他正常顧客",
     "辛辣組合依序秒殺"),
]
CUSTOMER_BUFFS = [
    ("僅吃最上方X層食材",  "料理台下方 x1/x2… 顯示層數；把高美味/辛辣卡放最後（最上層）"),
    ("僅接受含肉類食材料理","料理中必須有肉類（紅色種類）卡；帶龍紋牛肋、椒鹽雞翅"),
    ("只接受不超過X層的料理","控制疊放數量，不超過 x 計數限制，超過就不吃"),
    ("每回合獲得X點饑餓值",  "饑餓每回合自動回升，需用辛辣秒殺或高美味值一次清"),
    ("場上有其他顧客饑餓扣除-50%","先清掉別的顧客，再集中打這位"),
    ("每次進食後獲得1點煩躁","一次大量美味值清場，避免分多次上菜讓煩躁堆疊"),
]
CURSE_CARD = "詛咒卡（如焦黑殘渣）：被強制加入牌組的垃圾牌。美味值0、烹飪時間0。帶有虛無。【正確處理】不要打出！直接拿著不動 → 回合結束觸發虛無 → 本局永久銷毀。若打出去則進棄牌堆，下輪還會回來。"
MISTAKES = [
    ("精力全花同一道菜",    "留精力開第二台備菜"),
    ("調料卡放在空台",      "先有食材卡才能放調料"),
    ("先服務最餓的顧客",    "先服務最煩躁的顧客"),
    ("料理台全部塞滿",      "保留至少一個空位"),
    ("帶紅酒牛排（虛無）",  "新手不帶虛無牌"),
    ("帶咖哩飯糰/倒刺鉗",  "不帶壓力傷自己的牌"),
    ("料理快好了才加道具",  "料理還有2回合時就提早放調料/道具"),
    ("每次打法都一樣",      "客人順序固定→第二次針對危險客人調整"),
]

MECHANICS = [
    ("🃏 抽牌是隨機的",
     "每回合從牌組隨機抽牌。帶多種備案、守護牌要夠、辛辣來源要多張"),
    ("👥 客人出場順序固定",
     "每一關客人種類和順序不變。打輸後重試可預判危險時機，提前準備"),
    ("💡 重試策略",
     "記住哪回合哪個客人最危險 → 提早備好煙燻培根（沉重）或護盾牌"),
]
mechanics_json     = json.dumps(MECHANICS,      ensure_ascii=False)
customer_buffs_json = json.dumps(CUSTOMER_BUFFS, ensure_ascii=False)
curse_json          = json.dumps(CURSE_CARD,     ensure_ascii=False)
GLOSSARY = [
    ("壓力","扣玩家理智"),("冥想","恢復玩家理智"),("提神","立即獲得精力"),
    ("蓄力","下回合獲得精力"),("守護","立即獲得堅定值"),("備防","下回合獲得堅定值"),
    ("一次性","打出後銷毀，不入棄牌"),("虛無","回合結束在手牌則銷毀"),
    ("保留","回合結束在手牌不入棄牌"),("沉重","保護自身及下方食材不被移動"),
    ("點綴","只能放在已有食材的料理"),("疊放X","在目標料理台放X次"),
    ("分發X","在所有料理台放X次"),("辛辣X","饑餓<辛辣值時饑餓直接歸0"),
    ("輕鬆","降低顧客煩躁值"),("鎮靜","抱怨傷害降低25%"),
    ("飽腹","X回合煩躁值停止增長"),("取悅","饑餓扣除量+25%"),
    ("過火","料理X回合後消失"),("禁錮","X回合無法操作該料理"),
    ("中和","美味值+X×食材種類數"),("提鮮","隨機一個食材美味值↑"),
    ("派生","同星級指定卡牌加入棄牌"),("辣炒","辛辣值↑；已有則翻倍"),
    ("預熱","烹飪時間減少X回合"),("慢燉","烹飪時間↑；隨機提升美味"),
    ("快炒","烹飪時間↓；隨機提升美味"),("陳炒","辛辣值提高"),
]

# 烹煮時間說明文字
COOKING_TIPS = [
    ("料理時間規則","每張卡有烹飪時間；料理台時間=所有卡時間中的最大值"),
    ("加卡時機","料理時間歸0可上菜；加新卡若時間>0會重新計算！"),
    ("道具延遲問題","快要上菜時不要再加調料/工具！烹飪時間會被重置"),
    ("保溫罩注意","慢燉效果會主動延長烹飪時間，使用前確認料理台狀況"),
]
cooking_json = json.dumps(COOKING_TIPS, ensure_ascii=False)

res_json  = json.dumps(RESOURCES,  ensure_ascii=False)
prio_json = json.dumps(PRIORITY,   ensure_ascii=False)
mis_json  = json.dumps(MISTAKES,   ensure_ascii=False)
glo_json  = json.dumps(GLOSSARY,   ensure_ascii=False)
deck_food_json   = json.dumps(DECK_FOOD,   ensure_ascii=False)
deck_season_json = json.dumps(DECK_SEASON, ensure_ascii=False)
deck_tool_json   = json.dumps(DECK_TOOL,   ensure_ascii=False)
formula_json     = json.dumps(FORMULA,     ensure_ascii=False)
future_food_json   = json.dumps(FUTURE_FOOD,   ensure_ascii=False)
future_season_json = json.dumps(FUTURE_SEASON, ensure_ascii=False)
future_tool_json   = json.dumps(FUTURE_TOOL,   ensure_ascii=False)
future_formula_json = json.dumps(FUTURE_FORMULA, ensure_ascii=False)
cooking_json   = json.dumps(COOKING_TIPS, ensure_ascii=False)
mechanics_json = json.dumps(MECHANICS,    ensure_ascii=False)

HTML = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>烏拉餐廳</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#1e0e04;display:flex;flex-direction:column;align-items:center;
     padding:16px;gap:10px;font-family:'Noto Sans TC',sans-serif}
h2{color:#FFD700;font-size:.95em;letter-spacing:2px;align-self:flex-start;margin-top:4px}
canvas{max-width:100%;border-radius:10px;box-shadow:0 4px 24px rgba(0,0,0,.7)}
.btn{padding:12px 28px;background:#FFD700;color:#1e0e04;font-size:1em;font-weight:900;
     border:none;border-radius:10px;cursor:pointer;letter-spacing:1px}
.btn2{padding:10px 20px;background:#555;color:#eee;font-size:.85em;font-weight:700;
      border:none;border-radius:8px;cursor:pointer}
.row{display:flex;gap:10px;flex-wrap:wrap;justify-content:center}
.hint{color:#a0825a;font-size:.7em;text-align:center;line-height:1.6}
#s1,#s2{color:#f0d090;font-size:.78em}
</style>
</head>
<body>
<h2>📖 新手攻略</h2>
<div id="s2">載入中...</div>
<canvas id="cGuide"></canvas>

<h2>🖼 圖鑑</h2>
<div id="s1">等待中...</div>
<canvas id="cGallery"></canvas>

<div class="row" id="rowAll" style="display:none">
  <button class="btn"  onclick="dlAllPDF()">📄 下載完整 PDF（圖鑑＋攻略）</button>
  <button class="btn2" onclick="dlPDF('cGallery','烏拉餐廳_圖鑑')">📄 僅圖鑑</button>
  <button class="btn2" onclick="dlPDF('cGuide','烏拉餐廳_攻略')">📄 僅攻略</button>
</div>

<div class="hint">PDF：文字最清晰，建議優先使用<br>iOS：PDF 完成後點分享→儲存到「檔案」　Android：直接下載</div>

<script>
// ── Data ──────────────────────────────────────────────
const CARDS     = """ + cards_json + """;
const RESOURCES = """ + res_json + """;
const PRIORITY  = """ + prio_json + """;
const MISTAKES  = """ + mis_json + """;
const GLOSSARY      = """ + glo_json + """;
const DECK_FOOD     = """ + deck_food_json + """;
const DECK_SEASON   = """ + deck_season_json + """;
const DECK_TOOL     = """ + deck_tool_json + """;
const FORMULA       = """ + formula_json + """;
const FUTURE_FOOD   = """ + future_food_json + """;
const FUTURE_SEASON = """ + future_season_json + """;
const FUTURE_TOOL   = """ + future_tool_json + """;
const FUTURE_FORMULA= """ + future_formula_json + """;
const COOKING_TIPS    = """ + cooking_json + """;
const MECHANICS       = """ + mechanics_json + """;
const CUSTOMER_BUFFS  = """ + customer_buffs_json + """;
const CURSE_CARD      = """ + curse_json + """;

// 2x 解析度，PDF/圖片文字更清晰
const SCALE = 2;

function byName(n){ return CARDS.find(c=>c.name===n); }
function loadImg(src){ return new Promise(r=>{ const i=new Image(); i.onload=()=>r(i); i.src=src; }); }

// ── Helpers ───────────────────────────────────────────
function roundRect(ctx,x,y,w,h,r){
  ctx.beginPath();
  ctx.moveTo(x+r,y); ctx.lineTo(x+w-r,y);
  ctx.quadraticCurveTo(x+w,y,x+w,y+r);
  ctx.lineTo(x+w,y+h-r);
  ctx.quadraticCurveTo(x+w,y+h,x+w-r,y+h);
  ctx.lineTo(x+r,y+h);
  ctx.quadraticCurveTo(x,y+h,x,y+h-r);
  ctx.lineTo(x,y+r);
  ctx.quadraticCurveTo(x,y,x+r,y);
  ctx.closePath();
}
function secHeader(ctx,emoji,title,x,y,w,h=38){
  const g=ctx.createLinearGradient(x,y,x+w,y);
  g.addColorStop(0,'#8B4513'); g.addColorStop(1,'#D2691E');
  ctx.fillStyle=g;
  roundRect(ctx,x,y,w,h,7); ctx.fill();
  ctx.fillStyle='#FFD700';
  ctx.font='bold 16px sans-serif';
  ctx.textAlign='left';
  ctx.fillText(emoji+' '+title, x+14, y+h*0.68);
}
function wrapText(ctx,text,x,y,maxW,lh){
  const words=text.split('');
  let line='', cy=y;
  for(const ch of words){
    const t=line+ch;
    if(ctx.measureText(t).width>maxW){ ctx.fillText(line,x,cy); line=ch; cy+=lh; }
    else line=t;
  }
  if(line) ctx.fillText(line,x,cy);
  return cy;
}

// ── Gallery Canvas ─────────────────────────────────────
const G_COLS=3, G_CW=210, G_CH=240, G_GAP=10, G_MX=14, G_MY=14, G_LBL=40, G_SEC=42, G_SGAP=18;
const G_W = G_COLS*G_CW+(G_COLS-1)*G_GAP+G_MX*2;

function gSectionH(n){ return G_SEC+Math.ceil(n/G_COLS)*(G_CH+G_LBL+G_GAP); }
const SEASON_NAMES=['白砂糖','花生油','食鹽','辣椒油','番茄醬','奶油','烏拉肉醬','秘製滷汁','柑橘皮','黑胡椒粉','風味果醬','晨露辣斑','清爽薄荷','花粉蛋露','冰晶奶昔'];
const food_g  = CARDS.filter(c=>c.typ==='food');
const season_g= CARDS.filter(c=>c.typ==='item'&& SEASON_NAMES.includes(c.name));
const tool_g  = CARDS.filter(c=>c.typ==='item'&&!SEASON_NAMES.includes(c.name));
const G_H = G_MY+G_SGAP+gSectionH(food_g.length)+G_SGAP+gSectionH(season_g.length)+G_SGAP+gSectionH(tool_g.length)+G_MY;

async function drawGallery(){
  const c=document.getElementById('cGallery');
  c.width=G_W*SCALE; c.height=G_H*SCALE;
  c.style.width=G_W+'px'; c.style.height=G_H+'px';
  const ctx=c.getContext('2d');
  ctx.scale(SCALE,SCALE);
  const bg=ctx.createLinearGradient(0,0,0,G_H);
  bg.addColorStop(0,'#f5efe6'); bg.addColorStop(1,'#ecddd0');
  ctx.fillStyle=bg; ctx.fillRect(0,0,G_W,G_H);
  // title
  ctx.fillStyle='#7a3010'; ctx.fillRect(0,0,G_W,46);
  ctx.fillStyle='#FFD700'; ctx.font='bold 18px sans-serif'; ctx.textAlign='center';
  ctx.fillText('🍳 烏拉餐廳 圖鑑', G_W/2, 28);
  ctx.font='11px sans-serif'; ctx.fillStyle='#f0d090';
  ctx.fillText('★金框 = 推薦帶的牌', G_W/2, 42);

  let y=46+G_MY;

  async function drawGSec(emoji,title,cards){
    y+=G_SGAP;
    secHeader(ctx,emoji,title,G_MX,y,G_W-G_MX*2,G_SEC);
    y+=G_SEC+4;
    for(let i=0;i<cards.length;i++){
      const d=cards[i];
      const col=i%G_COLS, row=Math.floor(i/G_COLS);
      const cx=G_MX+col*(G_CW+G_GAP), cy=y+row*(G_CH+G_LBL+G_GAP);
      const img=await loadImg(d.gsrc);
      ctx.shadowColor='rgba(0,0,0,.2)'; ctx.shadowBlur=6; ctx.shadowOffsetY=2;
      roundRect(ctx,cx,cy,G_CW,G_CH+G_LBL,8); ctx.fillStyle='#fff'; ctx.fill();
      ctx.shadowColor='transparent';
      ctx.save(); roundRect(ctx,cx,cy,G_CW,G_CH,8); ctx.clip();
      ctx.drawImage(img,cx,cy,G_CW,G_CH); ctx.restore();
      if(d.rec){ ctx.strokeStyle='#FFD700'; ctx.lineWidth=3; }
      else{ ctx.strokeStyle='#ccc'; ctx.lineWidth=1.5; }
      roundRect(ctx,cx,cy,G_CW,G_CH+G_LBL,8); ctx.stroke();
      // label
      ctx.fillStyle=d.rec?'#fff8e8':'#f8f8f8';
      ctx.fillRect(cx+1,cy+G_CH,G_CW-2,G_LBL-1);
      ctx.fillStyle='#2c1500'; ctx.font='bold 13px sans-serif'; ctx.textAlign='center';
      ctx.fillText(d.name, cx+G_CW/2, cy+G_CH+16);
      ctx.fillStyle='#666'; ctx.font='10px sans-serif';
      ctx.fillText(d.effect, cx+G_CW/2, cy+G_CH+30);
      if(d.locked){
        // 未解鎖：灰框
        ctx.strokeStyle='#999'; ctx.lineWidth=1.5;
        roundRect(ctx,cx,cy,G_CW,G_CH+G_LBL,8); ctx.stroke();
        // 鎖頭角標
        ctx.fillStyle='rgba(0,0,0,.7)';
        roundRect(ctx,cx+4,cy+4,26,17,5); ctx.fill();
        ctx.fillStyle='#aaa'; ctx.font='bold 10px sans-serif'; ctx.textAlign='center';
        ctx.fillText('🔒',cx+17,cy+14);
      } else if(d.rec){
        ctx.fillStyle='rgba(0,0,0,.65)';
        roundRect(ctx,cx+4,cy+4,30,17,5); ctx.fill();
        ctx.fillStyle='#FFD700'; ctx.font='bold 10px sans-serif'; ctx.textAlign='center';
        ctx.fillText('推薦',cx+19,cy+14);
      }
    }
    y+=Math.ceil(cards.length/G_COLS)*(G_CH+G_LBL+G_GAP);
  }

  await drawGSec('🥩','食材卡（共'+food_g.length+'張）',food_g);
  await drawGSec('🧂','調料卡（共'+season_g.length+'張）',season_g);
  await drawGSec('🔧','工具卡（共'+tool_g.length+'張）',tool_g);

  document.getElementById('s2').textContent='完成！等待圖鑑繪製...';
}

// ── Guide Canvas ───────────────────────────────────────
const T_W=680, T_MX=14, T_GAP=10, T_SGAP=16;
const T_SEC=40, T_LBL=32;
// deck card sizes
const DF_COLS=5, DF_CW=byName('龍紋牛肋').dw, DF_CH=byName('龍紋牛肋').dh;
const DI_COLS=3, DI_CW=byName('辣椒油').dw,   DI_CH=byName('辣椒油').dh;
// future deck uses 炙烤火腿 (food locked) and 大廚帽 (tool locked)
const DFF_CW=byName('炙烤火腿').dw, DFF_CH=byName('炙烤火腿').dh;
const DIT_CW=byName('大廚帽').dw,   DIT_CH=byName('大廚帽').dh;

function deckH(n,cols,ch){ return Math.ceil(n/cols)*(ch+T_LBL+T_GAP); }

// 先給一個足夠大的估算高度（畫完後會用實際 y 值截短）
let T_H = 54; // title
T_H += T_SGAP + T_SEC + 10 + 84 + 10;   // resources
T_H += T_SGAP + T_SEC + 42;              // rules text (4 tiles)
T_H += T_SGAP + T_SEC + 10 + deckH(10,DF_COLS,DF_CH) + 10;       // food deck
T_H += T_SGAP + T_SEC + 10 + deckH(3,DI_COLS,DI_CH)  + 10;       // season deck
T_H += T_SGAP + T_SEC + 10 + deckH(3,DI_COLS,DI_CH)  + 10;       // tool deck
T_H += T_SGAP + T_SEC + 10 + 150 + 10;  // formula
T_H += T_SGAP + T_SEC + 5*80 + 10;      // priority (5 items now)
T_H += T_SGAP + T_SEC + 6*55 + 10;      // customer buffs (6 items)
T_H += T_SGAP + T_SEC + 60 + 10;        // curse card
T_H += T_SGAP + T_SEC + 8*48 + 10;      // mistakes (8 items)
// future deck section
T_H += T_SGAP + T_SEC + 24;             // future deck title/intro
T_H += T_SGAP + T_SEC + 10 + deckH(10,DF_COLS,DFF_CH) + 10;      // future food
T_H += T_SGAP + T_SEC + 10 + deckH(3,DI_COLS,DI_CH)   + 10;      // future season
T_H += T_SGAP + T_SEC + 10 + deckH(3,DI_COLS,DIT_CH)  + 10;      // future tool
T_H += T_SGAP + T_SEC + 10 + 180 + 10; // future formula
T_H += T_SGAP + T_SEC + 3*62 + 10;      // mechanics (3 items)
T_H += T_SGAP + T_SEC + 4*62 + 10;      // cooking tips (4 items)
T_H += T_SGAP + T_SEC + 6 + Math.ceil(GLOSSARY.length/4)*34 + 10; // glossary (dynamic)
T_H += 500; // 安全緩衝（畫完後用實際 y 截短）

async function drawGuide(){
  const c=document.getElementById('cGuide');
  c.width=T_W*SCALE; c.height=T_H*SCALE;
  c.style.width=T_W+'px'; c.style.height=T_H+'px';
  const ctx=c.getContext('2d');
  ctx.scale(SCALE,SCALE);
  const bg=ctx.createLinearGradient(0,0,0,T_H);
  bg.addColorStop(0,'#f5efe6'); bg.addColorStop(1,'#ecddd0');
  ctx.fillStyle=bg; ctx.fillRect(0,0,T_W,T_H);

  // title bar
  ctx.fillStyle='#7a3010'; ctx.fillRect(0,0,T_W,54);
  ctx.fillStyle='#FFD700'; ctx.font='bold 20px sans-serif'; ctx.textAlign='center';
  ctx.fillText('🍳 烏拉餐廳 新手攻略', T_W/2, 32);
  ctx.font='11px sans-serif'; ctx.fillStyle='#f0d090';
  ctx.fillText('勝利：服務所有顧客　失敗：超過回合限制 或 理智歸0', T_W/2, 48);

  let y=54;

  // ─ 核心資源 ─
  y+=T_SGAP;
  secHeader(ctx,'⚡','核心資源',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+10;
  const rw=(T_W-T_MX*2-4*T_GAP)/5;
  const RCOLORS=['#1a4080','#8B0000','#2d6040','#5a3010','#5a4000'];
  RESOURCES.forEach((r,i)=>{
    const rx=T_MX+i*(rw+T_GAP), ry=y;
    ctx.shadowColor='rgba(0,0,0,.15)'; ctx.shadowBlur=5;
    roundRect(ctx,rx,ry,rw,80,8); ctx.fillStyle='#fff'; ctx.fill();
    ctx.shadowColor='transparent';
    ctx.strokeStyle=RCOLORS[i]; ctx.lineWidth=2;
    roundRect(ctx,rx,ry,rw,80,8); ctx.stroke();
    ctx.font='22px sans-serif'; ctx.textAlign='center';
    ctx.fillText(r[0], rx+rw/2, ry+26);
    ctx.fillStyle='#2c1500'; ctx.font='bold 11px sans-serif';
    ctx.fillText(r[1], rx+rw/2, ry+42);
    ctx.fillStyle='#666'; ctx.font='9px sans-serif';
    r[2].split('|').forEach((line,li)=>ctx.fillText(line, rx+rw/2, ry+54+li*11));
  });
  y+=84+10;

  // ─ 牌組規則 ─
  y+=T_SGAP;
  secHeader(ctx,'🃏','牌組規則',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+10;
  const rules=[
    ['🥩 食材卡','最多 10 張','#4a7a1e'],
    ['🧂 調料卡','最多 3 張','#8b1a5a'],
    ['🔧 工具卡','最多 3 張','#1a5a8b'],
    ['📋 限制','每張牌不能重複','#5a3010'],
  ];
  const rbw=(T_W-T_MX*2-3*T_GAP)/4;
  rules.forEach(([title,desc,col],i)=>{
    const rx=T_MX+i*(rbw+T_GAP), ry=y;
    ctx.fillStyle=col+'33';
    roundRect(ctx,rx,ry,rbw,32,6); ctx.fill();
    ctx.strokeStyle=col; ctx.lineWidth=2;
    roundRect(ctx,rx,ry,rbw,32,6); ctx.stroke();
    ctx.fillStyle='#fff'; ctx.font='bold 10px sans-serif'; ctx.textAlign='center';
    ctx.fillText(title, rx+rbw/2, ry+13);
    ctx.fillStyle=col; ctx.font='11px sans-serif';
    ctx.fillText(desc, rx+rbw/2, ry+26);
  });
  y+=32+10;

  // helper: 繪製一排牌組（食材或調料/工具）
  async function drawDeckRow(names, cols, cw, ch, bg_col, border_col){
    const gap=Math.floor((T_W-T_MX*2-cols*cw)/(cols-1));
    for(let i=0;i<names.length;i++){
      const d=byName(names[i]);
      const col=i%cols, row=Math.floor(i/cols);
      const cx=T_MX+col*(cw+gap), cy=y+row*(ch+T_LBL+T_GAP);
      const img=await loadImg(d.dsrc);
      ctx.shadowColor='rgba(0,0,0,.2)'; ctx.shadowBlur=5;
      roundRect(ctx,cx,cy,cw,ch+T_LBL,6); ctx.fillStyle=bg_col; ctx.fill();
      ctx.shadowColor='transparent';
      ctx.save(); roundRect(ctx,cx,cy,cw,ch,6); ctx.clip();
      ctx.drawImage(img,cx,cy,cw,ch); ctx.restore();
      // 若是未解鎖牌加上標記
      if(d.locked){
        ctx.strokeStyle='#888'; ctx.lineWidth=2;
        ctx.fillStyle='rgba(0,0,0,.5)';
        roundRect(ctx,cx+2,cy+2,24,15,4); ctx.fill();
        ctx.fillStyle='#ddd'; ctx.font='bold 9px sans-serif'; ctx.textAlign='center';
        ctx.fillText('🔒',cx+14,cy+12);
      }
      ctx.strokeStyle=border_col; ctx.lineWidth=2;
      roundRect(ctx,cx,cy,cw,ch+T_LBL,6); ctx.stroke();
      ctx.fillStyle='#2c1500'; ctx.font='bold 10px sans-serif'; ctx.textAlign='center';
      ctx.fillText(d.name, cx+cw/2, cy+ch+13);
      ctx.fillStyle=d.locked?'#888':'#885500'; ctx.font='9px sans-serif';
      ctx.fillText(d.effect, cx+cw/2, cy+ch+25);
    }
    y+=Math.ceil(names.length/cols)*(ch+T_LBL+T_GAP)+4;
  }

  // ─ 現在推薦牌組 ─
  y+=T_SGAP;
  secHeader(ctx,'🥩','現在推薦 / 食材卡（10張）',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+10;
  await drawDeckRow(DECK_FOOD, DF_COLS, DF_CW, DF_CH, '#fff8e8', '#FFD700');

  y+=T_SGAP;
  secHeader(ctx,'🧂','現在推薦 / 調料卡（3張）',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+10;
  await drawDeckRow(DECK_SEASON, DI_COLS, DI_CW, DI_CH, '#fff0f8', '#cc88aa');

  y+=T_SGAP;
  secHeader(ctx,'🔧','現在推薦 / 工具卡（3張）',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+10;
  await drawDeckRow(DECK_TOOL, DI_COLS, DI_CW, DI_CH, '#f0f4ff', '#8899cc');

  // ─ 出牌公式 ─
  y+=T_SGAP;
  secHeader(ctx,'🔥','核心出牌公式',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+14;
  // draw formula cards
  const fc_w=120, fc_h=137, fc_gap=8;
  const operators=['+','+','='];
  const result_w=140;
  const total_w=3*fc_w+2*30+result_w+fc_gap*2;
  let fx=(T_W-total_w)/2;

  // background
  ctx.fillStyle='#2c1500'; roundRect(ctx,T_MX,y-10,T_W-T_MX*2,fc_h+T_LBL+50,10); ctx.fill();

  for(let i=0;i<FORMULA.length;i++){
    const d=byName(FORMULA[i]);
    const img=await loadImg(d.dsrc);
    ctx.shadowColor='rgba(255,215,0,.3)'; ctx.shadowBlur=8;
    roundRect(ctx,fx,y,fc_w,fc_h+T_LBL,8); ctx.fillStyle='#fff8e8'; ctx.fill();
    ctx.shadowColor='transparent';
    ctx.save(); roundRect(ctx,fx,y,fc_w,fc_h,8); ctx.clip();
    ctx.drawImage(img,fx,y,fc_w,fc_h); ctx.restore();
    ctx.strokeStyle='#FFD700'; ctx.lineWidth=2.5;
    roundRect(ctx,fx,y,fc_w,fc_h+T_LBL,8); ctx.stroke();
    ctx.fillStyle='#2c1500'; ctx.font='bold 11px sans-serif'; ctx.textAlign='center';
    ctx.fillText(d.name, fx+fc_w/2, y+fc_h+14);
    ctx.fillStyle='#885500'; ctx.font='10px sans-serif';
    ctx.fillText(d.effect, fx+fc_w/2, y+fc_h+27);
    fx+=fc_w;
    // operator
    if(i<FORMULA.length-1){
      ctx.fillStyle='#D2691E'; ctx.font='bold 28px sans-serif'; ctx.textAlign='center';
      ctx.fillText(operators[i], fx+15, y+fc_h/2+10);
      fx+=30;
    }
  }
  // = result
  fx+=10;
  ctx.fillStyle='#ff4444'; ctx.font='bold 28px sans-serif'; ctx.textAlign='left';
  ctx.fillText('= ', fx, y+fc_h/2+10);
  fx+=36;
  ctx.fillStyle='#ff6666'; ctx.font='bold 26px sans-serif';
  ctx.fillText('辛辣 75', fx, y+fc_h/2);
  ctx.font='bold 14px sans-serif'; ctx.fillStyle='#ffaaaa';
  ctx.fillText('🔥 秒殺大部分顧客', fx, y+fc_h/2+22);

  // backup formula
  ctx.fillStyle='#c8a060'; ctx.font='13px sans-serif'; ctx.textAlign='center';
  ctx.fillText('備用：椒鹽雞翅（辛辣8）＋ 辣椒油（辛辣45）＝ 辛辣 53', T_W/2, y+fc_h+T_LBL+18);
  y+=fc_h+T_LBL+36;

  // ─ 顧客處理順序 ─
  y+=T_SGAP;
  secHeader(ctx,'👥','顧客處理順序',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+6;
  const pw=T_W-T_MX*2;
  PRIORITY.forEach(([col,num,title,desc])=>{
    const ry=y;
    ctx.fillStyle='#fff'; roundRect(ctx,T_MX,ry,pw,72,8); ctx.fill();
    ctx.strokeStyle='#ddd'; ctx.lineWidth=1; roundRect(ctx,T_MX,ry,pw,72,8); ctx.stroke();
    // circle
    ctx.fillStyle=col; roundRect(ctx,T_MX+8,ry+16,38,38,19); ctx.fill();
    ctx.fillStyle='#fff'; ctx.font='bold 18px sans-serif'; ctx.textAlign='center';
    ctx.fillText(num, T_MX+27, ry+41);
    // text
    ctx.fillStyle='#2c1500'; ctx.font='bold 13px sans-serif'; ctx.textAlign='left';
    ctx.fillText(title, T_MX+54, ry+26);
    ctx.fillStyle='#555'; ctx.font='10px sans-serif';
    wrapText(ctx, desc, T_MX+54, ry+41, pw-60, 13);
    y+=78;
  });
  y+=6;

  // ─ 顧客 Buff ─
  y+=T_SGAP;
  secHeader(ctx,'🎭','顧客 Buff（特殊限制）',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+6;
  // 層數說明框
  ctx.fillStyle='#001a3a'; roundRect(ctx,T_MX,y,T_W-T_MX*2,36,6); ctx.fill();
  ctx.strokeStyle='#4488ff'; ctx.lineWidth=1.5;
  roundRect(ctx,T_MX,y,T_W-T_MX*2,36,6); ctx.stroke();
  ctx.fillStyle='#88ccff'; ctx.font='bold 11px sans-serif'; ctx.textAlign='left';
  ctx.fillText('層數怎麼看：', T_MX+10, y+15);
  ctx.fillStyle='#c8e8ff'; ctx.font='10px sans-serif';
  ctx.fillText('料理台下方顯示 x1/x2… 即為當前層數。最後放的卡 = 最上層。', T_MX+10, y+28);
  y+=42;
  const bpw=T_W-T_MX*2;
  CUSTOMER_BUFFS.forEach(([buff,tip],i)=>{
    ctx.fillStyle='#1a1a3a'; roundRect(ctx,T_MX,y,bpw,48,5); ctx.fill();
    ctx.strokeStyle='#6688aa'; ctx.lineWidth=1;
    roundRect(ctx,T_MX,y,bpw,48,5); ctx.stroke();
    ctx.fillStyle='#aaddff'; ctx.font='bold 10px sans-serif'; ctx.textAlign='left';
    ctx.fillText('⬡ '+buff, T_MX+8, y+15);
    ctx.fillStyle='#88aacc'; ctx.font='9px sans-serif';
    wrapText(ctx,tip,T_MX+8,y+28,bpw-16,12);
    y+=52;
  });
  y+=6;

  // ─ 詛咒卡 ─
  y+=T_SGAP;
  secHeader(ctx,'☠️','詛咒卡（Curse Card）',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+8;
  ctx.fillStyle='#1a0a00'; roundRect(ctx,T_MX,y,T_W-T_MX*2,52,6); ctx.fill();
  ctx.strokeStyle='#aa4400'; ctx.lineWidth=1.5;
  roundRect(ctx,T_MX,y,T_W-T_MX*2,52,6); ctx.stroke();
  ctx.fillStyle='#ffaa66'; ctx.font='bold 10px sans-serif'; ctx.textAlign='left';
  ctx.fillText('範例：焦黑殘渣（詛咒卡）— 精力1 / 美味值0 / 烹飪時間0', T_MX+10, y+16);
  ctx.fillStyle='#cc8844'; ctx.font='9px sans-serif';
  wrapText(ctx,CURSE_CARD,T_MX+10,y+30,T_W-T_MX*2-20,13);
  y+=58;

  // ─ 新手地雷 ─
  y+=T_SGAP;
  secHeader(ctx,'⚠️','新手地雷',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+6;
  const hw=(T_W-T_MX*2-T_GAP)/2;
  MISTAKES.forEach(([bad,good])=>{
    // bad
    ctx.fillStyle='#fff0f0'; roundRect(ctx,T_MX,y,hw,40,6); ctx.fill();
    ctx.strokeStyle='#e08080'; ctx.lineWidth=1.5; roundRect(ctx,T_MX,y,hw,40,6); ctx.stroke();
    ctx.fillStyle='#cc2222'; ctx.font='bold 12px sans-serif'; ctx.textAlign='left';
    ctx.fillText('❌', T_MX+8, y+25);
    ctx.fillStyle='#551111'; ctx.font='11px sans-serif';
    ctx.fillText(bad, T_MX+28, y+25);
    // good
    const gx=T_MX+hw+T_GAP;
    ctx.fillStyle='#f0fff0'; roundRect(ctx,gx,y,hw,40,6); ctx.fill();
    ctx.strokeStyle='#80b080'; ctx.lineWidth=1.5; roundRect(ctx,gx,y,hw,40,6); ctx.stroke();
    ctx.fillStyle='#228822'; ctx.font='bold 12px sans-serif';
    ctx.fillText('✅', gx+8, y+25);
    ctx.fillStyle='#114411'; ctx.font='11px sans-serif';
    ctx.fillText(good, gx+28, y+25);
    y+=46;
  });
  y+=6;

  // ─ 目標牌組（未解鎖卡） ─
  y+=T_SGAP;
  // 大標題背景
  const tgBg=ctx.createLinearGradient(T_MX,y,T_W-T_MX,y);
  tgBg.addColorStop(0,'#3a0060'); tgBg.addColorStop(1,'#6020a0');
  ctx.fillStyle=tgBg; roundRect(ctx,T_MX,y,T_W-T_MX*2,T_SEC+24,8); ctx.fill();
  ctx.fillStyle='#e8a0ff'; ctx.font='bold 16px sans-serif'; ctx.textAlign='center';
  ctx.fillText('🎯 目標牌組（解鎖後升級）', T_W/2, y+20);
  ctx.fillStyle='#c880ff'; ctx.font='11px sans-serif';
  ctx.fillText('以下為值得解鎖的強力組合，🔒 = 待解鎖', T_W/2, y+38);
  y+=T_SEC+24+T_SGAP;

  secHeader(ctx,'🥩','目標 / 食材卡（10張）',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+10;
  await drawDeckRow(FUTURE_FOOD, DF_COLS, DFF_CW, DFF_CH, '#f0e8ff', '#9933cc');

  y+=T_SGAP;
  secHeader(ctx,'🧂','目標 / 調料卡（3張）',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+10;
  await drawDeckRow(FUTURE_SEASON, DI_COLS, DI_CW, DI_CH, '#ffe8f0', '#cc3366');

  y+=T_SGAP;
  secHeader(ctx,'🔧','目標 / 工具卡（3張）',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+10;
  await drawDeckRow(FUTURE_TOOL, DI_COLS, DIT_CW, DIT_CH, '#e8f0ff', '#3366cc');

  // 目標公式
  y+=T_SGAP;
  secHeader(ctx,'🔥','終極辛辣公式',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+14;
  ctx.fillStyle='#2c1500'; roundRect(ctx,T_MX,y-8,T_W-T_MX*2,DIT_CH+T_LBL+100,10); ctx.fill();
  const fCards=['天山雪運','炙烤火腿','九味大醺','辣椒油'];
  const fLabels=['沉重墊底','辛辣102→204','辛辣60→120','辛辣45'];
  const fcw2=120, fch2=Math.round(byName('炙烤火腿').dh*120/byName('炙烤火腿').dw);
  const fgap2=14;
  let fxs=(T_W-(fcw2*4+fgap2*3))/2;
  for(let i=0;i<fCards.length;i++){
    const d=byName(fCards[i]);
    const img=await loadImg(d.dsrc);
    ctx.save(); roundRect(ctx,fxs,y,fcw2,fch2,6); ctx.clip();
    ctx.drawImage(img,fxs,y,fcw2,fch2); ctx.restore();
    ctx.strokeStyle='#e8a0ff'; ctx.lineWidth=2;
    roundRect(ctx,fxs,y,fcw2,fch2,6); ctx.stroke();
    ctx.fillStyle='#fff'; ctx.font='bold 10px sans-serif'; ctx.textAlign='center';
    ctx.fillText(fCards[i], fxs+fcw2/2, y+fch2+13);
    ctx.fillStyle='#cc88ff'; ctx.font='9px sans-serif';
    ctx.fillText(fLabels[i], fxs+fcw2/2, y+fch2+25);
    if(i<3){
      ctx.fillStyle='#D2691E'; ctx.font='bold 22px sans-serif'; ctx.textAlign='center';
      ctx.fillText('+', fxs+fcw2+fgap2/2, y+fch2/2+8);
    }
    fxs+=fcw2+fgap2;
  }
  y+=fch2+T_LBL+12;
  ctx.fillStyle='#ffaaff'; ctx.font='bold 14px sans-serif'; ctx.textAlign='center';
  ctx.fillText('= 辛辣 369+　理論上一發清場 🔥', T_W/2, y+2);
  ctx.fillStyle='#cc88cc'; ctx.font='10px sans-serif';
  ctx.fillText('（黑胡椒粉辣炒20使食材辛辣值翻倍）', T_W/2, y+18);
  y+=36;

  // ─ 核心機制 ─
  y+=T_SGAP;
  secHeader(ctx,'🎲','核心機制：隨機抽牌 × 固定客人',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+8;
  const mpw=T_W-T_MX*2;
  MECHANICS.forEach(([title,desc],i)=>{
    const colors=['#003a8c','#003a8c','#4a2000'];
    ctx.fillStyle=colors[i]+'cc';
    roundRect(ctx,T_MX,y,mpw,54,6); ctx.fill();
    ctx.strokeStyle=i<2?'#4488ff':'#D2691E'; ctx.lineWidth=1.5;
    roundRect(ctx,T_MX,y,mpw,54,6); ctx.stroke();
    ctx.fillStyle='#aaddff';
    ctx.font='bold 12px sans-serif'; ctx.textAlign='left';
    ctx.fillText(title, T_MX+10, y+18);
    ctx.fillStyle='#ddeeff'; ctx.font='10px sans-serif';
    wrapText(ctx,desc,T_MX+10,y+34,mpw-20,13);
    y+=60;
  });
  y+=6;

  // ─ 烹煮時間說明 ─
  y+=T_SGAP;
  secHeader(ctx,'⏱','烹煮時間 & 加卡時機',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+8;
  // 規則說明框
  ctx.fillStyle='#1a0e04'; roundRect(ctx,T_MX,y,T_W-T_MX*2,52,8); ctx.fill();
  ctx.fillStyle='#FFD700'; ctx.font='bold 12px sans-serif'; ctx.textAlign='left';
  ctx.fillText('料理時間公式：', T_MX+12, y+18);
  ctx.fillStyle='#f0e0a0'; ctx.font='11px sans-serif';
  ctx.fillText('料理台烹飪時間 = MAX（放置的每張卡的烹飪時間）', T_MX+12, y+34);
  ctx.fillStyle='#c8a060'; ctx.font='10px sans-serif';
  ctx.fillText('加入烹飪時間更高的卡 → 剩餘時間重設！', T_MX+12, y+48);
  y+=58;
  const ctpw=T_W-T_MX*2;
  COOKING_TIPS.forEach(([title,desc],i)=>{
    const ry=y;
    const isWarn=i===2||i===3;
    ctx.fillStyle=isWarn?'#3a0a00':'#0a1a0a';
    roundRect(ctx,T_MX,ry,ctpw,54,6); ctx.fill();
    ctx.strokeStyle=isWarn?'#cc4400':'#226622'; ctx.lineWidth=1.5;
    roundRect(ctx,T_MX,ry,ctpw,54,6); ctx.stroke();
    ctx.fillStyle=isWarn?'#ff8844':'#88ff88';
    ctx.font='bold 11px sans-serif'; ctx.textAlign='left';
    ctx.fillText((isWarn?'⚠️ ':'✅ ')+title, T_MX+10, ry+18);
    ctx.fillStyle=isWarn?'#ffbb88':'#c8f0c8';
    ctx.font='10px sans-serif';
    wrapText(ctx,desc,T_MX+10,ry+34,ctpw-20,13);
    y+=60;
  });
  y+=6;

  // ─ 名詞速查 ─
  y+=T_SGAP;
  secHeader(ctx,'📖','名詞速查',T_MX,y,T_W-T_MX*2,T_SEC);
  y+=T_SEC+6;
  const gcols=4, gw=(T_W-T_MX*2-3*T_GAP)/gcols, grow=34;
  GLOSSARY.forEach(([term,def],i)=>{
    const col=i%gcols, row=Math.floor(i/gcols);
    const gx=T_MX+col*(gw+T_GAP), gy=y+row*grow;
    ctx.fillStyle=col%2===0?'#fff8f0':'#f8f0ff';
    roundRect(ctx,gx,gy,gw,grow-4,5); ctx.fill();
    ctx.fillStyle='#8B4513'; ctx.font='bold 11px sans-serif'; ctx.textAlign='left';
    ctx.fillText(term, gx+6, gy+14);
    ctx.fillStyle='#444'; ctx.font='9px sans-serif';
    ctx.fillText(def, gx+6, gy+26);
  });
  y+=Math.ceil(GLOSSARY.length/gcols)*grow+30;

  // 畫完後把 canvas 高度裁切到實際繪製高度，避免底部空白或截圖
  const finalH = Math.ceil(y * SCALE);
  const imgData = ctx.getImageData(0, 0, c.width, finalH);
  c.height = finalH;
  c.style.height = Math.ceil(y) + 'px';
  ctx.scale(SCALE, SCALE); // scale 重置後需要重新設定
  // 直接把背景色填滿新高度（已裁切）
  // 恢復 imgData
  const ctx2 = c.getContext('2d');
  ctx2.putImageData(imgData, 0, 0);

  document.getElementById('s2').textContent='攻略完成';
  document.getElementById('s1').textContent='圖鑑完成　全部繪製完畢！';
  document.getElementById('rowAll').style.display='flex';
}

// ── Download ──────────────────────────────────────────
// 完整 PDF（圖鑑 + 攻略，兩段合一檔）
function dlAllPDF(){
  const c1 = document.getElementById('cGallery');
  const c2 = document.getElementById('cGuide');
  const { jsPDF } = window.jspdf;
  const pw = 210;

  // 第一頁：攻略（c2 = cGuide）
  const ph2 = Math.round(c2.height / c2.width * pw);
  const doc = new jsPDF({ unit:'mm', format:[pw, ph2] });
  doc.addImage(c2.toDataURL('image/png',1.0),'PNG',0,0,pw,ph2,'','FAST');

  // 第二頁：圖鑑（c1 = cGallery）
  const ph1 = Math.round(c1.height / c1.width * pw);
  doc.addPage([pw, ph1]);
  doc.addImage(c1.toDataURL('image/png',1.0),'PNG',0,0,pw,ph1,'','FAST');

  doc.save('烏拉餐廳_完整攻略.pdf');
}

// 單張 PDF 下載
function dlPDF(canvasId, filename){
  const canvas = document.getElementById(canvasId);
  const imgData = canvas.toDataURL('image/png', 1.0);
  const { jsPDF } = window.jspdf;
  // 以 A4 寬度為基準，依 canvas 比例決定頁面高度
  const pw = 210; // A4 寬度 mm
  const ph = Math.round(canvas.height / canvas.width * pw);
  const doc = new jsPDF({ unit:'mm', format:[pw, ph] });
  doc.addImage(imgData, 'PNG', 0, 0, pw, ph, '', 'FAST');
  doc.save(filename + '.pdf');
}

// 圖片下載（備用）
function dl(id, name){
  const a=document.createElement('a');
  a.download=name+'.png';
  a.href=document.getElementById(id).toDataURL('image/png');
  a.click();
}

// ── Run ───────────────────────────────────────────────
drawGuide().then(()=>{
  document.getElementById('s1').textContent='載入中...';
  return drawGallery();
}).catch(console.error);
</script>
</body>
</html>"""

out = os.path.join(folder, "烏拉餐廳_圖鑑.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(HTML)

size_kb = os.path.getsize(out) // 1024
print(f"Done: {size_kb} KB")
