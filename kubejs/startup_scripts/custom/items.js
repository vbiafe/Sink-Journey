// ============================================================
// 自定义物品注册
//   精密构件组 / 黄铜之心 / 未完成的黄铜之心
// 说明：材质留空，未指定 texture，补图时把 PNG 放到
//       kubejs/assets/kubejs/textures/item/ 下即可：
//         precision_component_group.png
//         brass_heart.png
//         incomplete_brass_heart.png
// ============================================================

StartupEvents.registry('item', event => {
    event.create('precision_component_group')
        .displayName('精密构件组')

    event.create('brass_heart')
        .displayName('黄铜之心')

    // 序列装配的中间产物
    event.create('incomplete_brass_heart')
        .displayName('未完成的黄铜之心')

    // 压缩铁的序列装配中间产物（铁板 → 注液液态经验 → 机械手压铁锭）
    event.create('incomplete_compressed_iron')
        .displayName('未完成的压缩铁')
    
    event.create('brass_gear')
        .displayName('黄铜齿轮')

    event.create('bronze_gear')
        .displayName('青铜齿轮')

    event.create('copper_boiler')
        .displayName('铜锅炉')

})