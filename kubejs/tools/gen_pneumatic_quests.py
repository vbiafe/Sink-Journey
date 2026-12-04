# -*- coding: utf-8 -*-
"""重排「高温气体」：把「石化精炼与精密气动」那段并进来，新链路当主线。

口径（2026-12-04，用户定：新任务优先）：
  入口是「第一批压缩铁」，出口是「编程器与充气站」，下一章从无人机线接。
  主线 15 格：压缩铁 → 空气压缩机 → 压力管道 → 涡流管 → 地震传感器 → 第一桶原油 →
  精炼厂 → 热气动加工机 → 熔融塑料 → 压力室 → 空印刷电路板 → 紫外线灯箱 →
  蚀刻器 → 无人机 → 编程器与充气站。
  支线 5 格，全部单链，挂在主线下面：
    x = 2.5   压力计 → 安全升级 → 容量与速度升级（调参线，y -3 / -6 / -9）
    x = 20    蚀刻酸（y -3）
    x = 25    压缩铁块（y -3，挂在压力室上）

沿用旧 id：已经写进存档的 15 格一个不删，只把任务与文案换成新口径；新内容补 5 个新 id。

用法：
    python kubejs/tools/gen_pneumatic_quests.py
"""
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l2_layout import crossings  # noqa: E402

NL = "\r\n"
CH = "config/ftbquests/quests/chapters/11bb336ec9b9533e.snbt"
LANG = "config/ftbquests/quests/lang/zh_cn.snbt"

STEP_X = 2.5

MAIN = [
    ("57EE18783CC19EED", []),
    ("7B20000000000120", ["57EE18783CC19EED"]),
    ("31204D143AE71F6C", ["7B20000000000120"]),
    ("7B20000000000020", ["31204D143AE71F6C"]),
    ("7B20000000000030", ["7B20000000000020"]),
    ("72F0F0A761F7BAC2", ["7B20000000000030"]),
    ("3B777A65814CB1E6", ["72F0F0A761F7BAC2"]),
    ("113D916789ACE093", ["3B777A65814CB1E6"]),
    ("040AC4A0F65176E3", ["113D916789ACE093"]),
    ("1FAB7DD2DFC2148D", ["040AC4A0F65176E3"]),
    ("22A7B9C9FE943FBF", ["1FAB7DD2DFC2148D"]),
    ("765570AD06A0C483", ["22A7B9C9FE943FBF"]),
    ("2E72178081573E6E", ["765570AD06A0C483"]),
    ("7B20000000000090", ["2E72178081573E6E"]),
    ("7B20000000000100", ["7B20000000000090"]),
    ("7B20000000000110", ["7B20000000000100"]),
]

# id, 依赖, x, y
BRANCHES = [
    ("0CD5982948BFD360", ["31204D143AE71F6C"], 2.5, -3.0),
    ("79CF9E63494C3148", ["0CD5982948BFD360"], 2.5, -6.0),
    ("2C9F0BC4B2779D1F", ["79CF9E63494C3148"], 2.5, -9.0),
    ("7AB868C12997BBC7", ["1FAB7DD2DFC2148D"], 20.0, -3.0),
    ("560D11F9F119EB2B", ["22A7B9C9FE943FBF"], 25.0, -3.0),
]

