# -*- coding: utf-8 -*-
"""16 课次教学数据(S01-S08)。由 generate.py 渲染任务单/教学设计/PPT。
字段: num,title,lf,week,bloom(目标[(层级,目标)]),scene(情境导入),review(上节复盘),
      knowledge([(标题,[要点])]),lab([(步骤,说明/命令)]),check([(层级,检查项)]),
      feynman(费曼讲题),homework([作业]),score(评分点)"""

SESSIONS_A = [
dict(num="S01", title="项目启动:认识千人千面平台", lf="LF1", week=1,
 bloom=[("记","说出 PLPP 八个微服务各自职责(一句话版)"),
        ("解","解释'千人千面'业务闭环:注册→学习→行为采集→掌握度→路径推荐"),
        ("应","克隆仓库并跑通一次本地健康检查")],
 scene="企业情境:你是刚入职'千学科技'的实习工程师。mentor 给你一个已经在线运行、16 万学生在用的平台,但没人给你做入职培训——你需要 90 分钟内自己画出系统地图。这就是今天的工单。",
 review="无(首课)。替代:双元制/学徒制 5 分钟介绍;分组与角色轮换宣布。",
 knowledge=[
  ("PLPP 是什么——业务全景",["个性化学习平台(千人千面):面向高职学生的学习平台+AI 教学系统",
   "三端:学生端(web-student:30096)/运营端(ops-web:30097)/GraphQL 网关",
   "核心闭环:课程学习→行为事件→知识追踪 KT→掌握度→个性化路径"]),
  ("八服务地图",["iam(认证) / tenant(多租户) / course(课程) / teaching(教学)",
   "ai(AI 检索) / agent(智能体) / ops(运营) / realtime-gateway+graphql-gateway",
   "支撑域:kt-service(知识追踪)、vector-reranker(向量重排)",
   "口径说明:'八个微服务'=上列 8 项(nginx/graphql 两网关合并计 1);支撑域 2 个另计,答辩口径以本页为准"]),
  ("数据与中间件",["TiDB(主库,16 万用户)/ CRDB(备份侧)/ NebulaGraph(产业图谱)/ Milvus(向量)",
   "Pulsar 事件总线 / Redis / K8s 集群(ns: qianrenqianmian)"]),
  ("如何看一个陌生系统",["先看部署清单(k8s/base/)再看服务清单再看数据流",
   "本课给出'四层读图法':入口层→服务层→数据层→事件层"])],
 lab=[
  ("1. 领仓","git clone 项目仓(教师发地址),cd personalized-learning-platform-plus"),
  ("2. 跑健康检查","curl http://10.167.2.175:31826/actuator/health,再按《服务端口卡》(教师发放:31965/31429 等)逐个检查,记录各服务状态表(服务/端口/期望/实际四列)"),
  ("3. 画服务地图","按四层读图法在白板站画出:入口→服务→数据→事件(每组一张大海报)"),
  ("4. 交换检验","与邻组交换地图,找出对方漏画/画错的连线并标注")],
 check=[("应","仓库克隆完成,健康检查输出已截图存档"),
        ("解","服务地图四层齐全,iam→tenant→course 主链正确"),
        ("析","能口头指出至少 1 条'地图上没有但确实存在'的支撑组件(如 kt)")],
 feynman="把'千人千面'用一个生活类比讲给外行听,并说明 AI 在闭环的哪两处起作用。",
 homework=["每人:完善个人版服务地图(手绘拍照上传)",
           "费曼卡#1:用 200 字向外行讲清'微服务'与'单体'的区别"],
 score="服务地图完整性(40%)+健康检查证据(30%)+口头解释闭环(30%)",
 precheck=["机房电脑已装 git 与 curl(不会装举手,用教师预置环境)","能打开终端并成功执行第一条命令"],
 safety="L1(全只读:克隆/健康检查/画图)",
 sizheng="16 万学生的真实数据在你面前——第一课先立规矩:《个人信息保护法》红线,实训全程用脱敏数据与测试账号;TiDB 等国产开源技术栈的信创自信,从认识它开始。",
 fill_tables=[("服务状态表",["服务","NodePort","期望","实际"], 8)],
 mmd='''flowchart LR
  A["入口层:网关/NodePort"] --> B["服务层:8 微服务 iam/tenant/course/teaching/ai/agent/ops/realtime"]
  B --> C["数据层:TiDB/CRDB/NebulaGraph/Milvus"]
  B --> D["事件层:Pulsar 总线"]
  B --> E["支撑域:kt-service/vector-reranker"]'''),

dict(num="S02", title="需求工程:对标申报书与追溯矩阵", lf="LF1", week=2,
 bloom=[("解","解释'追溯矩阵'如何把需求逐条映射到代码/测试"),
        ("析","对照审计报告复现'3 高估 2 低估'的诊断过程"),
        ("评","判定一条文档声称属于'已实现/虚标/低估'哪一类并给证据")],
 scene="企业情境:验收会上,甲方拿着项目申报书问'数据中台对其他服务的支撑做到了吗?'——文档写着满分,工程师必须拿出证据。今天你学会用审计方法回答这种问题。",
 review="抽查 2 组费曼卡;服务地图全班快评(1 分钟/组)。",
 knowledge=[
  ("需求→实现→验证的追溯链",["需求条目(ID)→设计文档→代码模块→测试用例→运行证据",
   "追溯矩阵断了=申报与实现脱节=验收翻车"]),
  ("审计方法论:文档 vs 代码",["HSA 诚实自评铁律:自评按实情打分,禁虚标",
   "'3 高估 2 低估'案例:数据中台(platform/edu 主题)曾在 Pulsar 上根本不存在",
   "5 个测试盲区:事件消费侧无人验/跨库水位/异常分支/并发竞态/降级路径——多轮测试仍漏,盲区要写进检查单"]),
  ("用户故事与验收标准",["作为<角色>我想<能力>以便<价值>;验收标准=Given/When/Then",
   "写故事时同步想'这条怎么被测试'——追溯链从需求端就接上"])],
 lab=[
  ("1. 读审计报告","docs/AUDIT_DOC_VS_CODE_2026-10-24.md 全文精读,标出 3 高估 2 低估证据行"),
  ("2. 复核一条","任选一条声称(如'outbox 4/4'),给出复核命令与输出证据(提示:四库各查 event_outbox 状态分布再合计,SELECT status,COUNT(*) FROM <租户库>.event_outbox GROUP BY status;)"),
  ("3. 写用户故事","为'学生查看自己的知识图谱'写 1 条故事+验收标准(引用真实端点)"),
  ("4. 对账表","组内产出 5 行对账表:声称/实际/证据/判定")],
 check=[("解","能说出追溯矩阵五环节"),
        ("析","对账表每行有命令级证据,非'目测'"),
        ("评","能判定一条'文档说有但代码没有'的声称=虚标")],
 feynman="向外行讲:为什么'测试都过了'不等于'需求都实现了'?(用审计报告的真实例子)",
 homework=["费曼卡#2:用一次'虚标'案例讲清 HSA 铁律的意义",
           "完成 5 行对账表并附证据命令"],
 score="对账表证据链质量(50%)+用户故事可测性(30%)+审计方法复述(20%)",
 precheck=["能说出'四层读图法'四层名","个人服务地图已上传"],
 safety="L1(全只读:读文档/查代码/写对账表)",
 sizheng="HSA 诚实自评铁律=工程界的学术诚信:虚标数据与论文造假同质。求真,是工程师的第一职业道德。",
 fill_tables=[("五行对账表",["声称","实际","证据命令","输出摘要","判定"], 5)],
 mmd='''flowchart LR
  A["需求条目(ID)"] --> B["设计文档"] --> C["代码模块"] --> D["测试用例"] --> E["运行证据"]
  E -.断链即虚标.-> A'''),

dict(num="S03", title="微服务架构总览与网关信任链", lf="LF2", week=3,
 bloom=[("解","解释零信任:服务为何只信网关注入的头"),
        ("应","复现 403→带头→200 的信任链实验"),
        ("析","诊断'直连 403'到底是 bug 还是安全设计")],
 scene="企业情境:测试同学报障'tenant 接口 403,系统坏了!'——你上手一看,带头就好了。这是一次真实发生的事:区分'故障'与'安全设计'是工程师的必修课。",
 review="对账表收缴;抽 1 组展示证据行。",
 knowledge=[
  ("网关在微服务里的角色",["nginx-gateway 统一入口:路由/鉴权/限流/注入身份头",
   "上游服务不直接解析 JWT,而信任网关注入的 X-User-* 头"]),
  ("信任链与零信任",["HeaderAuthFilter 只信 X-Gateway-Verified=1(网关注入)",
   "直连 NodePort 没有该头→403——这是设计,不是故障",
   "推论:任何'带头就 200'的实验都在证明信任链在工作"]),
  ("NodePort 直连 vs 网关路径",["NodePort:31826(iam)/31965(tenant)/31429(course) 调试通道",
   "生产路径:经网关(带校验头)——两条路径的语义不同",
   "调试纪律:测试结论必须注明'走了哪条路径'"])],
 lab=[
  ("1. 复现 403","不带 X-Gateway-Verified 直接 curl tenant 学分规则创建接口 → 403"),
  ("2. 带头对比","补 X-Gateway-Verified:1 + X-User-Roles:ROLE_SUPER_ADMIN → 200(仅限教师授权的教学演示租户;生产环境伪造身份头=入侵行为)"),
  ("3. 写实验报告","记录两组请求/响应,结论:403=安全设计;'规则创建无 DomainEvent 事件'为已知遗留,S14 讲 Outbox 后回看"),
  ("4. 反向测试","带头但角色为 ROLE_STUDENT → 应 403(授权仍然生效)"),
  ("5. 安全边界思考","讨论:既然带头就能过,这套设计的真实安全边界在哪?(答:NodePort 仅集群内可达+网络隔离;生产还需 mTLS/NetworkPolicy——header 可信的前提是网络不可绕过)")],
 check=[("应","403/200/403 三组请求证据齐全"),
        ("析","能说清 403 的判定发生在哪一层(Filter)"),
        ("评","能把'安全设计 vs bug'判据写成一句话给测试同学")],
 feynman="给外行讲'为什么公司前台不让陌生人直接进办公室,但你带着工牌还得刷卡'类比信任链。",
 homework=["费曼卡#3:零信任一句话+类比图",
           "实验报告补第 4 组反向测试证据"],
 score="三组实验证据(50%)+报告结论准确(30%)+反向测试(20%)",
 precheck=["能说出 401 与 403 的区别","curl -H 加请求头语法已练(S02 课后)"],
 safety="L2 中'带头伪造角色'实验仅限教师授权的教学演示租户(生产伪造身份头=入侵行为)",
 sizheng="白帽与黑帽一线之隔:同样的技能,授权内是安全工程,授权外是《网络安全法》违法行为。敬畏规则,是技术人的底线。",
 fill_tables=[("信任链实验记录表",["组别","请求描述","带头情况","状态码","结论"], 4)],
 mmd='''flowchart LR
  C["客户端"] -->|不带信任头| G["nginx-gateway 验签+注入头"]
  G -->|X-Gateway-Verified=1| F["HeaderAuthFilter 只信头"]
  F -->|合法| API["接口 200"]
  F -->|无头/低角色| X["403=安全设计"]'''),

dict(num="S04", title="platform-common 公共包与契约", lf="LF2", week=4,
 bloom=[("解","解释'公共能力下沉共享包'纪律(≥2 服务共用必下沉)"),
        ("析","剖析 vendored jar 陈旧事故:为什么根目录同步无效"),
        ("应","完成一次公共包修改→五服务同步→构建验证")],
 scene="企业情境:四个服务同时 CrashLoop,根因竟是每个服务目录里 vendored 的 .mvn/platform-common.jar 是三个月前的旧拷贝——根目录改了八百遍都没用。今天复盘这个真实事故。",
 review="403 实验报告快评;抽问信任链判定发生在哪层。",
 knowledge=[
  ("共享包纪律(工程铁律①)",["≥2 服务共用的能力必下沉 platform-common,禁止服务内复制",
   "下沉什么:事件发布/Outbox、锁策略、鉴权过滤器、通用 DTO"]),
  ("vendored jar 事故复盘",["每服务目录独立 vendored .mvn/platform-common.jar(10-19 旧拷贝)",
   "根目录/本地 m2 同步均无效——构建时用的是 vendored 那份",
   "教训:公共包更新必须五份同步+构建验证,镜像内 class 指纹校验(BVV)"]),
  ("契约与版本",["公共包=服务间'软契约':改签名=破坏契约,须全量同步+回归",
   "事件 schema 同理:字段变更先查所有消费者"])],
 lab=[
  ("1. 盘点","find 各服务 .mvn 下 platform-common.jar 的 md5,列五份指纹表"),
  ("2. 同步","用最新构建产物覆盖五份 vendored jar(教师演示,学生跟做)"),
  ("3. 构建验证","选 1 个服务 docker build,宿主侧解包校验关键 class 存在"),
  ("4. 复盘卡","把事故写进组内'事故库':现象→根因→修复→预防")],
 check=[("应","五份指纹一致,构建产物校验通过"),
        ("析","能解释'为什么改根目录没用'(构建路径指向 vendored)"),
        ("解","能说出公共包应下沉的三类能力")],
 feynman="用'全班共用一本教材 vs 每人手抄一份(手抄版三个月前)'类比 vendored jar 事故。",
 homework=["费曼卡#4:共享包纪律一句话+事故类比",
           "事故库收录:组版事故卡(填组名;现象/根因/修复/预防四栏)"],
 score="指纹一致性(40%)+事故卡四栏质量(40%)+口头解释(20%)",
 precheck=["能举出'公共能力'3 个例子(事件/鉴权/DTO)","docker run hello-world 跑通过"],
 safety="L2(覆盖 vendored jar 与 docker build 需教师授权;操作前后 git status 确认工作区干净)",
 sizheng="一个'复制粘贴'习惯让四服务集体崩溃——工程纪律不是繁文缛节,而是对系统与同事的责任心;把公共能力沉下去、把契约守起来,就是精益求精的工匠精神。",
 fill_tables=[("五份指纹盘点表",["服务目录","platform-common.jar md5","与基准一致?"], 5)],
 mmd='''flowchart LR
  J["最新构建 platform-common.jar"] -->|覆盖五份| V["各服务目录 vendored .mvn/jar"]
  V --> B["docker build 镜像"]
  B --> BVV["BVV:镜像内 class 指纹=新 jar?"]
  BVV -->|一致| OK["运行即最新"]
  BVV -->|不一致| BAD["CrashLoop(旧拷贝事故)"]'''),

dict(num="S05", title="IAM 认证授权与多租户", lf="LF2", week=5,
 bloom=[("应","实现登录→取 token→携租户头调接口的完整脚本"),
        ("解","解释 JWT 三段结构与 claims(sub/roles/tenant_id)"),
        ("析","设计一条越权测试用例并解释预期")],
 scene="企业情境:法务要求'A 租户绝对不能看到 B 租户的数据'。今天你在真实 IAM 上验证多租户隔离,并写出能交给测试部的越权用例。",
 review="vendored 事故卡互评;工程师时间(每周三 15:30-16:00,评审周顺延)如本周排入。",
 knowledge=[
  ("认证 vs 授权",["认证=你是谁(iam 签发 JWT);授权=你能干什么(roles+网关校验)",
   "角色链:SUPER_ADMIN/ADMIN/TENANT_ADMIN/STUDENT"]),
  ("JWT 结构实测",["三段 header.payload.signature;payload=claims",
   "本平台实测:sub=用户UUID, roles=[\"ADMIN\",\"SUPER_ADMIN\"], tenant_id=UUID",
   "注意:token 放 Authorization: Bearer;租户放 X-Tenant-Id 头"]),
  ("多租户隔离",["数据隔离:租户字段过滤+行级隔离;接口隔离:@PreAuthorize 角色校验",
   "越权用例模板:同租户低角色/跨租户同角色/无 token"])],
 lab=[
  ("1. 登录","POST /api/v1/auth/login + X-Tenant-Id + {username:admin,password:<随堂口令>}(口令由教师每课发放,禁写入任何提交/截图)"),
  ("2. 解码","base64 解 payload,抄下 sub/roles/tenant_id 三值"),
  ("3. 业务调用","携 token+租户头调 course 课程列表 → 200"),
  ("4. 越权实验","换租户头调数据 / 无 token / 低角色三分支,记录结果")],
 check=[("应","登录脚本可重复执行(存 scripts/)"),
        ("析","越权三分支各有预期与实际对比"),
        ("解","能画出一次请求的身份传递链(JWT→网关→头→Filter)")] ,
 feynman="把 JWT 比作'景区手环':手环上写了什么?检票口认手环还是认脸?多租户=几个景区?",
 homework=["费曼卡#5:JWT 手环类比 200 字",
           "提交可复用登录脚本+越权用例文件"],
 score="脚本可复用性(40%)+越权分支完整性(40%)+身份链讲解(20%)",
 precheck=["base64 编解码原理能一句话说清","HTTP 请求头概念已过关(S03)"],
 safety="L2(越权三分支实验限教学租户;口令随堂发放,禁写入提交与截图)",
 sizheng="'A 租户绝对不能看到 B 租户的数据'——《个人信息保护法》《数据安全法》在代码里的落地就是隔离与授权;越权测试是守护而非攻击。",
 fill_tables=[("越权三分支记录表",["分支","请求要点","预期","实际"], 3)],
 mmd='''flowchart LR
  L["登录 iam"] -->|JWT(Bearer)+X-Tenant-Id| G["网关验签,注入身份头"]
  G --> F["服务 Filter 校验"]
  F --> P["@PreAuthorize 角色校验"]
  P -->|sub/roles/tenant_id 全过| OK["200"]
  P -->|任一不过| X["403/隔离空数据"]'''),

dict(num="S06", title="TiDB 分布式架构与数据中台", lf="LF3", week=6,
 bloom=[("解","解释 TiDB/TiKV/PD 三组件分工与 HTAP 概念"),
        ("应","连接 TiDB 统计五库核心表行数并形成规模感"),
        ("析","对比 TiDB(MySQL 协议)与 CRDB(PG 协议)的接入差异")],
 scene="企业情境:16 万学生数据要从单机 MySQL 迁到分布式库。DBA 只说一句'协议兼容,直接连'——真的这么简单吗?今天建立你对分布式数据库的规模感。",
 review="JWT 手环类比抽讲;M1 里程碑验收宣布。",
 knowledge=[
  ("TiDB 三组件",["TiDB Server(无状态 SQL 层,MySQL 协议)/ TiKV(行存 KV)/ PD(调度+TSO)",
   "扩容=加节点,数据自动再平衡——对比单机 MySQL 的天花板"]),
  ("PLPP 数据拓扑",["六库口径:course_db/teaching_db/iam_db/tenant_db/agent_db/ai_db(统计时以教师基准表的口径为准,勿漏 ai_db)",
   "规模感:knowledge_points 4570 万行 / resources 3828 万 / discussions 1198 万",
   "TiDB NodePort 30210(MySQL 协议);CRDB 30257(PG 协议)"]),
  ("为什么双存储",["TiDB=主库(统一数据层);CRDB=备份侧(随时切换的能力)",
   "切换的前提=持续同步——下一课的主题"])],
 lab=[
  ("1. 连库","mysql 客户端/pymysql 连 10.167.2.175:30210"),
  ("2. 盘点","SHOW DATABASES;统计各库核心表行数(限教师指定 10 张,大表用 information_schema.tables.table_rows 估算法并注明'近似值')"),
  ("3. 规模感卡","把最大三张表的行数写成'直观换算'并自检数量级(如 4570 万≈约 0.7 个浙江省人口;切勿写成'每中国人均一张'——14 亿人口下那只有 1/30 人均)"),
  ("4. 双协议对比","psycopg2 连 CRDB 30257,对比同库表结构差异(pg_catalog 视角)")],
 check=[("应","五库行数表完整且与教师提供基准一致"),
        ("析","能说出至少 1 条协议差异对同步代码的影响"),
        ("解","三组件分工口头过关")],
 feynman="用'图书馆总馆-书库-调度中心'类比 TiDB 三组件,讲给外行。",
 homework=["费曼卡#6:三组件类比卡",
           "行数表补'直观换算'列"],
 score="行数表准确性(50%)+协议差异分析(30%)+类比质量(20%)",
 precheck=["MySQL 客户端能连本地库执行 SHOW DATABASES","SELECT COUNT(*) 会用"],
 safety="L1(只读:连库/统计/对比;凭据用教师发的只读账号)",
 sizheng="TiDB 是国产分布式数据库的代表作——信创生态背后是一代工程师对自主可控的追求;数字背后是 16 万学生的隐私,行数统计只看规模不看内容。",
 fill_tables=[("核心表行数表",["库名","表名","行数(或估算)","耗时","备注"], 10)],
 mmd='''flowchart TB
  APP["应用/客户端(MySQL 协议 30210)"] --> SQL["TiDB Server:SQL 层(无状态)"]
  SQL --> TIKV["TiKV:行存 KV(数据)"]
  SQL --> PD["PD:调度+TSO"]
  SQL -.对比.-> CRDB["CRDB(PG 协议 30257,备份侧)"]'''),

dict(num="S07", title="数据同步工程:水位增量与幂等", lf="LF3", week=7,
 bloom=[("应","运行 TiDB→CRDB 同步并验证行数对齐"),
        ("析","剖析 _sync_meta 跨库事故:冒烟为何测不出"),
        ("创","为同步脚本补一个此前缺失的防御性用例")],
 scene="企业情境:同步脚本本地单批测试全绿,一跑全量 main 路径必炸——_sync_meta 跨库坑。这是最近一次真实事故,今天你把根因修复链完整走一遍。",
 review="三组件类比抽查;宣布 M2 数据报告要求。",
 knowledge=[
  ("水位增量同步设计",["watermark=上次同步到的 updated_at;只搬增量,省 90% 流量",
   "幂等 upsert:ON CONFLICT DO UPDATE,重复跑结果一致",
   "水位存哪?_sync_meta 表(固定在 defaultdb)"]),
  ("真实事故:三个连环坑",["①逐行 execute 太慢→execute_values 批量(10-50x)",
   "②CRDB 可串行化→SerializationFailure 需 8 次指数退避重试",
   "③get_wm 拿着 teaching_db 连接查 defaultdb._sync_meta→UndefinedTable;单批冒烟不经过 wm 查询所以测不出"]),
  ("方法论:追踪真实执行路径",["编译过/单测过≠全路径过;冒烟要覆盖 main 路径全部前置",
   "CLC 铁律:写代码必须追踪真实执行路径而非语义"])],
 lab=[
  ("1. 读脚本","scripts/sync_tidb_to_crdb.py:定位 get_wm/set_wm/sync_table 三函数"),
  ("2. 破坏实验","临时把 defaultdb. 前缀去掉,跑 main 路径复现 UndefinedTable,再还原"),
  ("3. 真跑","python scripts/sync_tidb_to_crdb.py --tables iam_db.users 增量跑,记录 0 行/耗时"),
  ("4. 对账","对比 TiDB 与 CRDB 行数,产出对账表(附查询输出)")],
 check=[("应","增量同步运行证据+对账表齐全"),
        ("析","能画出 get_wm 调用链并标出事故点"),
        ("创","补一个'连接库与水位表库不一致'的防御断言用例")],
 feynman="向外行讲:为什么'抽样检测合格'的货车仍可能整车不合格?(全路径 vs 冒烟)",
 homework=["费曼卡#7:冒烟 vs 全路径 200 字",
           "提交防御断言的 diff(组内 PR)"],
 score="事故剖析深度(40%)+对账证据(40%)+防御用例(20%)",
 precheck=["能连 TiDB 查行数(S06 检查过)","Python 依赖安装(pip install -r)已练"],
 safety="L2(破坏实验须 git 检查点+限时还原;真跑限教师指定表,禁多组并发写同一库)",
 sizheng="真实事故里工程师没有甩锅,而是把根因写成教材——诚实复盘是最好的职业操守;防御性编程是工程师对'尚未发生的故障'的谨慎义务。",
 fill_tables=[("同步对账表",["表名","TiDB 行数","CRDB 行数","差值","结论"], 3)],
 mmd='''flowchart LR
  A["读水位 defaultdb._sync_meta"] --> B["搬增量(updated_at>水位)"]
  B --> C["upsert 幂等写入(ON CONFLICT)"]
  C --> D["写回新水位"]
  X["事故点:get_wm 拿 teaching_db 连接查 defaultdb→UndefinedTable"] -.冒烟不经过.-> A'''),

dict(num="S08", title="NebulaGraph 知识图谱实战", lf="LF4", week=8,
 bloom=[("解","解释图 space/tag/edge 模型与 host/space 关系"),
        ("应","完成 kg33618 schema+seed 灌数并 STATS 验证"),
        ("析","解释 course 端点与 Nebula 图谱'同契约不同源'")],
 scene="企业情境:'33618 产业知识图谱'要支撑智能体的岗位推荐,但存储节点失联导致数据全丢。今天你重建它——包括真实世界的 host 失联处理。",
 review="同步对账表收缴;T1 测验(20 分钟,随后讲评)。",
 knowledge=[
  ("NebulaGraph 模型",["Space(图空间)→ Tag(顶点类型)→ Edge(边类型,有向)",
   "kg33618:industry(14)/knowledge_point(271)/post(50);边:prerequisite 221/requires 271/belongs_to 50/relates_to 48",
   "vid=FIXED_STRING(64), partition 10, replica 1"]),
  ("运维现实:host 与数据",["数据分区挂在 storage host 上;host 失联=分区不可用=查询超时",
   "真实处置:DROP SPACE+DROP HOSTS 清失联节点→重建→重灌",
   "灌数坑:console -f 不认 -- 注释;python 执行器逐条 USE 前缀"]),
  ("两条图谱链路",["course /knowledge/graph=关系型实现(course_db 知识点表)",
   "Nebula kg33618 由 agent edu_tools.query_knowledge_graph 消费——同契约不同源"]),
  ("T1 测验(前 20 分钟)",["K1-K5 记忆理解层 20 题(覆盖 S01-S07:服务地图/需求追溯/信任链/公共包/IAM/TiDB/数据同步)",
   "题型:选择+简答;60 分及格,不及格者课后补测;成绩计入测验分(总评 10%)"])],
 lab=[
  ("1. 建会话","kg-loader pod 内 python 执行器连 graphd:9669"),
  ("2. 灌 schema","执行 schema.ngql(USE 前缀修复版),目标 fail=0"),
  ("3. 灌 seed","执行 seed_33618.ngql,fail=0"),
  ("4. 验证","SUBMIT JOB STATS→等 job 完成(SHOW JOBS 轮询)→SHOW STATS 核对:顶点 335=271+50+14,边 590=221+271+50+48;MATCH 按名查'CAN总线报文解析'")],
 check=[("应","STATS 输出与基准一致"),
        ("析","能解释'为什么 MATCH 超时要先查 host 状态'"),
        ("解","space/tag/edge 三级模型口头过关")],
 feynman="用'地铁线路图(点=站,边=线路关系)'类比图谱,并讲清图谱 vs 关系表各擅长什么。",
 homework=["费曼卡#8:图谱 vs 关系表 200 字",
           "STATS 验证截图+一条自选 MATCH 查询结果"],
 score="灌数证据(40%)+STATS 对齐(40%)+查询讲解(20%)",
 precheck=["能一句话说清图数据库与关系表的一处区别","kubectl exec 命令已随教师演示练过"],
 safety="L3 中 DROP SPACE/DROP HOSTS 仅教师演示(含录屏回放);学生限重建与灌数(L2)",
 sizheng="产业知识图谱服务岗位推荐——技术要服务于人的发展;处置 host 失联先想'爆炸半径'再动手,如同医生先评估手术风险。",
 fill_tables=[("灌数验证表",["步骤","目标","fail 数/结果","证据"], 4)],
 mmd='''flowchart LR
  A["USE kg33618 建会话"] --> B["灌 schema(fail=0)"]
  B --> C["灌 seed(fail=0)"]
  C --> D["SUBMIT JOB STATS→SHOW JOBS 轮询"]
  D --> E["SHOW STATS:顶点 335=271+50+14,边 590=221+271+50+48"]
  E --> F["MATCH 验证'CAN总线报文解析'"]
  H["host 失联→分区不可用→查询超时"] -.排查入口.-> A'''),
]
