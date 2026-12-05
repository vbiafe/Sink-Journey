# -*- coding: utf-8 -*-
"""画「灌注红石」「灌注赛特斯石英」两件中间物的 16×16 贴图。

两件都是「原版打底 + 整体换色」，形状一格不动：

  灌注红石     底子是原版红石粉（minecraft:item/redstone）那张粒堆，
               整堆按亮度换成琥珀金——原版那族红全部让位给橙金。
  灌注赛特斯   底子是 AE2 的赛特斯石英（ae2:item/certus_quartz_crystal）那丛晶体，
               整丛换成蜜黄——上半那根长晶柱也一起换，不再留青白。

字符表就是像素图本身：'.' 是透明，其余字母查下面的色板。
新色板按原图的亮度一一对应排：暗部仍是深褐描边，亮部仍是近白高光，
只把色相整族挪到琥珀/蜜黄，所以并排看是「同一件东西泡透了」，不是另起一个形状。

用法：
    python kubejs/tools/gen_infused_textures.py            # 出图
    python kubejs/tools/gen_infused_textures.py --preview   # 另存 8 倍放大到 ~/.capy/work
"""
import os
import sys

from PIL import Image

OUT = "kubejs/assets/kubejs/textures/item"

# 原版红石的粒堆，色板整族换成琥珀金（f 最暗 → d 最亮，与原图明暗一一对应）
REDSTONE_PALETTE = {
    "f": (58, 20, 3, 255),
    "g": (72, 26, 4, 255),
    "e": (88, 34, 5, 255),
    "a": (112, 46, 7, 255),
    "b": (140, 62, 10, 255),
    "c": (188, 94, 16, 255),
    "d": (255, 166, 54, 255),
}

REDSTONE = [
    "................",
    "................",
    "................",
    ".......aa.......",
    "......abca......",
    ".....acdcef.....",
    "....acdcbdef....",
    "...acccdceaef...",
    "..abdcbedbecgf..",
    "..acbcdcbeeaef..",
    "..fecdcbeceegf..",
    "...fecbeaeegf...",
    "....ffgeegff....",
    "......ffff......",
    "................",
    "................",
]

# AE2 赛特斯石英那丛晶体，色板整族换成蜜黄（f 最暗 → c 最亮）
QUARTZ_PALETTE = {
    "f": (54, 34, 6, 255),
    "a": (78, 51, 8, 255),
    "i": (112, 73, 12, 255),
    "g": (134, 91, 16, 255),
    "h": (156, 109, 22, 255),
    "e": (182, 131, 30, 255),
    "d": (208, 157, 44, 255),
    "b": (242, 208, 112, 255),
    "c": (255, 246, 204, 255),
}

QUARTZ = [
    "................",
    "................",
    "........aa......",
    ".......aba......",
    "......acda......",
    ".....acbdea.....",
    ".....acedea.....",
    ".....fbgdga.....",
    ".....fdghgf.aa..",
    "..aa.fdihiiada..",
    "..acaihigeibga..",
    "..abceiagiadga..",
    "..fhdiaaiaagif..",
    "...faafaifaif...",
    "....ff.ff.ff....",
    "................",
]


def render(name, rows, palette):
    assert len(rows) == 16, f"{name}: {len(rows)} 行"
    for i, row in enumerate(rows):
        assert len(row) == 16, f"{name} 第 {i} 行 {len(row)} 格：{row!r}"
        for ch in row:
            assert ch == "." or ch in palette, \
                f"{name} 第 {i} 行有未定义的颜色 {ch!r}"
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != ".":
                px[x, y] = palette[ch]
    path = os.path.join(OUT, f"{name}.png")
    os.makedirs(OUT, exist_ok=True)
    img.save(path)
    return path, img


def main():
    made = [
        render("infused_redstone", REDSTONE, REDSTONE_PALETTE),
        render("infused_certus_quartz", QUARTZ, QUARTZ_PALETTE),
    ]
    for path, _ in made:
        print("写出", path)
    if "--preview" in sys.argv:
        work = os.path.expanduser("~/.capy/work/infused_preview")
        os.makedirs(work, exist_ok=True)
        sheet = Image.new("RGBA", (2 * 16 * 8 + 24, 16 * 8), (28, 30, 34, 255))
        for i, (_, img) in enumerate(made):
            big = img.resize((16 * 8, 16 * 8), Image.NEAREST)
            sheet.alpha_composite(big, (i * (16 * 8 + 24), 0))
        out = os.path.join(work, "infused_items_8x.png")
        sheet.convert("RGB").save(out)
        print("预览", out)


if __name__ == "__main__":
    main()
