// ============================================================
// 气动机械框架（Pneumatic Machine Frame）
// ------------------------------------------------------------
// 机壳套娃在气动这一档的位置：
//
//   蒸汽机壳（蒸汽时代那格）──工作台──▶ 气动机械框架 ──▶ 每一台气动机台
//
// 配方：铁板 ×4 + 压力管 ×2 + 压缩铁 ×2 围住一只蒸汽机壳。
// 蒸汽机壳是上一代的骨架，压缩铁是气动自己的入场券，压力管给出两个进气口，
// 铁板是外框——四样都在气动时代的材料盘里，不依赖电。
//
// 谁吃它（一台机台一只）：
//   空气压缩机 / 液体压缩机 / 精炼厂 / 热气动加工机 /
//   流体混合器 / 蚀刻器 / 紫外线灯箱 / 压力室墙壁（一次 16 块）
//
// 谁不吃：压力管、管道模块、安全阀、压力计这些管路件，以及无人机、
// 编程器、充能站这些终端。它们长在机台上，不是机台本身。
//
// 改这八条配方的规矩和 create 机壳链一样：先按 id 删原配方，再写本包的
// shaped。形状只动一处——把原来的空心处或一块承压件换成框架，其余用料、
// 数量与图案朝向都不动，玩家的摆放习惯才不会被打断。
//
// 基准不是模组原配方，是包里 kubejsstudio/recipes.js 已经改过的那一版：
// 空气压缩机吃精密构件组，精炼厂吃精密构件组 + 小罐 ×2。照模组默认写
// 会把 Studio 那一轮改动盖掉，等于偷偷降了这两台的料。
//
// 方块本体注册在 startup_scripts/custom_blocks.js，贴图由
// tools/gen_pneumatic_frame_tex.py 生成，口径见 docs/PNEUMATIC_MACHINE_FRAME.md。
// ============================================================

ServerEvents.recipes(event => {
    const FRAME = 'kubejs:pneumatic_machine_frame'
    const TUBE = 'pneumaticcraft:pressure_tube'
    const TANK = 'pneumaticcraft:small_tank'

    // ---- 1. 框架本体 ----
    event.shaped(FRAME, [
        'SPS',
        'ICI',
        'SPS'
    ], {
        S: '#c:plates/iron',
        P: TUBE,
        I: '#c:ingots/compressed_iron',
        C: 'kubejs:steam_casing'
    }).id('kubejs:crafting/pneumatic_machine_frame')

    // ---- 2. 空气压缩机：右下角一块石砖换框架 ----
    // 原（Studio 版）：强化石砖 ×5 + 精密构件组 + 压力管 + 熔炉。
    event.remove({ id: 'pneumaticcraft:air_compressor' })
    event.shaped('pneumaticcraft:air_compressor', [
        '###',
        '#AB',
        '#CX'
    ], {
        '#': '#pneumaticcraft:reinforced_stone_bricks',
        A: 'create:precision_mechanism',
        B: TUBE,
        C: 'minecraft:furnace',
        X: FRAME
    }).id('kubejs:pneumatic/air_compressor')

    // ---- 3. 液体压缩机：底下补一排铁板，框架居中 ----
    // 原：压力管 ×2 + 小罐 + 皮革 ×2 + 空气压缩机。
    event.remove({ id: 'pneumaticcraft:liquid_compressor' })
    event.shaped('pneumaticcraft:liquid_compressor', [
        'PBP',
        'LCL',
        'SXS'
    ], {
        P: TUBE,
        B: TANK,
        L: '#c:leathers',
        C: 'pneumaticcraft:air_compressor',
        S: '#c:plates/iron',
        X: FRAME
    }).id('kubejs:pneumatic/liquid_compressor')

    // ---- 4. 精炼厂：右下角一块强化石换框架 ----
    // 原（Studio 版）：强化石 ×5 + 小罐 ×2 + 精密构件组。
    event.remove({ id: 'pneumaticcraft:refinery' })
    event.shaped('pneumaticcraft:refinery', [
        '###',
        'ABA',
        '##X'
    ], {
        '#': 'pneumaticcraft:reinforced_stone',
        A: TANK,
        B: 'create:precision_mechanism',
        X: FRAME
    }).id('kubejs:pneumatic/refinery')

    // ---- 5. 热气动加工机：底中一格换框架 ----
    // 原：强化石板 ×6 + 小罐 ×2 + 压力管。
    event.remove({ id: 'pneumaticcraft:thermopneumatic_processing_plant' })
    event.shaped('pneumaticcraft:thermopneumatic_processing_plant', [
        'SSS',
        'TPT',
        'SXS'
    ], {
        S: 'pneumaticcraft:reinforced_stone_slab',
        T: TANK,
        P: TUBE,
        X: FRAME
    }).id('kubejs:pneumatic/thermopneumatic_processing_plant')

    // ---- 6. 流体混合器：底中那根压力管换框架 ----
    // 原：小罐 ×3 + 强化砖墙 ×2 + 涡轮转子 + 压力管。
    // 框架自己带着两根压力管，这里不再单独投一根。
    event.remove({ id: 'pneumaticcraft:fluid_mixer' })
    event.shaped('pneumaticcraft:fluid_mixer', [
        ' T ',
        'WRW',
        'TXT'
    ], {
        T: TANK,
        W: 'pneumaticcraft:reinforced_brick_wall',
        R: 'pneumaticcraft:turbine_rotor',
        X: FRAME
    }).id('kubejs:pneumatic/fluid_mixer')

    // ---- 7. 蚀刻器：底中一格换框架 ----
    // 原：黑曜石 ×2 + 玻璃板 + 强化砖墙 ×2 + 小罐 + 强化砖台阶 ×3。
    event.remove({ id: 'pneumaticcraft:etching_tank' })
    event.shaped('pneumaticcraft:etching_tank', [
        'OGO',
        'WTW',
        'SXS'
    ], {
        O: '#c:obsidians',
        G: '#c:glass_panes',
        W: 'pneumaticcraft:reinforced_brick_wall',
        T: TANK,
        S: 'pneumaticcraft:reinforced_brick_slab',
        X: FRAME
    }).id('kubejs:pneumatic/etching_tank')

    // ---- 8. 紫外线灯箱：中列三点重排，框架居中 ----
    // 原：红石灯 ×3 + 压缩铁 ×4 + 空电路板蓝图 + 压力管。
    event.remove({ id: 'pneumaticcraft:uv_light_box' })
    event.shaped('pneumaticcraft:uv_light_box', [
        'LLL',
        'BXT',
        'III'
    ], {
        L: 'minecraft:redstone_lamp',
        B: 'pneumaticcraft:pcb_blueprint',
        X: FRAME,
        T: TUBE,
        I: '#c:ingots/compressed_iron'
    }).id('kubejs:pneumatic/uv_light_box')

    // ---- 9. 压力室墙壁：八块强化砖里嵌一只框架，仍出 16 块 ----
    // 一只 3×3×3 的压力室要 26 面墙，等于两锅；压力室从此有了骨架成本。
    event.remove({ id: 'pneumaticcraft:pressure_chamber_wall' })
    event.shaped(Item.of('pneumaticcraft:pressure_chamber_wall', 16), [
        'III',
        'IXI',
        'III'
    ], {
        I: 'pneumaticcraft:reinforced_bricks',
        X: FRAME
    }).id('kubejs:pneumatic/pressure_chamber_wall')

    console.info('[气动] 气动机械框架已接入：八台机台的配方改吃框架，框架 = 蒸汽机壳 + 铁板 + 压力管 + 压缩铁')
})
