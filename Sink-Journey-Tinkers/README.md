# Sink Journey Tinkers

Sink Journey 整合包的匠魂附属：**plusTiC 8.0.3（Minecraft 1.12.2）** 的**材料**与**特性**
移植到 1.21.1 的匠魂（`NeoTinkers-1.21.1-3.12.1` + `NeoMantle-1.21.1-1.21.0`）。

另外搬了 Tinkers' Addons 1.12.1 的两件机制——自动修复（`auto_repair`）和四件强化位工具箱，
因为 plusTiC 的 `botanical` 用的就是它那套强化位模型。

moartinkers 与 tinkersaether 不在范围里：前者没有材料落在本包已装的上游模组上，后者要 Aether
（本包没装）。理由和跳过清单见 `docs/PORT_SCOPE.md` §1、§8。

口径不是「再开一套材料体系」，而是接进整合包已有的那条梯子：金属锭统一到 `c:ingots/*` 与
工业升级，熔体只有 `tconstruct:molten_<metal>` 一个 id，`kubejs/data/tconstruct` 里那 27 种
自建金属**不在这里重复**。取舍、换算锚点、跳过清单全在
[docs/PORT_SCOPE.md](docs/PORT_SCOPE.md)，逐材料数值在
[docs/MATERIAL_TABLE.md](docs/MATERIAL_TABLE.md)。

## 现在有什么

| 内容 | 状态 | 位置 |
| --- | --- | --- |
| 25 种 plusTiC 材料（16 金属/晶体 + 3 合金 + 神秘 + 实用拓展 7 种，`sjtinkers:` 命名空间） | 数据包，已编译 | `data/sjtinkers/tinkering/materials/**`、`data/sjtinkers/recipe/tools/materials/**` |
| 原来在 KubeJS 里的 27 种金属（`tconstruct:` 命名空间，id 未改） | 从 `kubejs/` 整体搬进来 | `data/tconstruct/**`、`assets/tconstruct/lang/**` |
| 四件「工具箱」= 额外强化位（Tinkers' Addons） | 数据包修饰符 + 配方 | `data/sjtinkers/tinkering/modifiers/bonus_modifier_*.json`、`recipe/tools/modifiers/upgrade/**` |
| 改良 / auto-repair（Tinkers' Addons） | Java 修饰符，按 1.21 的 tick 钩子重写 | `src/main/java/com/vbiafe/sjtinkers/modifier/SJTModifiers.java` |
| 45 种熔体（18 + 27）+ 浇筑 / 熔化 / 冶炼炉熔锭配方 | Java 流体 + 数据包，已编译 | `src/main/java/.../fluid/SJTFluids.java`、`data/c/tags/fluid/**` |
| 3 种合金（米利恩 / 锇莹黑 / 锇铱）+ 合金配方；锇莹黑另有锭物品，替代原先 KubeJS 的锇莹黑合金 | 数据包 + Java 熔体，已编译 | `data/sjtinkers/recipe/smeltery/alloys/**` |
| plusTiC 自定义特性（恶魔之力 / 大地之坚 / 元素 / 光照会 / 自然的祝福 / 法力 / 植物学 / 血腥玛丽 / 时髦 / 奇观 / 防腐 / 最后关头 …） | Java 修饰符，已编译，共 39 个 | `src/main/java/.../modifier/SJTModifiers.java`、`.../modifier/trait/` |
| EnderIO 合金炉（可选）：锇莹黑 / 锇铱两条按 `c:ingots/*` 标签的合金配方 | 数据包 + `neoforge:mod_loaded` 条件，已编译 | `data/sjtinkers/recipe/alloy_smelting/**` |
| 三件被匠魂 3 删掉的武器：武士刀 / 西洋剑 / 长剑（含连击、穿刺、蓄力突进） | Java + 数据包，已编译 | `src/main/java/.../item/**`、`data/sjtinkers/tinkering/tool_definitions/**`，见 `docs/TOOLS.md` |
| 需要 GUI / 网络 / 缺失模组 API 的特性、tinkersaether 模块 | 未做 | 见 `docs/PORT_SCOPE.md` §8 |

**没进游戏跑过。**（12-05 起客户端能启动、资源包与 16→25 种材料注册无报错，但世界数据包与工具还没手动验过。） 目前只做到「数据包路径与 JSON 形状对着匠魂 jar 核过、物品 id 逐个对过模组 jar、
离线编译通过」。验收清单在 `docs/PORT_SCOPE.md` §9。

## 结构

```
src/main/java/com/vbiafe/sjtinkers/   模组入口与 Java 特性
src/main/resources/data/sjtinkers/    材料 / 属性 / 特性 / 修饰符 / 配方
src/main/resources/assets/sjtinkers/  渲染底色与语言文件
tools/gen_materials.py                从 plusTiC 名册生成上面那批 JSON（改表后重跑）
tools/build-offline.sh                离线构建（本机连不上 maven.neoforged.net）
docs/PORT_SCOPE.md                    移植口径、跳过清单、验收
docs/MATERIAL_TABLE.md                第一批材料数值表
```

## 构建

```bash
# jar 放 libs/（该目录被 .gitignore 忽略）
mkdir -p libs
cp "../mods/NeoTinkers-1.21.1-3.12.1-v1.36.jar" "../mods/NeoMantle-1.21.1-1.21.0-v1.28.jar" libs/

# 只构建
tools/build-offline.sh

# 构建并直接装进整合包（构建 + 复制 + sha1 校验）
tools/build-offline.sh --install
```

有网的机器上也可以走标准 MDK 流程（`./gradlew build`）。数据包内容**重启**才生效，
`/reload` 只重读数据包、不重读资源包，语言文件改动尤其要重启。
