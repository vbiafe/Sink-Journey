# -*- coding: utf-8 -*-
"""重排「工业之始」：主线一条直线，四条支线分挂上下，依赖线 0 交叉。

为什么写生成器：
  这一章的任务 id 写进存档，换 id 等于清零进度。生成器只改 dependencies / x / y，
  图标、形状、任务、奖励原样保留；文案按 TEXT 表就地改写（同 id 覆盖，不搬 key）。

口径（2026-12-05 重构：按冒险章的「一格一个节拍」重写文案）：
  入口是上一章的「原型流式腐蚀釜」，出口是「蒸汽轧机」，下一章从「研究笔记·电力」接。
  主线 13 格，y = 0，一格 2.0：
    青铜 → 蒸汽机壳 → 管道 → 锅炉 → 加热器 → 过热蒸汽 → 压力调节器 →
    多方块锅炉 → 微型熔炉 → 高炉 → 出钢 → 强化铁砧 → 蒸汽轧机。
  支线 12 格，全部单链，竖直挂在主线格子正上方或正下方：
    y = +4   研究 2 格（演算数据 → 机械蓝图，挂在「蒸汽机壳」上）
    y = -4   输送与储能 3 格（包线机 → 泵 → 储存器，挂在「蒸汽机壳」上）
    y = -4   矿物 2 格（分离器 → 洗选，挂在「多方块锅炉」上，锅炉供汽）
    y = -8   蒸汽机台 5 格（粉碎 → 压缩 → 切割 → 提取 → 乳胶，挂在「压力调节器」上）

  竖线只落在没格子的 x 上：机台的锚点在 x = 12，一路下到 -8 不碰任何格子；
  矿物支线走 x = 14 的短竖线。摆完直接跑 crossings()，有交叉就不写文件。

用法：
    python kubejs/tools/gen_steam_quests.py
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l2_layout import crossings  # noqa: E402

NL = "\r\n"
CH = "config/ftbquests/quests/chapters/5fe0048b1a2b6a65.snbt"
LANG = "config/ftbquests/quests/lang/zh_cn.snbt"
ENTRY = "04775118903D8E3F"   # 原始时代出口：原型流式腐蚀釜

STEP_X = 2.0

MAIN = [
    ("6BDDB3A36AADF646", ENTRY),
    ("0706F92EF2C236B8", "6BDDB3A36AADF646"),
    ("2C027D8994527225", "0706F92EF2C236B8"),
    ("4C2722480E36EC49", "2C027D8994527225"),
    ("0FEC076007556020", "4C2722480E36EC49"),
    ("50FFF3DA2CF84C7F", "0FEC076007556020"),
    ("79789218839D6E7D", "50FFF3DA2CF84C7F"),
    ("43D5726B73FFD4E3", "79789218839D6E7D"),
    ("35673E8862ECC966", "43D5726B73FFD4E3"),
    ("5A1B000000000010", "35673E8862ECC966"),
    ("6FC90AA2AAA16C3F", "5A1B000000000010"),
    ("39224A23A36F5D89", "6FC90AA2AAA16C3F"),
    ("35B9A0B50B6D5A7C", "39224A23A36F5D89"),
]

# id, 依赖, x, y
BRANCHES = [
    ("5A1B000000000005", "0706F92EF2C236B8", 2, 4),
    ("5A1B000000000002", "5A1B000000000005", 4, 4),
    ("22372738BD8CBD0F", "0706F92EF2C236B8", 2, -4),
    ("34DB73A960C0D660", "22372738BD8CBD0F", 4, -4),
    ("3144BDD432A185BD", "34DB73A960C0D660", 6, -4),
    ("285AC19CE5FBC3ED", "43D5726B73FFD4E3", 14, -4),
    ("5FE00000000000C1", "285AC19CE5FBC3ED", 16, -4),
    ("553DE08FF8207EFC", "79789218839D6E7D", 12, -8),
    ("160B66057D2A2BC2", "553DE08FF8207EFC", 14, -8),
    ("3FFD6CD6131BB41E", "160B66057D2A2BC2", 16, -8),
    ("0C5D79478D494E93", "3FFD6CD6131BB41E", 18, -8),
    ("19F5071BFF298275", "0C5D79478D494E93", 20, -8),
]

# id: (标题, 副标题, [正文段])
TEXT = {
    "6BDDB3A36AADF646": (
        "三份铜，一份锡", "老配方，别问为什么",
        ["三块铜配一块锡，一起丢进炉子，出来就是 §a青铜§f。它比纯铜硬一点，颜色也沉一点。", "", "青铜板是这一章的地基：往后每一只蒸汽机壳，都从两块青铜板起头。做少了，你会回来补的。"]),
    "0706F92EF2C236B8": (
        "先给自己搭个壳", "铁板六，青铜板二",
        ["每只 §a蒸汽机壳§f 要六张铁板、两张青铜板，外加一只列车机壳。听着贵，可这一整章的机器都长在壳上。", "", "先做八只，夹一颗黄铜之心，你的第一台蒸汽机就成了。以后不够，再回来补。"]),
    "2C027D8994527225": (
        "铜管，永远不嫌多", "普通蒸汽只认这条路",
        ["六节 §a蒸汽管道§f，铜板加青铜外壳。普通蒸汽只走管道，你把它灌进胶囊里，它是不认的。", "", "两台机器贴着放也能传汽。隔得远了就老实铺管——这一步省不得，汽走不到，机器就是个铁疙瘩。"]),
    "4C2722480E36EC49": (
        "它只会烧水", "但烧得挺好",
        ["别指望它干别的，这台 §a蒸汽锅炉§f 一辈子只烧水。燃料槽塞满、水接上，它每三刻吐 2mB 蒸汽。", "", "汽先走管道，再进加热器。现在就把机器接上，它只会干转给你看。"]),
    "0FEC076007556020": (
        "再烧一遍", "普通蒸汽它看不上",
        ["普通蒸汽从这边进来，在 §a加热器§f 里再过一遍，才叫过热蒸汽。", "", "§c注意：§f压力调节器只认过热蒸汽。加热器不点火，整条线一格都不走。", "过热蒸汽装不进蒸汽管道，要么走流体管道，要么装胶囊里拎着走。"]),
    "50FFF3DA2CF84C7F": (
        "烫到不敢摸", "先存满一罐再说话",
        ["蒸汽烧第二遍就是 §a过热蒸汽§f，烫到蒸汽管道吃不消。", "", "它只走流体管道，或者装进胶囊带着走。压力调节器等就是它——空着手去调压，什么也调不出来。"]),
    "79789218839D6E7D": (
        "调错就白干", "底下垫熔岩，它才转",
        ["过热蒸汽从这儿变成压力。机器底下不垫熔岩，它就一动不动。", "", "压力调到机器要的那一档：高了不动，低了也不动，两头都是白费。它还得贴着机器放，压力不走管道，也塞不进箱子。"]),
    "43D5726B73FFD4E3": (
        "这回是间屋子", "五件套，少一件就是堆铁",
        ["外壳、控制器、储罐、加热器、热交换器，五件围起来才算一间 §a锅炉房§f。", "", "每刻 1mB 水换 2mB 蒸汽，同样一桶水，它给你两倍的汽。热交换器里要塞十根线圈和一只铁氧体环形电感。", "控制器自己不会点火，别站在那儿等。"]),
    "35673E8862ECC966": (
        "一炉一块", "零碎小活都塞给它",
        ["手上胶囊里的熔融金属没处倒？右键 §a微型熔炉§f，顶上立刻冒出一块粗锭，再右键一次取走。", "", "零星小批量全靠它。要成吨的钢，还是得等下一座高炉。"]),
    "5A1B000000000010": (
        "3×3×3，别摆歪", "五格零件，各有各的活",
        ["二十二块炉块堆成一座 3×3×3 的 §a高炉§f，其中五格要换成零件：顶面进铁，后壁进水，左壁出料，右壁挂加热泵，控制器放在正前壁最下一格。", "", "拿锻造锤右键组装。加热泵满热、炉里有蒸汽、料槽有铁锭，三条齐了才开工。", "蒸汽加压能提产，压得越高越费；炉温靠贴着外墙的液体加热器烧岩浆顶着。"]),
    "6FC90AA2AAA16C3F": (
        "铁变成钢", "一炉三分钟",
        ["铁锭丢进料槽，等三分钟，出来就是 §a钢锭§f。富碳气氛把铁里的碳压到钢的范围，渣子留在炉里。", "", "钢只从高炉出。熔炼炉那条捷径，早就封掉了。"]),
    "39224A23A36F5D89": (
        "敲得动钢的砧", "三块钢板、两块青铜板",
        ["三块钢板、两块青铜板、一只铁砧，砸成 §a强化铁砧§f。普通铁砧在钢面前就是个摆设，它才是干重活的那块。", "", "顺带一提，蒸汽轧机得架在它上面——没有它，轧机立不起来。"]),
    "35B9A0B50B6D5A7C": (
        "把锭压成板", "它得站在强化铁砧上",
        ["§a蒸汽轧机§f 把锭压成板，把板再压薄，是蒸汽时代最后一件成型设备。", "", "它必须架在强化铁砧上。钢走到这一步，才算真用上。板压出来，这一章就收尾了——下一站，电。"]),
    "5A1B000000000005": (
        "先算，再做", "应力 8、转速 32",
        ["机械研究台吃旋转应力：应力 8，转速 32。研究基质加一张纸，六秒出两份 §a演算数据§f。", "", "它不收研究笔记。换蓝图、点研究，都得从这两份纸开始。"]),
    "5A1B000000000002": (
        "六份纸换一张图", "应力 16、转速 32",
        ["一张空白蓝图、六份演算数据、四块黄铜板，十二秒印一张 §a机械蓝图§f，应力要 16，转速 32。", "", "这一张下去，整个蒸汽时代就解锁了：era.steam 和精密构件一起到手。"]),
    "553DE08FF8207EFC": (
        "手可以歇了", "一份矿，两份粉",
        ["原型机得你站在旁边守着，它不用。粗矿、原矿丢进去，出来是双份矿粉。", "", "矿石从此不白烧。加工线第一道就是它，后面压缩、切割顺着排下去。"]),
    "160B66057D2A2BC2": (
        "压到它服气", "板与外壳都走这条线",
        ["蒸汽驱动的冲压，板与外壳从此走流水线。", "", "挤压原型机别急着拆——它不吃蒸汽，零活还能顶一阵。板压出来，进切割机切杆切片。"]),
    "3FFD6CD6131BB41E": (
        "一刀两断", "板切杆，块切片",
        ["把板切成杆，把块切成片，都是这台机器干的。很多零件的最后一道工序就在这儿。", "", "杆进工作台；后面电力时代的挤出机，也吃它切出来的东西。"]),
    "0C5D79478D494E93": (
        "榨干最后一点", "生橡胶从这儿变橡胶",
        ["生橡胶丢进去，出来是能用的 §a橡胶§f。别的料它也榨，一点不挑。", "", "榨出来的液体装胶囊，或者接流体管道走。"]),
    "19F5071BFF298275": (
        "橡胶的前半生", "从橡胶木里挤出来",
        ["拿橡胶木右键它，挤出来的是 §a乳胶§f。", "", "乳胶晾干才是橡胶，而橡胶是这一章所有密封件的料。密封件一缺，先漏的是锅炉和管道。"]),
    "22372738BD8CBD0F": (
        "线还是那根线", "一次裹更多，还不歪",
        ["原始包线机换成蒸汽驱动，一次处理更多线，绝缘层也不会被扯歪了。", "", "这条线上三台各管一样：它出绝缘线，泵抽液体，储存器扛压力。三台都不必经，缺了自己跑腿补。"]),
    "34DB73A960C0D660": (
        "不用再长按右键", "通上蒸汽和水，它自己干活",
        ["原型泵的成年版。通上蒸汽和水，它自己送液体。", "", "锅炉、加热器、热交换器都要水，泵一摆，管线就算通了。后面接一只储存器，压力不容易塌。"]),
    "3144BDD432A185BD": (
        "存一点压力", "一面进，其余方向只出",
        ["蒸汽只从安装的那一面进，其余方向只出。", "", "把它当一块蒸汽电池：机器贴着它，就不怕断供。峰谷它扛着，机器不用排队等汽。"]),
    "285AC19CE5FBC3ED": (
        "石头还给石头", "九种金属，九张脸",
        ["致密矿石进去，有用的和废石分开。不用电网，蒸汽就够它转。", "", "产物概率比电动版低一点，这个时代够用。它只认九种金属——全矿种洗选，要等电力时代。"]),
    "5FE00000000000C1": (
        "把脉石洗掉", "不涨产量，省燃料",
        ["碎矿泡进水里，沫子带走脉石，剩下的就是 §a净碎矿§f。", "", "这一步不涨产量，但石头少一半，熔炼就少烧一半燃料。IU 只给九种金属写了洗选口，别的矿种它不理。"]),
}


def layout():
    pos, cells = {}, []
    for i, (qid, dep) in enumerate(MAIN):
        pos[qid] = (i * STEP_X, 0.0)
        cells.append((qid, i * STEP_X, 0.0, [dep]))
    for qid, dep, x, y in BRANCHES:
        pos[qid] = (float(x), float(y))
        cells.append((qid, float(x), float(y), [dep]))
    return pos, cells


def parse_blocks(text):
    head, body = text.split("quests: [", 1)
    chunks = re.split(r"\r\n\t\t\{\r\n", body)
    return head, chunks


def set_field(block, field, value):
    pat = re.compile(r"(^|\r\n)(\t\t\t" + field + r": )[^\r\n]*")
    if not pat.search(block):
        if field == "dependencies":
            return "\t\t\t%s: %s\r\n%s" % (field, value, block)
        raise SystemExit("找不到字段 %s" % field)
    return pat.sub(lambda m: m.group(1) + m.group(2) + value, block, count=1)


def apply_layout():
    text = io.open(CH, encoding="utf-8", newline="").read()
    head, chunks = parse_blocks(text)
    pos, cells = layout()
    bad = crossings(cells, pos)
    if bad:
        raise SystemExit("布局有交叉：%s" % bad)
    deps = {c[0]: c[3] for c in cells}
    seen = set()
    for i in range(1, len(chunks)):
        m = re.search(r'\r\n\t\t\tid: "([0-9A-F]{16})"', chunks[i])
        if not m:
            continue
        qid = m.group(1)
        if qid not in pos:
            continue
        seen.add(qid)
        x, y = pos[qid]
        block = set_field(chunks[i], "dependencies",
                          "[%s]" % ", ".join('"%s"' % d for d in deps[qid]))
        block = set_field(block, "x", "%.1fd" % x)
        block = set_field(block, "y", "%.1fd" % y)
        chunks[i] = block
    missing = set(pos) - seen
    if missing:
        raise SystemExit("章节里找不到：%s" % sorted(missing))
    io.open(CH, "w", encoding="utf-8", newline="").write(
        head + "quests: [" + (NL + "\t\t{" + NL).join(chunks))
    return len(seen)


def lang_block(qid, title, sub, desc):
    lines = ["\tquest.%s.title: \"%s\"" % (qid, title),
             "\tquest.%s.quest_subtitle: \"%s\"" % (qid, sub),
             "\tquest.%s.quest_desc: [" % qid]
    for i, para in enumerate(desc):
        lines.append("\t\t\"%s\"" % para)
    lines.append("\t]")
    return "\r\n".join(lines)


def apply_text():
    text = io.open(LANG, encoding="utf-8", newline="").read()
    lines = text.split(NL)
    for qid, (title, sub, desc) in TEXT.items():
        prefix = "\tquest.%s." % qid
        out, i, placed = [], 0, False
        while i < len(lines):
            if lines[i].startswith(prefix):
                i += 1
                while i < len(lines) and not lines[i].startswith("\tquest.") \
                        and not lines[i].startswith("\tchapter."):
                    i += 1
                if not placed:
                    out.extend(lang_block(qid, title, sub, desc).split(NL))
                    placed = True
                continue
            out.append(lines[i])
            i += 1
        if not placed:
            raise SystemExit("lang 里找不到 %s" % qid)
        lines = out
    io.open(LANG, "w", encoding="utf-8", newline="").write(NL.join(lines))


if __name__ == "__main__":
    n = apply_layout()
    apply_text()
    pos = layout()[0]
    w = max(x for x, _y in pos.values())
    ys = sorted({y for _x, y in pos.values()})
    print("工业之始：%d 格，宽 %.1f，y %.0f..%.0f，0 交叉" % (n, w, ys[0], ys[-1]))
