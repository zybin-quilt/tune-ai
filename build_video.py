# -*- coding: utf-8 -*-
"""同频 TUNE 产品介绍视频 — 逐帧渲染 + ffmpeg 合成"""
import os, math
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1280, 720, 30
FRAMES = "video_frames"
os.makedirs(FRAMES, exist_ok=True)

# 配色（深色高级感）
BG = (11, 15, 22)
SURFACE = (19, 26, 36)
SURFACE2 = (26, 35, 48)
BORDER = (38, 50, 67)
TEXT = (232, 237, 244)
MUTED = (138, 151, 168)
MUTED2 = (95, 108, 125)
ACCENT = (79, 209, 197)   # 青
PURPLE = (167, 139, 250)  # 紫
AMBER = (246, 173, 85)    # 琥珀
RED = (240, 120, 120)

FB = "C:/Windows/Fonts/msyhbd.ttc"   # 微软雅黑 Bold
FR = "C:/Windows/Fonts/msyh.ttc"     # 微软雅黑 Regular
FM = "C:/Windows/Fonts/Consola.ttf"  # 等宽英文

def font(path, size):
    return ImageFont.truetype(path, size)

def txt(d, xy, s, size, fill=TEXT, bold=False, anchor=None, font_path=None):
    f = font(font_path or (FB if bold else FR), size)
    d.text(xy, s, font=f, fill=fill, anchor=anchor)

def lerp(a, b, t):
    return a + (b-a)*t

def ease(t):
    return t*t*(3-2*t)

def fade_in(i, start, dur=12):
    return max(0, min(1, (i-start)/dur))

def fade_out(i, start, dur=12):
    return max(0, min(1, (start+dur-i)/dur))

def alpha_scale(color, a):
    return tuple(int(c*a) for c in color)

def base(alpha=1.0):
    im = Image.new("RGB", (W, H), tuple(int(c*alpha) for c in BG))
    return im

def draw_grid(d, alpha=1.0):
    # 极淡的装饰网格点
    c = alpha_scale((30, 42, 58), alpha)
    for x in range(60, W, 44):
        for y in range(60, H, 44):
            d.ellipse([x, y, x+2, y+2], fill=c)