# id -> [(item, count, task id)]
TASKS = {
    "57EE18783CC19EED": [
        ("pneumaticcraft:ingot_iron_compressed", 16, "0AA081DAE9FF62F7"),
        ("pneumaticcraft:reinforced_stone", 16, "452308E431620D91"),
    ],
    "7B20000000000120": [("kubejs:pneumatic_machine_frame", 1, "7B20000000000121")],
    "31204D143AE71F6C": [("pneumaticcraft:air_compressor", 1, "7B6B1D080EBDBB7C")],
    "7B20000000000020": [
        ("pneumaticcraft:pressure_tube", 16, "7B20000000000021"),
        ("pneumaticcraft:safety_tube_module", 1, "7B20000000000022"),
    ],
    "7B20000000000030": [
        ("pneumaticcraft:vortex_tube", 1, "7B20000000000031"),
        ("pneumaticcraft:heat_sink", 1, "7B20000000000032"),
    ],
    "72F0F0A761F7BAC2": [("pneumaticcraft:seismic_sensor", 1, "675C566AD7E53E29")],
    "3B777A65814CB1E6": [("pneumaticcraft:oil_bucket", 1, "2C55C991DB437E8A")],
    "113D916789ACE093": [
        ("pneumaticcraft:refinery", 1, "597F854354E11CC3"),
        ("pneumaticcraft:refinery_output", 4, "24C6A7526EEEDF70"),
    ],
    "040AC4A0F65176E3": [
        ("pneumaticcraft:thermopneumatic_processing_plant", 1, "3E150D03F0FFB0BD"),
    ],
    "1FAB7DD2DFC2148D": [
        ("pneumaticcraft:plastic_bucket", 1, "6C0964285088B2EF"),
        ("pneumaticcraft:plastic", 8, "140BB1D2374E1FC6"),
    ],
    "22A7B9C9FE943FBF": [
        ("pneumaticcraft:pressure_chamber_wall", 20, "7F5969870B41488C"),
        ("pneumaticcraft:pressure_chamber_interface", 2, "73BBF167FDC64A9F"),
        ("pneumaticcraft:pressure_chamber_valve", 1, "7B200000000000A1"),
    ],
    "765570AD06A0C483": [("pneumaticcraft:empty_pcb", 1, "42A9482258467402")],
    "2E72178081573E6E": [("pneumaticcraft:uv_light_box", 1, "5019B2E2B5378E32")],
    "7B20000000000090": [
        ("pneumaticcraft:etching_tank", 1, "7B20000000000091"),
        ("pneumaticcraft:printed_circuit_board", 1, "7B20000000000092"),
    ],
    "7B20000000000100": [("pneumaticcraft:drone", 1, "7B20000000000101")],
    "7B20000000000110": [
        ("pneumaticcraft:programmer", 1, "7B20000000000111"),
        ("pneumaticcraft:charging_station", 1, "7B20000000000112"),
    ],
    "0CD5982948BFD360": [("pneumaticcraft:manometer", 1, "6DBA63FF3AD2A1B3")],
    "79CF9E63494C3148": [("pneumaticcraft:security_upgrade", 1, "3C47082CC579BA2E")],
    "2C9F0BC4B2779D1F": [
        ("pneumaticcraft:volume_upgrade", 25, "3563F671DCB6D589"),
        ("pneumaticcraft:speed_upgrade", 10, "31FE13F0B4BA0664"),
    ],
    "7AB868C12997BBC7": [("pneumaticcraft:etching_acid_bucket", 1, "5657574B01CED756")],
    "560D11F9F119EB2B": [("pneumaticcraft:compressed_iron_block", 10, "500AE452EF7F6062")],
}

# id -> [(item, count, reward id)]
REWARDS = {
    "7B20000000000020": [("pneumaticcraft:thermal_lagging", 4, "7B20000000000023")],
    "7B20000000000030": [("pneumaticcraft:small_tank", 2, "7B20000000000033")],
    "7B20000000000090": [("pneumaticcraft:printed_circuit_board", 1, "7B20000000000093")],
    "7B20000000000100": [("pneumaticcraft:gps_tool", 1, "7B20000000000102")],
    "7B20000000000110": [("pneumaticcraft:programming_puzzle", 32, "7B20000000000113")],
    "560D11F9F119EB2B": [("pneumaticcraft:ingot_iron_compressed", 6, "6D64234BB16F1BAD")],
}

FLAGS = {"57EE18783CC19EED": ["ignore_reward_blocking: true"]}

