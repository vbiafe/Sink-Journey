# 气动机械框架（气动机台的骨架）

> 版本：本包 1.21.1 / NeoForge / PneumaticCraft 8.2.24 / KubeJS 2101
> 方块：`kubejs:pneumatic_machine_frame`（`startup_scripts/custom_blocks.js`，改完要重启）
> 配方：`kubejs/server_scripts/pneumatic/machine_frame.js`（`/reload` 生效）
> 贴图：`tools/gen_pneumatic_frame_tex.py` → `assets/kubejs/textures/block/pneumatic_machine_frame.png`
> 任务：`config/ftbquests/quests/chapters/11bb336ec9b9533e.snbt` 的 `7B20000000000120`

---

## 0. 一句话

机壳套娃在气动这一档加一层：**蒸汽机壳 → 气动机械框架 → 八台机台**。
框架不是新机器，是气动机台的骨架；一台机台吃一只，管道与终端不吃。

```
蒸汽机壳（蒸汽时代那格）
        │ 工作台：铁板 ×4 + 压力管 ×2 + 压缩铁 ×2
        ▼
   气动机械框架 ──┬─▶ 空气压缩机 ─▶ 液体压缩机
                  ├─▶ 精炼厂
                  ├─▶ 热气动加工机
                  ├─▶ 流体混合器
                  ├─▶ 蚀刻器 ─▶ 紫外线灯箱
                  └─▶ 压力室墙壁（一次 16 块）
```

## 1. 框架本体

工作台，3×3：

```
S P S        S = #c:plates/iron         铁板 ×4
I C I        P = pneumaticcraft:pressure_tube   压力管 ×2
S P S        I = #c:ingots/compressed_iron      压缩铁 ×2
             C = kubejs:steam_casing    蒸汽机壳 ×1
```

配方 id `kubejs:crafting/pneumatic_machine_frame`。

四样料的分工写清：蒸汽机壳是上一代的骨架（套娃的那一层），压缩铁是气动时代的
入场券（爆炸合成已封，只走 Create 序列装配，见 `create/compressed_iron.js`），
压力管给出两个进气口，铁板是外框。全程不碰电。

方块可放置，硬度 4、抗性 9、镐挖，音效 metal。贴图由生成器画：
外圈钢框带倒角，内里凹一圈承压腔，四角黄铜铆钉，中间十字加强筋，筋心一枚压力表。

```bash
python kubejs/tools/gen_pneumatic_frame_tex.py            # 出图
python kubejs/tools/gen_pneumatic_frame_tex.py --dump     # 顺带打印 16×16 索引图
```

## 2. 谁吃它

八台机台，一台一只。配方 id 全部收在本包命名空间下，原配方按 id 删掉：

| 机台 | 原配方 | 改法 | 新配方 id |
| --- | --- | --- | --- |
| 空气压缩机 | 强化石砖 ×5 + 精密构件组 + 压力管 + 熔炉 | 右下角一块石砖换框架 | `kubejs:pneumatic/air_compressor` |
| 液体压缩机 | 压力管 ×2 + 小罐 + 皮革 ×2 + 空气压缩机 | 底下补一排铁板，框架居中 | `kubejs:pneumatic/liquid_compressor` |
| 精炼厂 | 强化石 ×5 + 小罐 ×2 + 精密构件组 | 右下角一块强化石换框架 | `kubejs:pneumatic/refinery` |
| 热气动加工机 | 强化石板 ×6 + 小罐 ×2 + 压力管 | 底中一格换框架 | `kubejs:pneumatic/thermopneumatic_processing_plant` |
| 流体混合器 | 小罐 ×3 + 强化砖墙 ×2 + 涡轮转子 + 压力管 | 底中压力管换框架 | `kubejs:pneumatic/fluid_mixer` |
| 蚀刻器 | 黑曜石 ×2 + 玻璃板 + 强化砖墙 ×2 + 小罐 + 强化砖台阶 ×3 | 底中一格换框架 | `kubejs:pneumatic/etching_tank` |
| 紫外线灯箱 | 红石灯 ×3 + 压缩铁 ×4 + 空电路板蓝图 + 压力管 | 中列三点重排，框架居中 | `kubejs:pneumatic/uv_light_box` |
| 压力室墙壁 | 强化砖 ×8（出 16 块） | 八块砖里嵌一只框架，仍出 16 块 | `kubejs:pneumatic/pressure_chamber_wall` |

