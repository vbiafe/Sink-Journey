// 温度门槛的行为桩 —— 配合 kubejs/tools/kjs_parse/KjsRun.java 用。
// ------------------------------------------------------------
// 把 MMCR / KubeJS 的事件对象换成最小可用的假对象，让 server_scripts 直接在 Rhino 里跑一遍：
// 会不会抛异常、注册了几条配方、heat(℃) 到底换算成了哪一档热源。不进游戏。
//
//   RH=$(ls mods/*rhino*.jar | tail -1)
//   java -cp "$RH" kubejs/tools/kjs_parse/KjsRun.java kubejs/tools/stub_prelude.js \
//        kubejs/server_scripts/industrial/reactors_v2.js
//
// 输出里除了配方 id，还有 `HEAT <配方> -> <等级>` 的换算结果。
// 写法与原因见 kubejs/docs/KJS_SCRIPT_RULES.md §3。

var __log = []

var console = {
    log: function () {},
    info: function () {},
    warn: function (m) { __log.push('WARN ' + m) },
    error: function (m) { __log.push('ERROR ' + m) }
}

function makeFn(o) {
    return function () { return o }
}

function chain(names) {
    var o = {}
    for (var i = 0; i < names.length; i++) o[names[i]] = makeFn(o)
    return o
}

var API = chain(['modifier', 'modifierDefinition', 'levelSlot', 'block', 'anyOf',
    'anyOfHeatPorts', 'anyOfEnergyInput', 'anyOfItemOutput', 'anyOfAirInput',
    'anyStressInput', 'air'])

var MMCR_EVENT = chain(['createMachine', 'createLevelType', 'createLevel', 'createStructure',
    'displayNameKey', 'register', 'type', 'priority', 'state', 'modifier', 'recipePool',
    'appearance', 'allowModifiers', 'allowParallelism', 'maxParallelAmount',
    'pattern', 'set', 'controller', 'build'])
MMCR_EVENT.getAPI = function () { return API }

var MMCREvents = {
    server: function (cb) { cb(MMCR_EVENT) },
    startup: function (cb) { cb(MMCR_EVENT) }
}

var StartupEvents = {
    registry: function (kind, cb) {
        cb(chain(['create', 'soundType', 'hardness', 'resistance', 'requiresTool', 'tag', 'texture', 'item']))
    }
}

var ServerEvents = {
    recipes: function (cb) {
        var recipes = {}
        recipes.custom = function (o) {
            return {
                id: function (i) {
                    __log.push(i)
                    if (!o || !o.requirements) return
                    for (var k = 0; k < o.requirements.length; k++) {
                        var r = o.requirements[k]
                        if (r && r.level_type === 'sinkjourney:heat_source') {
                            __log.push('HEAT ' + i + ' -> ' + r.level)
                        }
                    }
                }
            }
        }
        // 删配方：记一行，测试里能看出「先删后加」的顺序有没有写反
        recipes.remove = function (o) {
            __log.push('REMOVE ' + JSON.stringify(o))
        }
        recipes.shaped = function () { return { id: function (i) { __log.push(i) } } }
        recipes.shapeless = function () { return { id: function (i) { __log.push(i) } } }
        cb(recipes)
    }
}

var Item = {
    exists: function () { return true },
    of: function (id, count) { return { id: id, count: count } }
}