def rr(d, box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def centered_wrap(d, lines, cx, y, size, fill, bold=False, lh=None, font_path=None):
    lh = lh or size*1.5
    for idx, line in enumerate(lines):
        txt(d, (cx, y+idx*lh), line, size, fill, bold, anchor="mm", font_path=font_path)

# ============ 分镜 ============
SCENES = []
def scene(name, dur):
    def deco(fn):
        SCENES.append((name, dur, fn))
        return fn
    return deco

# ---- 场景1：片头 (0-90 frames, 3s) ----
@scene("intro", 90)
def s_intro(i, n, d, im):
    a = fade_in(i, 0, 16) * fade_out(i, n-18, 16)
    draw_grid(d, a)
    # logo 标记
    cx = W//2
    rr(d, [cx-34, 232, cx+34, 300], 12, tuple(int(c*a) for c in SURFACE),
       outline=alpha_scale(ACCENT, a), width=2)
    txt(d, (cx, 266), "≈", 34, alpha_scale(ACCENT, a), True, anchor="mm")
    txt(d, (cx, 352), "同频 TUNE", 58, alpha_scale(TEXT, a), True, anchor="mm")
    txt(d, (cx, 428), "别迁就 AI，让 AI 对上你的频率。", 24, alpha_scale(MUTED, a), anchor="mm")
    txt(d, (cx, 500), "16 型人格的 AI 使用体质处方", 18, alpha_scale(ACCENT, a), anchor="mm")

# ---- 场景2：痛点 (90-240, 5s) ----
@scene("pain", 150)
def s_pain(i, n, d, im):
    a = fade_in(i, 0, 14) * fade_out(i, n-14, 14)
    draw_grid(d, a)
    txt(d, (110, 120), "所有人都在做同一件事", 20, alpha_scale(RED, a), True)
    txt(d, (110, 168), "教 AI 扮演某个人格", 44, alpha_scale(TEXT, a), True)
    # 一堆人格卡飘过
    codes = ["INTJ","ENFP","ENTJ","INFP","ISTJ","ESFP","ENTP","ISFJ"]
    for k, code in enumerate(codes):
        x = 110 + (k%4)*268
        y = 250 + (k//4)*150
        drift = int(6*math.sin(i*0.05+k))
        rr(d, [x+drift, y, x+240+drift, y+116], 12,
           alpha_scale(SURFACE, a), outline=alpha_scale(BORDER, a), width=1)
        txt(d, (x+22+drift, y+20), code, 26, alpha_scale(MUTED, a), True, font_path=FM)
        txt(d, (x+22+drift, y+62), "让 AI 变成…", 16, alpha_scale(MUTED2, a))
    txt(d, (110, 560), "改的都是 AI 的输出侧 —— 红海，且被批为刻板印象", 20, alpha_scale(MUTED, a))

# ---- 场景3：反转 (240-390, 5s) ----
@scene("flip", 150)
def s_flip(i, n, d, im):
    a = fade_in(i, 0, 14) * fade_out(i, n-14, 14)
    draw_grid(d, a)
    txt(d, (110, 110), "同频把镜头翻了过来", 20, alpha_scale(ACCENT, a), True)
    # 左：旧
    rr(d, [110, 180, 560, 520], 16, alpha_scale(SURFACE, a), outline=alpha_scale(BORDER, a), width=1)
    txt(d, (335, 230), "别人：改 AI", 26, alpha_scale(MUTED, a), True, anchor="mm")
    txt(d, (335, 300), "让 AI 扮演人格", 22, alpha_scale(MUTED2, a), anchor="mm")
    txt(d, (335, 360), "输出侧", 18, alpha_scale(MUTED2, a), anchor="mm")
    txt(d, (335, 430), "（红海）", 18, alpha_scale(RED, a), anchor="mm")
    # 箭头
    arrow_a = alpha_scale(ACCENT, a)
    txt(d, (640, 350), "→", 60, arrow_a, True, anchor="mm")
    # 右：新
    rr(d, [720, 180, 1170, 520], 16, alpha_scale(SURFACE2, a), outline=alpha_scale(ACCENT, a), width=2)
    txt(d, (945, 230), "同频：改你", 26, alpha_scale(ACCENT, a), True, anchor="mm")
    txt(d, (945, 300), "测你的使用体质", 22, alpha_scale(TEXT, a), anchor="mm")
    txt(d, (945, 360), "输入侧", 18, alpha_scale(MUTED, a), anchor="mm")
    txt(d, (945, 430), "（空白地带）", 18, alpha_scale(ACCENT, a), anchor="mm")
    txt(d, (640, 590), "从「AI 该怎么说话」→「你该怎么让 AI 对上你」", 22, alpha_scale(TEXT, a), True, anchor="mm")

# ---- 场景4：五维体质 (390-570, 6s) ----
@scene("dims", 180)
def s_dims(i, n, d, im):
    a = fade_in(i, 0, 14) * fade_out(i, n-14, 14)
    draw_grid(d, a)
    txt(d, (110, 96), "核心模型 · 五维使用体质", 20, alpha_scale(ACCENT, a), True)
    txt(d, (110, 140), "不是四个字母，是可拖拽的五个偏好", 32, alpha_scale(TEXT, a), True)
    dims = [
        ("颗粒度", "框架先行", "例子先行", ACCENT),
        ("信息量", "一句话结论", "完整推演", PURPLE),
        ("关系位", "执行指令", "思考搭子", ACCENT),
        ("节奏", "先发散", "唯一解", PURPLE),
        ("语气", "直给", "先接住情绪", ACCENT),
    ]
    y0 = 230
    for k,(axis,lo,hi,col) in enumerate(dims):
        y = y0 + k*86
        txt(d, (110, y+16), axis, 20, alpha_scale(TEXT, a), True)
        # 轨道
        x1, x2 = 300, 980
        rr(d, [x1, y+10, x2, y+22], 6, alpha_scale(SURFACE2, a))
        # 滑块位置（各维不同）
        pos = [0.22,0.78,0.35,0.68,0.84][k]
        sx = int(lerp(x1, x2, pos))
        pulse = 3*math.sin(i*0.06+k)
        d.ellipse([sx-13+pulse, y+1, sx+13+pulse, y+31], fill=alpha_scale(col, a))
        txt(d, (x1, y+44), lo, 14, alpha_scale(MUTED, a))
        txt(d, (x2, y+44), hi, 14, alpha_scale(MUTED, a), anchor="ra")
        txt(d, (1080, y+16), "可拖", 13, alpha_scale(MUTED2, a))
    txt(d, (640, 676), "MBTI 只是默认值，不是判决书 —— 决定权在你", 18, alpha_scale(AMBER, a), anchor="mm")

# ---- 场景5：三件套 (570-750, 6s) ----
@scene("features", 180)
def s_features(i, n, d, im):
    a = fade_in(i, 0, 14) * fade_out(i, n-14, 14)
    draw_grid(d, a)
    txt(d, (110, 96), "从攻略到工具 · 三件套", 20, alpha_scale(ACCENT, a), True)
    cards = [
        ("01", "体质检测", "选类型 + 拖五维\n生成你的体质画像", ACCENT),
        ("02", "使用处方", "舒适设定 + 开局模板\n+ 最难受的雷区", PURPLE),
        ("03", "Prompt 改写器", "把大白话翻译成\n你的专属结构化指令", ACCENT),
    ]
    for k,(num,t,desc,col) in enumerate(cards):
        x = 110 + k*366
        rr(d, [x, 190, x+340, 520], 16, alpha_scale(SURFACE, a), outline=alpha_scale(col, a), width=2)
        txt(d, (x+28, 230), num, 20, alpha_scale(col, a), True, font_path=FM)
        txt(d, (x+28, 300), t, 28, alpha_scale(TEXT, a), True)
        for j,line in enumerate(desc.split("\n")):
            txt(d, (x+28, 370+j*34), line, 18, alpha_scale(MUTED, a))
    # 底部：两个出口
    txt(d, (640, 590), "一套体质，两个出口", 22, alpha_scale(TEXT, a), True, anchor="mm")
    rr(d, [360, 630, 920, 678], 12, alpha_scale(SURFACE2, a), outline=alpha_scale(BORDER, a))
    txt(d, (640, 654), "网页给你看    ·    Skill 给 AI 装", 18, alpha_scale(ACCENT, a), True, anchor="mm")

# ---- 场景6：灵魂·失效信号 (750-930, 6s) ----
@scene("signal", 180)
def s_signal(i, n, d, im):
    a = fade_in(i, 0, 14) * fade_out(i, n-14, 14)
    draw_grid(d, a)
    txt(d, (110, 96), "灵魂功能 · 失效信号", 20, alpha_scale(AMBER, a), True)
    txt(d, (110, 140), "规则要能跑，跑出问题要能提出来", 34, alpha_scale(TEXT, a), True)
    rr(d, [110, 220, 1170, 470], 16, alpha_scale(SURFACE, a), outline=alpha_scale(AMBER, a), width=2)
    txt(d, (150, 268), "⚠", 30, alpha_scale(AMBER, a), True)
    txt(d, (200, 268), "检测到你反复追问「那具体怎么做」", 26, alpha_scale(TEXT, a), True)
    txt(d, (200, 330), "模式可能不合适：你现在更像要例子，而不是框架。", 20, alpha_scale(MUTED, a))
    txt(d, (200, 390), "要不要切成「例子先行」？", 22, alpha_scale(AMBER, a), True)
    txt(d, (640, 530), "不是被动接受人设，而是带着仪表盘开车", 22, alpha_scale(ACCENT, a), True, anchor="mm")
    txt(d, (640, 588), "你说「保持」或「切换」，决定权始终在你", 18, alpha_scale(MUTED, a), anchor="mm")

# ---- 场景7：片尾 (930-1050, 4s) ----
@scene("outro", 120)
def s_outro(i, n, d, im):
    a = fade_in(i, 0, 16) * fade_out(i, n-20, 18)
    draw_grid(d, a)
    cx = W//2
    txt(d, (cx, 280), "同频 TUNE", 56, alpha_scale(TEXT, a), True, anchor="mm")
    txt(d, (cx, 366), "别迁就 AI，让 AI 对上你的频率。", 26, alpha_scale(ACCENT, a), anchor="mm")
    # 三个词
    for k,(w,c) in enumerate([("体质",ACCENT),("处方",PURPLE),("失效信号",AMBER)]):
        x = cx + (k-1)*200
        rr(d, [x-80, 440, x+80, 492], 10, alpha_scale(SURFACE2, a), outline=alpha_scale(c, a))
        txt(d, (x, 466), w, 18, alpha_scale(c, a), True, anchor="mm")
    txt(d, (cx, 560), "非 MBTI 官方测评 · 非心理诊断 · 2026", 15, alpha_scale(MUTED2, a), anchor="mm")

# ============ 渲染 ============
total = sum(d for _,d,_ in SCENES)
print("total frames:", total, "duration:", total/FPS, "s")
frame_no = 0
for name, dur, fn in SCENES:
    for i in range(dur):
        im = base()
        d = ImageDraw.Draw(im)
        fn(i, dur, d, im)
        im.save(f"{FRAMES}/f_{frame_no:05d}.png")
        frame_no += 1
print("rendered", frame_no, "frames")

# 写 ffmpeg 合成脚本
with open("make_video.sh", "w", encoding="utf-8") as f:
    f.write(f'ffmpeg -y -framerate {FPS} -i "{FRAMES}/f_%05d.png" '
            f'-c:v libx264 -pix_fmt yuv420p -crf 20 -movflags +faststart '
            f'"同频TUNE-产品介绍.mp4"\n')
print("ffmpeg script written")