压力室是这条线里最贵的一处：一只 3×3×3 的密闭腔要 26 面墙，等于两锅，也就是两只框架。
空间越小升压越快，前期就用 3×3×3，别拿大腔试压。

**改法只有一处**：形状里把原来的空心处或一块承压件换成框架，其余用料、数量、
朝向都不动。玩家背下来的摆法只多一格，不用重学。

基准取的是包里 `kubejsstudio/recipes.js` 那一版，不是模组原配方：空气压缩机已经
吃精密构件组，精炼厂已经吃精密构件组 + 小罐 ×2。照模组默认写会把 Studio 那轮改动
盖掉，等于偷偷降了这两台的料。

## 3. 谁不吃，为什么

- **管路件**：压力管、安全阀管道模块、各种管道模块、压力计——它们是管网的一部分，
  铺几十个的东西不能一只一只吃框架。
- **终端**：无人机、编程器、充能站、气动护甲与工具——它们长在机台上，不是机台本身。
- **升级件**：容量 / 速度 / 安全 / 范围升级——装在机台的升级槽里，本身不是骨架。

## 4. 任务落点

章节「高温气体」（`11bb336ec9b9533e`）新格 `7B20000000000120`，卡在
「第一批压缩铁」与「空气压缩机」之间：

```
压缩铁（57EE18783CC19EED）→ 气动机械框架（7B20000000000120）→ 空气压缩机（31204D143AE71F6C）
```

空气压缩机原来直接依赖压缩铁，现在只依赖框架——框架是这一章的第一道门槛。
格子文案在 `config/ftbquests/quests/lang/zh_cn.snbt`。

设计表 `tools/gen_pneumatic_quests.py` 的 `MAIN` / `TASKS` / `TEXT` 已一并补上这一格，
但章节文件当前是手工调过坐标与依赖的，**直接重跑生成器会把那些手工改动推平**。
要重排全章再跑，只改一两个格子就手改章节文件。

## 5. 校验

```bash
python kubejs/tools/check_js_rhino.py kubejs/server_scripts/pneumatic/machine_frame.js
RH=$(ls mods/*rhino*.jar | tail -1)
java -cp "$RH" kubejs/tools/kjs_parse/KjsRun.java kubejs/tools/stub_prelude.js \
     kubejs/server_scripts/pneumatic/machine_frame.js
python kubejs/tools/check_quests.py 11bb336ec9b9533e
python kubejs/tools/check_snbt.py config/ftbquests/quests/chapters/11bb336ec9b9533e.snbt \
     config/ftbquests/quests/lang/zh_cn.snbt
```

桩测试应当打出九条 id（框架本体 + 八台机台），每台机台前一行的 `REMOVE` 是它被顶掉的原配方，
`thrown=none`。

## 6. 进游戏验收

1. 方块注册在 `startup_scripts`，**先完全重启一次**，否则 `kubejs:pneumatic_machine_frame` 不存在。
2. 进游戏 `/reload`，看 `logs/kubejs/server.log` 里有没有 `[气动] 气动机械框架已接入`。
3. 工作台摆一只框架，确认四个角料位都吃得进去。
4. JEI 里点开空气压缩机，配方正中出现框架；再用同一套检查精炼厂与压力室墙壁（应仍出 16 块）。
5. 任务书「高温气体」第一格之后多一格框架，交一只即完成。

## 7. 还没接的

气动后期的**装配控制器与装配台**（`assembly_controller` / `assembly_drill` / `assembly_laser`）
还没吃框架，它们属于无人机之后那一段产线，等装配线那一章落地时再一起算。
液体压缩机与空气压缩机都吃框架，是为了不让玩家用「跳过压缩机、直接走液体压缩机」绕开门槛。