# id: (标题, 副标题, [正文段])；没写的格子保持 lang 原文
TEXT = {
    "7B20000000000120": (
        "气动机械框架", "气动机台的骨架",
        ["钢板四块、压力管两根、压缩铁两块围住蒸汽机壳。",
         "蒸汽机壳是上一代的骨架，压缩铁是这一代的入场券。",
         "八台机台各吃一只，从压缩机到压力室。管路件与无人机不吃，它们长在机台上。"]),
    "31204D143AE71F6C": (
        "空气压缩机", "压缩空气的起点",
        ["往§a空气压缩机§f放入固体燃料即可开始产生气压（液体燃料需使用液体压缩机）。",
         "注意观察当前气压与耐压上限：基础机器耐压为 5 bar，超压会发生爆炸。"]),
    "7B20000000000020": (
        "压力管道与安全控制", "管网输送与防超压",
        ["使用§a压力管道§f连接用气设备，并在管线上安装§a安全阀管道模块§f。",
         "用红石信号连回压缩机并设为“高红石信号禁用”，可在气压达标时自动停机，避免炸机与浪费燃料。"]),
    "7B20000000000030": (
        "涡流管", "气压转热能",
        ["§a涡流管§f消耗气压，红端升温、蓝端降温。",
         "两端需用空气或隔热方块隔开以免冷热中和；在冷端贴上§a散热片§f可进一步提升热端温度。"]),
    "72F0F0A761F7BAC2": (
        "地震传感器", "勘探地下油田",
        ["手持或放置§a地震传感器§f右键探测脚下地形，确认是否存在油田及大致方向与距离。",
         "先定位油脉再向下挖掘，采集第一桶原油。"]),
    "113D916789ACE093": (
        "精炼厂", "多方块原油分馏",
        ["底层放置§a精炼厂控制器§f，上方垂直堆叠§a精炼厂输出端§f（2 层 100℃ 产柴油/渣油，3 层 150℃ 多出石脑油，4 层 200℃ 可出液化石油气）。",
         "将涡流管热端贴在控制器侧面加热，达到对应温度门槛即可分馏出相应油品。"]),
    "040AC4A0F65176E3": (
        "热气动加工机", "流体转化与裂解",
        ["§a热气动加工机§f可在受控温度与气压下完成流体转化与裂解。",
         "例如 100 mB 液化石油气搭配煤炭、维持 100℃ 可产出 1000 mB §a熔融塑料§f；油品间的裂解也在此进行。"]),
    "22A7B9C9FE943FBF": (
        "压力室", "高压合成空间",
        ["使用§a压力室墙壁§f搭建至少 3×3×3 的密闭空腔（可替换玻璃观察），并嵌入§a压力室气阀§f通气与一对§a压力室接口§f进出物品。",
         "空间越小升压越快，前期 3×3×3 即可满足压缩铁与空电路板等高压合成需求。"]),
    "2E72178081573E6E": (
        "紫外线灯箱", "PCB 曝光",
        ["将§a空印刷电路板§f放入通气的§a紫外线灯箱§f曝光，曝光度越高蚀刻成功率越高，达到 100% 不会失败。",
         "曝光越接近尾声进度越慢，可用红石比较器读取进度实现自动出料。"]),
    "7B20000000000090": (
        "蚀刻器", "蚀刻与电路板成品",
        ["将曝光后的电路板放入装有§a蚀刻酸§f的§a蚀刻器§f中蚀刻出线路。",
         "适当加热（50℃ 以上更明显）可加快蚀刻但会增加酸耗；完成后组装元件即可获得§a组装好的印刷电路板§f。"]),
    "7B20000000000100": (
        "无人机", "气动自动化载具",
        ["结合塑料与成品印刷电路板制作§a无人机§f，用于搬运物品/流体、采掘、农业或长距离输油。",
         "相比长距离铺设管线，无人机在跨区域调度上更灵活。"]),
    "7B20000000000110": (
        "编程器与充气站", "自动调度与续航",
        ["使用§a编程器§f与§a编程拼图§f编写无人机任务逻辑并写入设备。",
         "搭配通气的§a充气站§f，无人机低气压时会自动返回补气，实现持续自动化运行。"]),
}


def layout():
    pos = {}
    for i, (qid, _deps) in enumerate(MAIN):
        pos[qid] = (i * STEP_X, 0.0)
    for qid, _deps, x, y in BRANCHES:
        pos[qid] = (float(x), float(y))
    return pos


def all_cells():
    cells = []
    deps = dict(MAIN)
    deps.update({qid: d for qid, d, _x, _y in BRANCHES})
    for qid in deps:
        cells.append((qid, "T" + qid, None, deps[qid], 0.0, 0.0, "x", 1, "", "t", "s", ["d"]))
    return cells


def num(v):
    return ("%.1f" % v) + "d"


def task_block(item, count, tid, indent="\t\t\t\t"):
    return NL.join([
        indent + "{",
        indent + "\tcount: %dL" % count,
        indent + '\tid: "%s"' % tid,
        indent + '\titem: { count: 1, id: "%s" }' % item,
        indent + '\ttype: "item"',
        indent + "}",
    ])


