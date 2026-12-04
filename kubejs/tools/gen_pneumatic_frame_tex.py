#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""气动机械框架的方块贴图（16×16）。

口径：一块「气动机台的骨架」。外圈是带倒角的钢框，往里凹一圈承压腔，
四角四枚黄铜铆钉，中间一道十字加强筋，筋心一枚黄铜压力表。

画法沿用 tools/ 里那套：色阶从同一根色相里取，光源固定在左上，暗部偏冷、
亮部偏暖，alpha 只有 0 和 255，色阶之间硬切，不描抗锯齿。

输出：kubejs/assets/kubejs/textures/block/pneumatic_machine_frame.png
用法：python kubejs/tools/gen_pneumatic_frame_tex.py
      python kubejs/tools/gen_pneumatic_frame_tex.py --dump   # 顺带打印索引图
"""

import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "kubejs", "assets", "kubejs", "textures", "block")
PREVIEW = os.path.join(ROOT, "kubejs", "tools", "build")
NAME = "pneumatic_machine_frame.png"

# 钢：0 最暗（轮廓）→ 4 最亮（高光）。暗端偏蓝，亮端偏黄。
STEEL = [
    (34, 39, 47),
    (55, 61, 70),
    (96, 102, 111),
    (136, 143, 152),
    (178, 185, 194),
]
# 黄铜：铆钉与压力表
BRASS = [
    (88, 58, 22),
    (138, 96, 38),
    (188, 140, 64),
    (226, 182, 100),
]

B_DARK, B_MID, B, B_HI = BRASS


def build():
    """逐像素铺一张 16×16：先外框与凹腔，再十字筋，最后铆钉与压力表。"""
    grid = [[STEEL[1]] * 16 for _ in range(16)]

    # 外框两格厚：左上受光，右下背光，最外一圈压到暗阶
    for i in range(16):
        grid[0][i] = STEEL[2]
        grid[i][0] = STEEL[3]
        grid[1][i] = STEEL[4]
        grid[i][1] = STEEL[4]
        grid[15][i] = STEEL[0]
        grid[i][15] = STEEL[0]
        grid[14][i] = STEEL[1]
        grid[i][14] = STEEL[1]

    # 凹腔的上沿与左沿吃阴影，下沿与右沿接光——这样中间才像挖下去的一口腔
    for i in range(2, 14):
        grid[2][i] = STEEL[0]
        grid[i][2] = STEEL[0]
        grid[13][i] = STEEL[2]
        grid[i][13] = STEEL[2]

    # 十字加强筋：横竖各两格，上/左面受光，下/右面背光
    for x in range(2, 14):
        grid[7][x] = STEEL[4]
        grid[8][x] = STEEL[0]
    for y in range(2, 14):
        grid[y][7] = STEEL[4]
        grid[y][8] = STEEL[0]

    # 四枚黄铜铆钉，钉在凹腔四角
    for cx, cy in ((4, 4), (10, 4), (4, 10), (10, 10)):
        for x in (cx, cx + 1):
            for y in (cy, cy + 1):
                grid[y][x] = B_HI if (x == cx and y == cy) else B

    # 筋心压力表：黄铜方座 + 一格亮针 + 一格暗影
    for x in range(6, 10):
        for y in range(6, 10):
            edge = x in (6, 9) or y in (6, 9)
            grid[y][x] = B_DARK if edge else B_MID
    grid[6][6] = B_DARK
    grid[7][7] = B_HI
    grid[8][8] = B_DARK
    return grid


def paint(grid):
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    for y in range(16):
        for x in range(16):
            px[x, y] = grid[y][x] + (255,)
    return img


def dump(grid):
    for row in grid:
        print("".join("-" if c in STEEL else "+" for c in row))
    print("钢 %d 格 / 黄铜 %d 格" % (
        sum(1 for row in grid for c in row if c in STEEL),
        sum(1 for row in grid for c in row if c in BRASS)))


def main():
    os.makedirs(OUT, exist_ok=True)
    grid = build()
    img = paint(grid)
    img.save(os.path.join(OUT, NAME))
    # 8 倍预览：贴图是 16×16，放大才看得出倒角与铆钉
    os.makedirs(PREVIEW, exist_ok=True)
    img.resize((128, 128), Image.NEAREST).save(
        os.path.join(PREVIEW, "pneumatic_machine_frame_preview.png"))
    if "--dump" in sys.argv:
        dump(grid)
    print("贴图已生成 → %s" % os.path.join(OUT, NAME))


if __name__ == "__main__":
    main()
