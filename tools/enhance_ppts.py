#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
增强 16 份课件 PPT（面向专科大一/大二学生）：
1. 修复损坏幻灯片（逐字断行）与“1. 1.”编号重复问题
2. 每份 PPT 新增 4 页并插入正确位置：
   - 术语先导 · 黑话大白话表（技术点/知识点铺垫）
   - 本课重难点聚焦（重点/难点/突破方法）
   - 操作分步拆解 · 跟着敲（命令注解版，操作难点）
   - 常见报错急救表（卡住了怎么办）
可重复运行：每次都基于当前文件重建新增页（重复运行会追加，请勿重复运行；
如需重跑请先 git checkout 还原 pptx）。
"""
from pptx import Presentation
from pptx.util import Inches, Pt
import glob
import os
import re

BASE = '/Users/joelgong/PycharmProjects/studyings/plpp-dual-education-course/04-课件PPT'

# ---------------------------------------------------------------- 内容配置 ----
LESSONS = {
    'S01': dict(
        terms=[('微服务', '把一个大系统拆成多个小服务，各管一摊、独立启动，一个坏了不一定拖垮全部'),
               ('单体应用', '整个系统就是一个程序包，简单直接，但改一处要整体重新发布'),
               ('API/接口', '服务之间约定的“点菜窗口”：按规定地址发请求，按规定格式拿数据'),
               ('网关 Gateway', '系统的统一大门：外部请求先到网关，由它验证并转发给内部服务'),
               ('curl', '命令行里发 HTTP 请求的工具，相当于“命令版浏览器”'),
               ('NodePort', 'K8s 把某个服务端口暴露出来供调试的通道，如 iam 的 31826'),
               ('健康检查', '/actuator/health 接口，返回 {"status":"UP"} 表示这个服务活着'),
               ('git clone', '把整个项目代码仓库下载到本地，进项目实战的第一步')],
        zhong=['重点1：八个微服务各自“一句话职责”（iam认证/tenant租户/course课程/teaching教学/ai检索/agent智能体/ops运营/realtime+graphql网关）',
               '重点2：业务闭环“课程学习→行为事件→知识追踪KT→掌握度→个性化路径”，后面16周全部围绕它',
               '难点1：面对陌生系统无从下手——突破：背下“四层读图法”：入口层→服务层→数据层→事件层，按层逐个认领',
               '难点2：服务名、端口记不住——突破：先只记主链 iam(31826)→tenant(31965)→course(31429)，其余画图时查表'],
        steps=[('领仓', 'git clone <教师发的仓库地址> && cd personalized-learning-platform-plus', '地址由教师发放；clone 完成后 ls 应能看到 iam-service 等目录'),
               ('跑健康检查', 'curl http://10.167.2.175:31826/actuator/health', 'iam 服务；期望输出 {"status":"UP"}；对 31965/31429 重复并记录'),
               ('画服务地图', '白板/海报纸 + 四色笔', '按四层读图法画：入口(网关/NodePort)→服务(8个)→数据(TiDB等)→事件(Pulsar)'),
               ('交换检验', '与邻组交换地图', '专门找“漏画的连线”，标黄并要求对方答辩')],
        errors=[('curl: (7) Failed to connect', '网络不通或服务没启动', '先 ping 10.167.2.175；再问教师集群是否已启动；把失败截图存证也是证据'),
                ('git: command not found', '电脑没装 git', '用机房预装环境，或按教师给的离线包安装；Mac 可 xcode-select --install'),
                ('curl 长时间卡住无输出', '服务假死或网络丢包', '加超时参数：curl -m 5 ...，把“卡住”现象也记录进状态表'),
                ('clone 提示权限/认证失败', '不在授权名单或用了 ssh', '确认用教师发的 https 地址并登录授权账号')],
    ),
    'S02': dict(
        terms=[('需求', '用户要系统“做什么”。写清楚了、可检查的才算需求'),
               ('验收标准', '判断“到底做没做到”的可检查条款，写需求时就同步想好'),
               ('用户故事', '固定句式：作为<角色>我想<能力>以便<价值>'),
               ('Given/When/Then', '写验收标准的三段式：在…情况下 / 当…操作时 / 那么应…'),
               ('追溯矩阵', '需求→设计→代码→测试→证据的对照表，一行一条需求'),
               ('审计', '拿命令级证据核对“文档声称”是否属实，不轻信文字'),
               ('虚标', '文档说有、代码里没有——验收会上最致命的问题'),
               ('HSA 诚实自评', '自评按实情打分、禁止虚标的工程铁律')],
        zhong=['重点1：追溯链五环节“需求条目→设计文档→代码模块→测试用例→运行证据”，断了哪环都要能指出来',
               '重点2：Given/When/Then 三段式写法，验收标准必须“可执行、可判定”',
               '难点1：判定“已实现/虚标/低估”需要命令级证据，不能“目测”——突破：每条判定必须附命令+输出',
               '难点2：审计报告篇幅长读不进去——突破：只精读“3 高估 2 低估”相关段落，带着问题读'],
        steps=[('读审计报告', 'less docs/AUDIT_DOC_VS_CODE_2026-10-24.md', '全文精读；用荧光笔标出 3 高估、2 低估的证据行'),
               ('复核一条声称', '按报告给出的命令执行并保存输出', '如“outbox 4/4”：执行四库查询命令，输出截图'),
               ('写用户故事', '模板：作为<学生>我想<查看知识图谱>以便<规划学习>', '附 GWT 验收标准，并引用真实端点 /knowledge/graph'),
               ('产出对账表', '表格 5 行：声称/实际/证据/判定', '证据列必须写命令，不接受“我看过了”')],
        errors=[('找不到审计文档', '路径不对', 'ls docs/ | grep AUDIT 确认文件名；文档在项目 docs/ 目录下'),
                ('复核命令提示无权限', '租户/账号不对', '使用教师发放的教学租户账号；记录报错原文'),
                ('GWT 写成口水话', '没套三段式模板', '强制三行：Given 一行、When 一行、Then 一行，Then 里必须有可判定的数字或状态'),
                ('对账表判定全是“已实现”', '证据不足不敢判', '回顾课堂案例：敢于判“虚标”并附反证命令才是合格审计')],
    ),
    'S03': dict(
        terms=[('HTTP 状态码', '200=成功；401=没登录；403=登录了但被拒绝（本课主角）'),
               ('请求头 Header', '请求随身携带的“卡片”，键值对形式，如 X-Gateway-Verified: 1'),
               ('JWT', '登录成功后发的令牌，三段式 header.payload.signature'),
               ('零信任', '不默认相信任何来路，每一跳都要验证身份'),
               ('Filter 过滤器', '服务内部请求进来时的“第一道安检门”，HeaderAuthFilter 就是它'),
               ('X-Gateway-Verified', '网关验完身份后注入的“我已验过”标记头，上游服务只认它'),
               ('网关 nginx-gateway', '统一入口：路由、鉴权、限流、注入身份头都在这里发生')],
        zhong=['重点1：信任链机制——上游服务不解析 JWT，只信网关注入的 X-User-* / X-Gateway-Verified 头',
               '重点2：“403=安全设计 vs 403=故障”的判据：看请求走的是哪条路径、带了什么头',
               '难点1：为什么“只信头不信人”——突破：类比前台刷卡，理解“验证动作集中在网关做一次”',
               '难点2：设计反向测试（带头但低角色）——突破：认证过了≠授权过了，角色仍是 403 才证明授权在工作'],
        steps=[('复现 403', 'curl -i http://10.167.2.175:31965/... （tenant 接口，不带任何头）', '期望 403；-i 参数显示响应头，一并截图'),
               ('带头对比', 'curl -i -H "X-Gateway-Verified: 1" -H "X-User-Roles: ROLE_SUPER_ADMIN" http://...31965/...', '期望 200；注意头名大小写与冒号后空格'),
               ('写实验报告', '记录两组请求/响应', '结论必须包含：403=安全设计；并注明“走了哪条路径”'),
               ('反向测试', '带头但 X-User-Roles: ROLE_STUDENT', '期望仍 403——证明授权层独立生效')],
        errors=[('带头仍然 403', '头名拼写错/角色值错/路径不对', '逐字符核对 X-Gateway-Verified 与 ROLE_SUPER_ADMIN；先用网关路径对照'),
                ('返回 200 但数据为空', '接口本身没有数据', '这不是故障；先 POST 创建一条再 GET'),
                ('curl -H 多个头写错格式', '引号/换行问题', '每个 -H 单独一个；整行写不下用 \\ 续行；注意中文引号要换成英文引号'),
                ('分不清 401 和 403', '概念混淆', '401=没证明你是谁；403=知道你是谁但你不配——本课 403 属于后者')],
    ),
    'S04': dict(
        terms=[('公共包 platform-common', '多个服务共用的代码包：事件发布、鉴权过滤器、通用 DTO 等'),
               ('jar 包', 'Java 的打包文件，可理解为一个“代码压缩包”'),
               ('vendored', '把依赖文件复制一份放进服务目录里的做法——本课事故的根源'),
               ('md5 指纹', '文件的“身份证”：内容变一个字节，指纹就完全不同'),
               ('构建 build', '把源代码变成可运行产物的过程（docker build / mvn package）'),
               ('契约', '服务间约定的接口与字段。改公共包签名=改契约，必须全量同步'),
               ('CrashLoop', '容器反复崩溃重启的 K8s 状态——vendored 事故的表象')],
        zhong=['重点1：工程铁律①——≥2 个服务共用的能力必须下沉 platform-common，禁止复制粘贴',
               '重点2：公共包更新流程“五份同步+构建验证”，缺一不可',
               '难点1：为什么改根目录的包没用——突破：看构建脚本路径指向的是服务目录里 vendored 的那份',
               '难点2：如何证明“运行的就是新包”——突破：解包镜像对比关键 class 文件的 md5 指纹（BVV）'],
        steps=[('盘点指纹', 'find . -path "*/.mvn/platform-common.jar" -exec md5 {} \\;', '列出五份指纹表；预期五份各不相同（事故现场）'),
               ('同步覆盖', '用最新构建产物覆盖五份 vendored jar', '教师演示第一份，学生跟做剩余四份；再跑一次 md5 应五份一致'),
               ('构建验证', 'docker build -t test/iam:check ./iam-service', '构建成功后解包镜像，校验关键 class 存在且指纹为新'),
               ('复盘卡', '事故库四栏：现象/根因/修复/预防', '现象=四服务 CrashLoop；根因=旧 vendored；修复=五份同步；预防=指纹校验入 CI')],
        errors=[('五份指纹不一致', '同步时漏了某个服务目录', '用 find 再列一次；逐个覆盖；把清单贴在组内'),
                ('docker build 报“找不到符号”', '公共包还是旧版本', '确认覆盖的是最新 jar；删除 docker 缓存后重试（--no-cache）'),
                ('改了代码行为没变', '忘记重新构建镜像或重启容器', '改包后必须 build→推镜像→rollout restart，三步缺一不可'),
                ('find 命令没输出', '路径模式不对', '先 find . -name "platform-common.jar" 确认文件存在再收紧条件')],
    ),
    'S05': dict(
        terms=[('认证 vs 授权', '认证=你是谁（iam 签发 JWT）；授权=你能干什么（角色+网关校验）'),
               ('JWT 三段', 'header.payload.signature；中段 payload 就是 claims（信息本体）'),
               ('claims', '令牌里写的内容：sub=用户UUID、roles=角色数组、tenant_id=租户UUID'),
               ('Bearer', '令牌的标准携带方式：请求头 Authorization: Bearer <token>'),
               ('租户 tenant', '同一套系统里互相隔离的“门店”，用请求头 X-Tenant-Id 标识'),
               ('@PreAuthorize', 'Spring 的角色校验注解，写在接口方法上，角色不够直接 403'),
               ('base64 解码', 'payload 是 base64 编码的，解码后就是明文 JSON——本课要亲手做')],
        zhong=['重点1：完整身份链“登录拿 JWT→网关验签→注入头→服务 Filter 校验”，要能画出来',
               '重点2：越权用例三分支：同租户低角色 / 跨租户同角色 / 无 token',
               '难点1：base64 手工解 payload——突破：echo <中段> | base64 -d；注意去掉首尾引号',
               '难点2：区分三种失败（401/403/跨租户空数据）——突破：401 查 token、403 查角色、空数据查租户头'],
        steps=[('登录', 'curl -X POST http://...31826/api/v1/auth/login -H "X-Tenant-Id: <租户ID>" -d \'{"username":"admin","password":"Admin@12345"}\'', '响应里的 token 复制保存；密码是教学环境默认值'),
               ('解码 payload', 'echo "<token第2段>" | base64 -d', '抄下 sub / roles / tenant_id 三个值写进实验记录'),
               ('业务调用', '带 Authorization: Bearer <token> 调 course 课程列表（31429）', '期望 200；把三条请求头列全截图'),
               ('越权三分支', '换租户头 / 去掉 token / 换 ROLE_STUDENT', '三种都应被拒绝；记录“预期 vs 实际”两列')],
        errors=[('401 Unauthorized', 'token 缺失、拼错或过期', '重新登录取新 token；检查 Bearer 后有一个空格'),
                ('403 Forbidden', '角色不够或租户头缺失', '核对三个头都在：Authorization、X-Tenant-Id、（网关路径时的注入头）'),
                ('base64 解出乱码', '取错段或编码问题', 'JWT 用 base64url；取中间段（两个点之间）；Mac 直接 base64 -d 即可'),
                ('跨租户调用返回空列表', '这恰恰是隔离生效', '记录为“越权被阻断”的证据，而不是 bug')],
    ),
    'S06': dict(
        terms=[('分布式数据库', '数据拆开放在多台机器上，像连锁仓库；容量和性能可以横向加机器'),
               ('MySQL 协议', 'TiDB 兼容 MySQL 的“说话方式”，所以 mysql 客户端可以直接连'),
               ('HTAP', '一套系统同时干两种活：事务（OLTP）和分析（AP）'),
               ('TiDB Server', '无状态 SQL 层：负责接收 SQL、优化，不存数据'),
               ('TiKV', '行存 KV 存储：数据真正待的地方'),
               ('PD', '调度中心：管数据放哪、给全局时间戳（TSO）'),
               ('psycopg2', 'Python 连 PostgreSQL 协议的库——连 CRDB（30257）用它'),
               ('COUNT(*)', '统计行数的 SQL，大表上会慢，本课限定只查 10 张核心表')],
        zhong=['重点1：三组件分工——SQL入口(TiDB Server)/存储(TiKV)/调度(PD)，配“图书馆总馆-书库-调度中心”类比',
               '重点2：五库规模感——knowledge_points 4570万行、resources 3828万、discussions 1198万',
               '难点1：大表 COUNT(*) 超时——突破：只查教师指定的 10 张核心表；或直接采用教师提供的基准数据并核对',
               '难点2：TiDB(MySQL协议 30210) 与 CRDB(PG协议 30257) 接入差异——突破：分别用 mysql 客户端和 psycopg2 各连一次，记录差异'],
        steps=[('连库', 'mysql -h 10.167.2.175 -P 30210 -u root -p', '输入教师发的密码；SHOW DATABASES 应看到五个库'),
               ('盘点行数', '对指定核心表执行 SELECT COUNT(*) FROM <表>;', '每表记录一行：库名/表名/行数/耗时；控制在一屏内'),
               ('规模感卡', '把最大三张表行数写成直观换算', '4570 万≈约 0.7 个浙江省人口（浙江约 6570 万）；切勿写成“每中国人均一张”（14 亿人，那是约 1/30 人均）'),
               ('双协议对比', 'python: psycopg2 连 30257，查 pg_catalog', '对比同库表结构差异；至少说出 1 条差异对同步代码的影响')],
        errors=[('连不上 30210', 'IP/端口/密码错，或不在校园网', '先 telnet 10.167.2.175 30210 测通断；再核密码'),
                ('COUNT(*) 长时间不出结果', '表太大（几千万行）', '按教师清单只查核心小表；大表用提供的基准行数并标注“引用基准”'),
                ('ModuleNotFoundError: pymysql', 'Python 缺库', 'pip install pymysql psycopg2-binary；机房机器用教师预置环境'),
                ('CRDB 端口连出 MySQL 报错', '协议用错', '30257 是 PG 协议，必须用 psycopg2/psql，不能用 mysql 客户端')],
    ),
    'S07': dict(
        terms=[('全量 vs 增量', '全量=每次搬整个库；增量=只搬“上次之后变化的”，省 90% 流量'),
               ('水位 watermark', '上次同步到的位置（updated_at），存在 _sync_meta 表里'),
               ('幂等', '同一件事跑多次结果一样——靠 upsert 保证，重复跑不产生脏数据'),
               ('upsert', '存在就更新、不存在就插入：ON CONFLICT DO UPDATE'),
               ('退避重试', '失败后等一小段再试，越等越久（指数退避），最多 8 次'),
               ('SerializationFailure', 'CRDB 可串行化隔离下的并发冲突报错，重试即可'),
               ('UndefinedTable', '“表不存在”报错——本课事故的表象'),
               ('冒烟测试 vs 全路径', '只测一小段 vs 完整跑 main 路径；冒烟绿≠全路径绿')],
        zhong=['重点1：水位增量三件套“读水位→搬增量→写水位”，以及幂等 upsert 的意义',
               '重点2：事故三连环（批量慢/序列化冲突/跨库查水位）的根因链，能逐个讲清',
               '难点1：理解“单批冒烟为何测不出”——突破：冒烟没走到 get_wm 查询，必须跑全 main 路径',
               '难点2：破坏实验的安全进行——突破：改前 git status 确认干净，改后立即 git diff 检查并还原'],
        steps=[('读脚本', '定位 scripts/sync_tidb_to_crdb.py 中 get_wm / set_wm / sync_table', '画出 get_wm 的调用链，标出“用哪个连接查哪个库”'),
               ('破坏实验', '临时把 defaultdb. 前缀去掉→跑 main→复现 UndefinedTable→还原', '复现后必须还原：git diff 检查，确认工作区干净'),
               ('真跑增量', 'python scripts/sync_tidb_to_crdb.py --tables iam_db.users', '记录“0 行增量/耗时”；再跑一次结果应相同（幂等）'),
               ('对账', 'TiDB 与 CRDB 各执行 COUNT(*)，产出对账表', '附两侧查询输出截图；不一致先查水位时间')],
        errors=[('SerializationFailure 频繁', 'CRDB 串行化冲突', '属预期行为，脚本自带 8 次指数退避；看到重试成功日志即可，不要手工反复跑'),
                ('UndefinedTable: _sync_meta', '连接库与水位表库不一致（正是本课事故）', '确认水位固定读写 defaultdb._sync_meta；这正是要修复的断言点'),
                ('破坏实验后忘了还原', '改完代码没恢复', 'git diff 必查；还原后 git status 应为 clean，并截图'),
                ('对账行数对不上', '同步时刻与统计时刻之间有新写入', '记录统计时间点；先跑一次增量再对账')],
    ),
    'S08': dict(
        terms=[('知识图谱', '点=概念/企业/岗位，边=它们的关系，像地铁线路图'),
               ('Space 图空间', 'Nebula 里互相独立的一张“图”，操作前必须先 USE space'),
               ('Tag / Edge', 'Tag=点的类型（如 knowledge_point）；Edge=边的类型且有方向（如 prerequisite）'),
               ('nGQL', 'Nebula 的查询语言（类 SQL 风格），如 MATCH ... RETURN ...'),
               ('SUBMIT JOB STATS', '灌数后执行的统计作业；完成后 SHOW STATS 才有数字'),
               ('host 失联', '存储节点掉线→数据分区不可用→查询超时——运维第一课'),
               ('vid FIXED_STRING(64)', '点 ID 用最长 64 字符的字符串（如知识点名称/编号）')],
        zhong=['重点1：Space→Tag→Edge 三级模型；kg33618 的规模（3 点 4 边：271 知识点/14 产业/50 岗位）',
               '重点2：灌数四步“建会话→灌 schema→灌 seed→STATS 验证”，fail 必须=0',
               '难点1：MATCH 超时怎么排查——突破：先 SHOW HOSTS 看存储节点是否失联，再谈别的',
               '难点2：console -f 脚本不认 -- 注释、python 执行器要逐条 USE——突破：记住“坑清单”，见报错急救表'],
        steps=[('建会话', 'kg-loader pod 内 python 执行器连 graphd:9669', '教师提供执行器脚本；连上后先 USE kg33618'),
               ('灌 schema', '执行 schema.ngql（USE 前缀修复版）', '逐条执行，统计 fail 数；目标 fail=0'),
               ('灌 seed', '执行 seed_33618.ngql', '同上；fail>0 时先查是否 -- 注释行导致'),
               ('验证', 'SUBMIT JOB STATS → 等 job 完成 → SHOW STATS → MATCH 查“CAN总线报文解析”', 'STATS 应为 335/590；MATCH 能查到即通过')],
        errors=[('MATCH 长时间超时', '存储 host 失联，分区不可用', 'SHOW HOSTS 查状态；失联时按教师演示 DROP SPACE+DROP HOSTS 后重建重灌'),
                ('灌数 fail>0', '脚本含 -- 注释（console -f 不认）或没先 USE', '删注释行；确认每条语句带 USE kg33618 前缀（python 执行器）'),
                ('SHOW STATS 全是 0', 'STATS 作业还没跑完', 'SUBMIT JOB STATS 后等几秒再查；可用 SHOW JOBS 看进度'),
                ('INSERT 报 vid 超长', '点 ID 超过 64 字符', '检查 vid 定义 FIXED_STRING(64)；超长 ID 先做截断/映射')],
    ),
    'S09': dict(
        terms=[('向量/embedding', '把文字变成一串数字；意思越近，数字距离越近'),
               ('余弦相似度', '衡量两个向量方向是否接近，1=同向，0=无关'),
               ('召回 retrieval', '第一步“宽泛捞”：从库里快速捞回 topK 条候选，求全不求精'),
               ('重排 rerank', '第二步“精选”：用更重的模型给候选重新打分排序，求准'),
               ('topK', '一次捞回的候选条数（如 50），越大越全但越慢'),
               ('Recall / MRR / nDCG', '该找到的找到了吗 / 正确答案排多前 / 整体排序质量——三指标'),
               ('降级', '重排服务挂了就退回纯召回结果——宁可用次优结果，不可白屏')],
        zhong=['重点1：两段式“召回→重排”流程图；降级链：reranker 挂→退回纯召回',
               '重点2：三指标基线 Recall 1.0 / MRR 0.933 / nDCG 0.951（45 条在线标注集）',
               '难点1：检索不准该怪谁——突破：看正确答案在不在 topK 候选里：不在=召回弱；在但排后=重排弱',
               '难点2：读懂评测数字——突破：先只盯 Recall，再逐步理解 MRR/nDCG 的排序含义'],
        steps=[('体验检索', 'POST vector-reranker /internal/search，body {"query":"RSA 教学案例"}', '观察返回条数与排序；保存原始 JSON'),
               ('跑评测', '执行 /internal/eval', '记录三指标并与基线对比；任何偏差先确认评测集没被改'),
               ('诊断实验', '换 3 个偏题 query 再跑', '观察指标波动方向，判断问题在召回段还是重排段'),
               ('写报告', '1 页《检索质量报告》', '结构：指标表→诊断结论→1 条改进建议（如调 topK/加同义词）')],
        errors=[('指标明显低于基线', '评测集被改动或服务版本不对', 'git status 确认评测集未改；确认 reranker 镜像版本与基线一致'),
                ('/internal/search 连不通', 'vector-reranker pod 异常', '查 pod 状态与重启次数；截图报教师'),
                ('topK 里根本没有正确答案', '召回段问题', '方向：加大 topK、检查灌库数据是否缺失（360 知识点）'),
                ('答案在候选但排很后', '重排段问题', '方向：检查 reranker 模型加载是否正常；记录 case 进报告')],
    ),
    'S10': dict(
        terms=[('LLM', '大语言模型；本平台用 ollama 跑的 qwen2.5:14b（14B 参数本地模型）'),
               ('推理服务 ollama', '让模型真正跑起来的服务，模型加载首次较慢属正常'),
               ('LLM 网关 litellm', '统一多家模型的“旅行社”：你只说要去哪，它帮你选航班'),
               ('fallback', '主模型挂了备用模型顶上（config.build_llm(with_fallbacks)）'),
               ('ConfigMap', 'K8s 存配置的对象：改 LLM_BASE_URL 等不用改代码，但改完要重启 pod'),
               ('L1/L2/L3 缓存', '精确缓存/语义缓存/知识图谱三层，命中可省 40%+ 成本'),
               ('绕行决策', '基座故障先绕开保业务，问题诚实挂账——工程里的真实取舍')],
        zhong=['重点1：服务链“应用(agent/ai)→网关(litellm)→推理(ollama)”及 LLM_* 三键配置',
               '重点2：LLM 也是外部依赖，同样要超时/重试/降级/缓存',
               '难点1：绕行 vs 硬修的判断——突破：两问“爆炸半径多大？主链依赖它吗？”主链不依赖→先绕行+挂账',
               '难点2：切通道不生效——突破：ConfigMap 改完必须 rollout restart agent，配置是启动时注入的'],
        steps=[('看配置', '读 configmap-secret.yaml 中 LLM_BASE_URL / LLM_MODEL / LLM_API_KEY', '画出当前通道图：agent→litellm→ollama'),
               ('切通道', '（教学租户）把 LLM_BASE_URL 改指向 ollama-worker', 'kubectl 编辑 configmap；只改教学租户，勿动生产配置'),
               ('重启生效', 'kubectl rollout restart deploy/agent -n qianrenqianmian', '等 pod Ready 后再测；看启动日志确认注入的新值'),
               ('跑对话+复盘', '经 agent 助手发起一次问答；填 litellm 事故卡', '确认响应内容与模型名；事故卡四栏：现象/根因/决策/挂账方案')],
        errors=[('改了 ConfigMap 没生效', '没重启 pod', 'rollout restart 后再看环境变量；kubectl exec env | grep LLM'),
                ('对话首次超时', 'ollama 首次加载 14b 模型较慢', '预热一次再测；超时参数给足；记录首次/二次耗时对比'),
                ('对话报 401/403', '租户权限不对', '确认使用教学租户身份；不要用管理员租户乱试'),
                ('litellm 仍 CrashLoop', '基座问题尚未修复（挂账中）', '这是预期现状；业务走 ollama 直连；把挂账方案写进事故卡')],
    ),
    'S11': dict(
        terms=[('消息队列/Pulsar', '服务之间的“传送带”：发送方和接收方不用同时在线'),
               ('topic', '传送带的名字，按主题分类，如 platform/edu 主题族'),
               ('生产者 producer', '往传送带上放货的一方（agent 的 behavior.py）'),
               ('消费者/订阅', '在传送带另一头取货的一方（teaching 的 LearningBehaviorListener）'),
               ('fail-soft', '失败软着陆：发事件失败只记日志+降级，绝不打断学生学习主流程'),
               ('fire-and-forget', '发完就不管：丢了也不知道，是与 fail-soft 对照的反面教材'),
               ('逐跳排查法', '链路断了一跳一跳查：agent→Pulsar→teaching→KT，每跳记录“预期/实际/判定”')],
        zhong=['重点1：端到端事件链四段“agent 发→Pulsar 传→teaching 收→KT 计数”，l1EventCount 应 +1',
               '重点2：fail-soft 的设计理由：学习体验优先，事件链路可观测可补',
               '难点1：链路断了不知道断在哪——突破：严格按四段逐跳排查，每跳先看日志再下结论',
               '难点2：fail-soft 与 fire-and-forget 的区别——突破：fail-soft 有日志有降级有追踪，fire-and-forget 三无'],
        steps=[('读生产者', 'agent behavior.py：定位 topic 名与 fail-soft 分支', '把 topic 名抄进实验记录（注意主题族前缀）'),
               ('发事件', '触发一次学习行为（或按教师给的手工发布脚本）', '记录发布时间点，方便对日志'),
               ('验证下游', '查 KT l1EventCount 前后对比（应 +1）', '前后各截图一次；基线参考值 l1=2'),
               ('排查演练', '教师注入断点（改 topic 名）→ 小组逐跳定位', '按逐跳排查表填写：每跳“预期/实际/判定”，找到断点并复原')],
        errors=[('l1 计数不变', '链路某段断了', '逐跳查：① agent 日志有无 publish 失败 ② Pulsar topic 是否存在 ③ teaching 监听日志 ④ KT 接口'),
                ('topic 不存在报错', 'topic 名拼写错/租户主题族不对', '对照 behavior.py 里的常量；注意 platform/edu 前缀'),
                ('出现重复事件', '重试导致重复投递', '属设计内（at-least-once）；观察消费端是否幂等去重'),
                ('fail-soft 把失败“吞了”以为没发', '没看降级日志', 'fail-soft 不抛异常但有 WARN 日志——排查时先 grep 日志再下结论')],
    ),
    'S12': dict(
        terms=[('知识追踪 KT', '根据答题/学习行为序列，估计“每个知识点学会了吗”'),
               ('P(掌握)', '0~1 的掌握概率，不是百分制分数；越高代表越可能掌握'),
               ('BKT 四参数', 'P_init 本来会吗 / P_trans 学一次会吗 / P_guess 不会蒙对吗 / P_slip 会了手滑吗'),
               ('贝叶斯更新', '新证据（对/错）来了就修正概率——答对不一定加分，答错也不一定清零'),
               ('掌握度接口', 'GET /kt/mastery?studentId=...&courseId=... 返回各知识点 P(掌握)'),
               ('数据源依赖', 'KT 吃的是 S11 的行为事件流——没有事件流，KT 就“没饭吃”')],
        zhong=['重点1：BKT 四参数的生活化直觉（四问），这是“千人千面”个性的来源',
               '重点2：数据流依赖链“行为事件→KT 更新→掌握度→路径推荐”，要能画出并标出单点',
               '难点1：为什么答错也会让概率变化——突破：贝叶斯修正的是“信念”，错的证据也有信息量',
               '难点2：掌握度“不对劲”先查上游——突破：先看事件数变没变，再看模型；不要一上来怀疑算法'],
        steps=[('查掌握度', 'GET /kt/mastery?studentId=<你的ID>&courseId=<课程ID>', '记录返回 JSON 结构：知识点ID/P值/更新时间'),
               ('造证据', '触发 2 次学习行为（接 S11 的链路）', '再看 mastery 与 l1EventCount 的变化并记录'),
               ('画参数卡', '四参数各配一个生活例子', '如 P_guess=选择题瞎蒙也能对的概率（四选一≈0.25）'),
               ('画依赖链', '画出掌握度的上游依赖，标出单点', '至少包含：行为采集→Pulsar→teaching→KT→mastery；单点=Pulsar')],
        errors=[('接口 404', '参数名拼写错或路径不对', '对照课件：/kt/mastery?studentId=...&courseId=...；注意大小写驼峰'),
                ('掌握度一直不动', '上游事件流断了', '按 S11 逐跳排查法先查事件；KT 本身多半无辜'),
                ('觉得 P 值“算错了”', '把概率当正确率理解', 'P(掌握)是模型信念；用四参数直觉卡解释观察到的变化'),
                ('mastery 返回空数组', '该学生该课程无任何事件', '先造 2 次行为再查；空也是有效证据')],
    ),
    'S13': dict(
        terms=[('状态机', '对象只有几种状态、按固定规则流转（如 IN_PROGRESS→COMPLETED）'),
               ('SRS 间隔重复', '记住了就把下次复习间隔拉长——背单词 App 的核心算法'),
               ('SM-2', '间隔重复经典算法：按回忆质量评分，调整 EF 因子与间隔天数'),
               ('读-改-写', '先读旧间隔→计算新间隔→写回数据库；三步可能被并发打断'),
               ('并发', '同一时刻多个请求同时操作同一行数据'),
               ('lost update', '两人同时改，后保存的把先保存的盖掉——数据悄悄丢了'),
               ('乐观锁 OCC', '给行加 version 号：更新时校验版本，版本不对就重读重算重试'),
               ('409 Conflict', '重试次数用完仍冲突时返回的状态码——告诉客户端“稍后再试”')],
        zhong=['重点1：SM-2“质量评分→EF→间隔”的调整逻辑与学习路径状态机',
               '重点2：OCC 四要点：version 列 / 0 行受影响=冲突 / 指数退避重试 / 基线读走主库强读',
               '难点1：亲手复现 lost update——突破：双线程同时打同一 (user,word)，循环多次并统计丢失次数',
               '难点2：修复后如何证明有效——突破：同样并发压一轮，丢失=0 才算修复；对比数据就是证据'],
        steps=[('复现丢失', '双线程并发调用同 (user,word) 复习接口 N 次', '统计“间隔被覆盖”次数；记录修复前基线'),
               ('读修复代码', 'teaching SRS 的 version 实现逐行讲解', '定位 UPDATE ... WHERE id=? AND version=? 语句与重试循环'),
               ('验证修复', '同样并发再跑一轮', '丢失次数应为 0；注意偶发重试日志属正常'),
               ('写用例', '“冲突→重试→成功”测试用例（组内 PR）', '断言三点：不丢数据/有重试日志/最终一致')],
        errors=[('复现不出丢失', '并发度/次数不够，或机器太快', '加大循环与线程数；在“读与写之间”人为加 50ms 延迟放大窗口'),
                ('重试一直失败', '基线读走了 follower 旧值', '检查读是否走主库强读——这正是四要点之一'),
                ('用例时好时坏', '线程汇合点不受控', '用栅栏/CountDownLatch 让两线程同时开跑；固定随机种子'),
                ('误改 version 导致更新全失败', '把 version 当业务字段改了', 'version 只由框架维护；测试后 git checkout 还原')],
    ),
    'S14': dict(
        terms=[('fire-and-forget', '发完就不管——队列满时静默丢，事故根源（真实返工事故）'),
               ('Transactional Outbox', '发件箱模式：业务数据和“待发事件”在同一个事务里落库'),
               ('relay', '扫 outbox 表并投递到 Pulsar 的“搬运工”（OutboxEventRelay）'),
               ('幂等消费', '同一消息处理多次效果一样：靠 message_id 生产/消费两端去重'),
               ('at-least-once', '至少送达一次（可能重复）；配幂等消费≈业务上的“不丢不重”'),
               ('死信/毒丸', '反复失败的消息隔离进死信队列，禁止无限重试堵死正常队列'),
               ('delivered', 'outbox 行投递成功后的状态——本课闭环验证的目标')],
        zhong=['重点1：Outbox 四要素：同事务落库 / relay 扫表重投 / message_id 幂等 / 失败退避→死信',
               '重点2：“直发 vs outbox”在故障场景的差异（队列满/relay挂/消费者崩 三场景必覆盖）',
               '难点1：验证 delivered 闭环——突破：触发一次业务写（创建规则），盯 status 从 pending→delivered',
               '难点2：毒丸消息怎么处理——突破：隔离+告警+人工介入，绝不让一条坏消息堵死整条队列'],
        steps=[('查表', 'SELECT * FROM tenant_db.event_outbox ORDER BY created_at DESC LIMIT 10;', '观察 status 与重试次数列；四库各有 event_outbox'),
               ('验证闭环', '触发一次业务写（创建学分规则）', '再查 outbox：新行出现→变 delivered；前后截图'),
               ('填对比表', '“直发 vs outbox”5 个故障场景', '必含：队列满/relay 挂/消费者崩/网络闪断/消息格式错'),
               ('设计毒丸路径', '给一条必失败的消息设计处理方案', '重试 N 次→进死信→告警→人工修复后重放')],
        errors=[('outbox 行一直 pending', 'relay 没跑或挂了', '查 relay 日志与 pod 状态；确认 OutboxEventRelay 自动装配生效'),
                ('下游收到重复消息', 'at-least-once 的正常现象', '验证消费端 message_id 去重是否生效；重复≠事故，未去重才是'),
                ('找不到 event_outbox 表', '库名不对', '四库（tenant/teaching/course/iam）各有；注意前缀库名'),
                ('delivered 但下游没效果', '消费端处理失败已进死信', '查死信队列与消费日志；毒丸路径本课就是要设计它')],
    ),
    'S15': dict(
        terms=[('限流/令牌桶', '按“发牌速度”控制进入的请求量，超额直接快速拒绝'),
               ('熔断', '错误率超阈值就“跳闸”：一段时间内直接快速失败，保护下游不被拖死'),
               ('降级', '出事时返回缓存/默认值/精简结果——宁可功能少，不可系统崩'),
               ('超时分级', '本地/RPC/DB/LLM 各设不同上限，层层小于上游剩余时间'),
               ('重试退避+jitter', '只重试“可重试错误”，间隔指数增长加随机抖动，防止同时重试雪崩'),
               ('舱壁隔离', '不同依赖用不同资源池，一个池满不拖垮其他'),
               ('可观测', '/metrics 暴露指标→Prometheus 抓取；配而未接=0 数据盲区（真实教训）'),
               ('UIM 纪律', '日志是症状不是根因：先探针正向验证，再下结论；改后必须前后对照')],
        zhong=['重点1：韧性六件套各自适用场景，能为一句话需求选型“该上限流还是先熔断”',
               '重点2：UIM 纪律——Loki 误诊事故的教训：先探针验证再改代码',
               '难点1：故障注入观察降级——突破：教学租户内断 Redis（改端口），盯降级路径与恢复过程',
               '难点2：体检表找真实缺口——突破：逐服务核对“超时/重试/熔断/降级/scrape注解”五项，找到一处缺口就是成果'],
        steps=[('体检表', '逐服务填五项：超时/重试/熔断/降级/scrape', '填表时对照配置文件，不凭印象'),
               ('故障注入', '教学租户内断 Redis（如改端口）→观察→恢复', '记录降级行为与恢复时间；前后 /metrics 截图'),
               ('UIM 演练', '给定 3 条日志判定：该修/该查/噪声', '每条必须给探针方案（怎么正向验证）'),
               ('复盘', '注入前后关键指标对比', '错误率/延迟/熔断器状态三项为必选')],
        errors=[('注入后服务毫无反应', '该服务根本不依赖 Redis', '换一个真正依赖 Redis 的接口再注入；这也是体检表的收获'),
                ('/metrics 有端点但 Prometheus 没数据', 'scrape 注解缺失（真实 11 服务教训）', '检查 pod 注解 prometheus.io/scrape: "true" 与端口'),
                ('重试把系统压得更垮', '对不可重试错误也重试/无 jitter', '只重试超时/503 类；加抖动与上限；这正是六件套的意义'),
                ('按一条 warning 乱修改坏了', '违反 UIM', '回滚改动；先用探针验证功能，再定位根因')],
    ),
    'S16': dict(
        terms=[('K8s', '容器编排系统：管成百上千个容器的部署/重启/扩缩容'),
               ('滚动更新 rollout', '一个一个换新版本容器，服务不中断'),
               ('就绪探针 readiness', '确认容器“真的能干活”才放流量，防止把流量打到没启动完的实例'),
               ('压测', '模拟大量用户打接口，找出系统极限与拐点'),
               ('虚拟用户 VU', '同时在线的模拟用户数；阶梯加压 100→500→1000'),
               ('P95 延迟', '95% 的请求比这个值快——比平均值更能反映体验'),
               ('吞吐/错误率', '每秒处理请求数 / 失败请求占比——压测三指标之二'),
               ('K6 / Locust', '两个主流压测工具；本课用 K6 脚本跑阶梯加压')],
        zhong=['重点1：压测纪律——先声明目标接口与通过线，再开跑；报告必须附命令与原始输出',
               '重点2：答辩规则——每组 8 分钟白板讲授+3 分钟答辩，抽【析/评】题各 1，企业工程师主评',
               '难点1：解读压测曲线——突破：找“拐点”（加压但吞吐不涨、P95 陡增的那一档），拐点前的数字才是可信容量',
               '难点2：磁盘满事故链——突破：99%→DiskPressure→pod Pending→NodePort 拒连；处理=builder prune 34GB+重启 kubelet'],
        steps=[('部署演练', 'kubectl rollout restart deploy/<svc> -n qianrenqianmian', '观察滚动更新与就绪探针；kubectl rollout status 看进度'),
               ('压测执行', 'k6 run load-test.js（阶梯 100→500→1000 VU）', '先声明通过线再跑；每档记录 P95/错误率/吞吐'),
               ('出报告', '三指标+曲线图+一页结论', '结论必答：拐点在哪？哪个数字最可疑？如何复核？'),
               ('M4 验收+答辩', '里程碑交付物：报告+录屏+答辩', '答辩抽签【析/评】题各 1；企业工程师提问环节 3 分钟')],
        errors=[('pod 大量 Pending', '节点磁盘满（DiskPressure）', 'df -h 确认；builder prune 清 34GB+重启 kubelet（真实事故处置链）'),
                ('压测一开就全红', '起始 VU 太高', '从 50 VU 起步找基线，再逐档上；记录每档数据'),
                ('P95 超过通过线', '可能是数据/预热问题', '先预热跑一轮再正式测；仍超标则记录为真实瓶颈写入结论'),
                ('报告数字无法复现', '没附命令与原始输出', '压测纪律：报告必须附 k6 命令、脚本参数与原始输出文件')],
    ),
}

# 损坏幻灯片修复：title 关键词 -> 新正文
FIX_BODIES = {
    'T1 测验': 'K1–K5 记忆理解层 20 题（覆盖 S01–S07：服务地图/需求追溯/信任链/公共包/IAM/TiDB/数据同步）',
    'M3 评审会': '小组演示 AI 功能链（检索→图谱→掌握度→路径）；工程师维度评审：证据链完整性、异常处理、讲解清晰度',
    '答辩规则': '每组 8 分钟（白板讲授）+ 3 分钟答辩；抽【析/评】题各 1；企业工程师主评；评分对标考核方案细则',
}
NUM_FIX = re.compile(r'^(\d)\. \1\. (.*)$')


def find_layout(prs, name):
    for lay in prs.slide_layouts:
        if lay.name == name:
            return lay
    return prs.slide_layouts[1]


def slide_title(slide):
    try:
        if slide.shapes.title is not None:
            return slide.shapes.title.text or ''
    except Exception:
        pass
    return ''


def body_tf(slide):
    for ph in slide.placeholders:
        if ph.placeholder_format.idx != 0 and ph.has_text_frame:
            return ph.text_frame
    return None


def fix_existing(prs, log):
    for slide in prs.slides:
        title = slide_title(slide)
        # 1) 修复损坏正文
        for key, newtext in FIX_BODIES.items():
            if key in title:
                tf = body_tf(slide)
                if tf is not None:
                    tf.clear()
                    p = tf.paragraphs[0]
                    r = p.add_run(); r.text = newtext
                    r.font.size = Pt(18)
                    log.append(f'    修复损坏页正文: {title[:30]}')
                break
        # 2) 修复 "1. 1." 编号重复
        for shape in slide.shapes:
            if not shape.has_text_frame:
                continue
            for para in shape.text_frame.paragraphs:
                m = NUM_FIX.match(para.text.strip())
                if m and para.runs:
                    para.runs[0].text = f'{m.group(1)}. {m.group(2)}'
                    for r in para.runs[1:]:
                        r._r.getparent().remove(r._r)
                    log.append(f'    修复编号: {m.group(0)[:24]} -> {m.group(1)}. {m.group(2)[:18]}')


def add_terms_slide(prs, layout, data):
    s = prs.slides.add_slide(layout)
    s.shapes.title.text = '术语先导 · 本课“黑话”大白话表'
    rows = data['terms']
    tbl = s.shapes.add_table(len(rows) + 1, 2, Inches(0.4), Inches(1.3), Inches(8.9), Inches(4.9)).table
    tbl.cell(0, 0).text = '术语'
    tbl.cell(0, 1).text = '大白话解释（看懂再动手）'
    for i, (t, e) in enumerate(rows, 1):
        tbl.cell(i, 0).text = t
        tbl.cell(i, 1).text = e
    tbl.columns[0].width = Inches(2.2)
    tbl.columns[1].width = Inches(6.7)
    _fmt_table(tbl, 12)
    return s


def add_hard_slide(prs, layout, data):
    s = prs.slides.add_slide(layout)
    s.shapes.title.text = '本课重难点聚焦（先看再学，带着目标听）'
    tf = s.placeholders[1].text_frame
    tf.clear()
    lines = []
    for x in data['zhong']:
        if x.startswith('重点'):
            lines.append((0, x))
    for x in data['zhong']:
        if x.startswith('难点'):
            lines.append((0, x))
    first = True
    for lvl, text in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        r = p.add_run(); r.text = text
        r.font.size = Pt(14)
        r.font.bold = text.startswith('重点')
    return s


def add_steps_slide(prs, layout, data):
    s = prs.slides.add_slide(layout)
    s.shapes.title.text = '操作分步拆解 · 跟着敲（命令注解版）'
    tf = s.placeholders[1].text_frame
    tf.clear()
    first = True
    for i, (name, cmd, note) in enumerate(data['steps'], 1):
        for lvl, text, bold, size in [
            (0, f'第 {i} 步｜{name}', True, 14),
            (1, f'命令：{cmd}', False, 12),
            (1, f'要点：{note}', False, 12),
        ]:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.level = lvl
            r = p.add_run(); r.text = text
            r.font.size = Pt(size)
            r.font.bold = bold
    return s


def add_errors_slide(prs, layout, data):
    s = prs.slides.add_slide(layout)
    s.shapes.title.text = '常见报错急救表（卡住了先查这里）'
    rows = data['errors']
    tbl = s.shapes.add_table(len(rows) + 1, 3, Inches(0.35), Inches(1.3), Inches(9.0), Inches(4.6)).table
    for j, h in enumerate(['症状（报错/现象）', '最可能的原因', '怎么办（按顺序试）']):
        tbl.cell(0, j).text = h
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row):
            tbl.cell(i, j).text = v
    tbl.columns[0].width = Inches(2.6)
    tbl.columns[1].width = Inches(2.4)
    tbl.columns[2].width = Inches(4.0)
    _fmt_table(tbl, 11)
    return s


def _fmt_table(tbl, font):
    for row in tbl.rows:
        for cell in row.cells:
            for p in cell.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(font)
    # header bold
    for cell in tbl.rows[0].cells:
        for p in cell.text_frame.paragraphs:
            for run in p.runs:
                run.font.bold = True


def reorder(prs, new_order):
    lst = prs.slides._sldIdLst
    ids = list(lst)
    for e in ids:
        lst.remove(e)
    for i in new_order:
        lst.append(ids[i])


def main():
    files = sorted(glob.glob(os.path.join(BASE, '*.pptx')))
    for f in files:
        key = os.path.basename(f)[:3]
        if key not in LESSONS:
            print(f'!! 跳过（无配置）: {os.path.basename(f)}')
            continue
        data = LESSONS[key]
        prs = Presentation(f)
        layout = find_layout(prs, 'Title and Content')
        log = [f'== {os.path.basename(f)} (原 {len(prs.slides)} 页)']
        fix_existing(prs, log)
        n_orig = len(prs.slides)
        # 追加新页
        add_terms_slide(prs, layout, data)
        add_hard_slide(prs, layout, data)
        add_steps_slide(prs, layout, data)
        add_errors_slide(prs, layout, data)
        idx_terms, idx_hard, idx_steps, idx_err = n_orig, n_orig + 1, n_orig + 2, n_orig + 3
        # 找实训任务位置
        t_idx = None
        for i in range(n_orig):
            if '实训任务' in slide_title(prs.slides[i]):
                t_idx = i
                break
        if t_idx is None:
            t_idx = n_orig  # 放末尾前
        order = list(range(0, 2)) + [idx_terms] + list(range(2, 5)) + [idx_hard] \
            + list(range(5, t_idx)) + [idx_steps, t_idx, idx_err] \
            + list(range(t_idx + 1, n_orig))
        reorder(prs, order)
        prs.save(f)
        log.append(f'    新增4页并重排完成，现共 {len(prs.slides)} 页（实训任务原位置 {t_idx + 1}）')
        print('\n'.join(log))


if __name__ == '__main__':
    main()
