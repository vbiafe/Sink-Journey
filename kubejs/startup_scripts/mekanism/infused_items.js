// ============================================================
// 灌注红石 / 灌注赛特斯石英（物品注册，startup）
// ------------------------------------------------------------
// 两件「灌注」中间物，做通用机械第一段机器与 AE 主机的底料：
//   灌注红石        IU 充能红石居中，红石粉围一圈 → 8
//   灌注赛特斯石英  余烬的矮人燃油 1000 mB 泡八颗赛特斯石英
//
// 用在：MEK 冶金灌注机 / 富集仓 / 通电冶炼炉 / 粉碎机；
//       AE 福鲁伊克斯水晶 / 充能器 / 压印器 / ME 控制器 / 水晶催生仓。
// 配方：server_scripts/mekanism/infused_gates.js、server_scripts/ae2/ae2_core.js
// 设计说明：kubejs/docs/INFUSED_REDSTONE_QUARTZ.md
//
// 贴图：原版红石 / AE2 赛特斯石英打底、整张换色，
//       assets/kubejs/textures/item/infused_redstone.png、infused_certus_quartz.png
// （生成器 kubejs/tools/gen_infused_textures.py，模型同名 json 指到 kubejs:item/<同名>）。
// 改完本文件要**完全重启**（/reload 不重载 startup）。
// ============================================================

StartupEvents.registry('item', event => {
    event.create('infused_redstone')
        .displayName('灌注红石')

    event.create('infused_certus_quartz')
        .displayName('灌注赛特斯石英')
})