def reward_block(item, count, rid):
    return NL.join([
        "\t\t\trewards: [{",
        "\t\t\t\tcount: %d" % count,
        '\t\t\t\tid: "%s"' % rid,
        '\t\t\t\titem: { count: 1, id: "%s" }' % item,
        '\t\t\t\ttype: "item"',
        "\t\t\t}]",
    ])


def quest_block(qid, deps, x, y):
    lines = ["\t\t{"]
    if deps:
        lines.append("\t\t\tdependencies: [%s]" % ", ".join('"%s"' % d for d in deps))
    lines.append('\t\t\tid: "%s"' % qid)
    lines.extend(FLAGS.get(qid, []))
    if qid in REWARDS:
        for item, count, rid in REWARDS[qid]:
            lines.append(reward_block(item, count, rid))
    tasks = TASKS[qid]
    if len(tasks) == 1:
        item, count, tid = tasks[0]
        lines.append("\t\t\ttasks: [{")
        lines.append("\t\t\t\tcount: %dL" % count)
        lines.append('\t\t\t\tid: "%s"' % tid)
        lines.append('\t\t\t\titem: { count: 1, id: "%s" }' % item)
        lines.append('\t\t\t\ttype: "item"')
        lines.append("\t\t\t}]")
    else:
        lines.append("\t\t\ttasks: [")
        for item, count, tid in tasks:
            lines.append(task_block(item, count, tid))
        lines.append("\t\t\t]")
    lines.append("\t\t\tx: %s" % num(x))
    lines.append("\t\t\ty: %s" % num(y))
    lines.append("\t\t}")
    return NL.join(lines)


def write_chapter():
    text = io.open(CH, encoding="utf-8", newline="").read()
    head, rest = text.split("\tquests: [", 1)
    pos = layout()
    bad = crossings(all_cells(), pos)
    if bad:
        raise SystemExit("布局有交叉：%s" % bad)
    deps = dict(MAIN)
    deps.update({qid: d for qid, d, _x, _y in BRANCHES})
    blocks = []
    for qid in sorted(pos):
        x, y = pos[qid]
        blocks.append(quest_block(qid, deps[qid], x, y))
    body = NL.join(blocks)
    io.open(CH, "w", encoding="utf-8", newline="").write(
        head + "\tquests: [" + NL + body + NL + "\t]" + NL + "}" + NL)
    return len(blocks)


def text_block(qid, title, sub, desc):
    lines = ["\tquest.%s.quest_desc: [" % qid]
    for para in desc:
        lines.append('\t\t"%s"' % para)
    lines.append("\t]")
    lines.append('\tquest.%s.quest_subtitle: "%s"' % (qid, sub))
    lines.append('\tquest.%s.title: "%s"' % (qid, title))
    return lines


def write_lang():
    lines = io.open(LANG, encoding="utf-8", newline="").read().split(NL)
    entries, i = [], 0
    start = re.compile(r"	(quest|chapter|chapter_group|task)\.[^\s:]+\.")
    while i < len(lines):
        line = lines[i]
        if line == "}":
            entries.append(("TAIL", lines[i:]))
            break
        if start.match(line):
            j = i + 1
            while j < len(lines) and not start.match(lines[j]) and lines[j] != "}":
                j += 1
            entries.append((line, lines[i:j]))
            i = j
            continue
        entries.append((None, [line]))
        i += 1
    out = []
    for key, block in entries:
        if key and key.startswith("	quest."):
            qid = re.match(r"	quest\.([0-9A-F]{16})\.", key).group(1)
            if qid in TEXT:
                continue
        out.append((key, block))
    for qid in sorted(TEXT):
        block = text_block(qid, *TEXT[qid])
        key = block[0]
        at = len(out)
        for n, (k, _b) in enumerate(out):
            if k and k.startswith("	quest.") and k > key:
                at = n
                break
            if k == "TAIL":
                at = n
                break
        out.insert(at, (key, block))
    flat = [line for _k, block in out for line in block]
    io.open(LANG, "w", encoding="utf-8", newline="").write(NL.join(flat))
    return len(TEXT)


if __name__ == "__main__":
    n = write_chapter()
    t = write_lang()
    print("高温气体：%d 格，宽 %.1f，改文案 %d 格" % (n, max(x for x, _y in layout().values()), t))
