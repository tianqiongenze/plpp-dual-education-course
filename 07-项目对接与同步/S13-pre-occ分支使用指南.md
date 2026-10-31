# S13 复现实验：teaching-pre-occ 分支使用指南

> 适用课程：S13《学习路径与 SRS 间隔重复》实训步骤 1（复现 lost update）
> 用途：提供乐观锁（OCC）修复**之前**的 teaching-service 代码基线，供学生双线程并发复现复习间隔丢失。

## 一、分支 / Tag 信息

| 名称 | 指向提交 | 提交信息 |
|---|---|---|
| 分支 `teaching-pre-occ` | `7e93820` | P1-4 优雅关停(GSD): preStop sleep 5 + terminationGracePeriodSeconds 30, 13 个 Deployment 全量接线 |
| Tag `teaching-pre-occ-v1` | `7e93820` | 同上 |

## 二、SRS 修复发生在哪次提交

| 项目 | 内容 |
|---|---|
| 修复提交 | `f3b36e57dde3fdd58e2e30b4786ac26ccb61f69e`（`f3b36e5`） |
| 提交信息 | OCC: LearningPathEntity 版本列补 @Version 乐观锁(读-改-写防丢失更新); 域模型 version++ 与 JPA @Version 共存, JPA flush 时以实体 version 比对冲突 |
| 改动 | 仅 `teaching-service/.../entity/LearningPathEntity.java` +2 行（加 `@jakarta.persistence.Version` 注解与注释） |
| pre-occ 分支 = | `f3b36e5` 的父提交，即 `7e93820` |

要点：`7e93820` 版本中 `learning_paths.version` 列**已存在**（普通列），但实体上**没有** `@Version` 注解，JPA flush 时不做版本比对 → 并发读-改-写会互相覆盖（lost update 可复现）。`f3b36e5` 之后 JPA 以实体 version 比对冲突，冲突时抛 `OptimisticLockException` → 丢失不再发生。

## 三、修复前（pre-occ）vs 修复后代码对比证据

修复前（`7e93820`，无乐观锁，teaching-service/.../persistence/entity/LearningPathEntity.java）：

```java
@Column(name = "status", nullable = false, length = 20)
private String status = "DRAFT";

@Column(name = "version", nullable = false)   // 普通列，无 @Version → 不参与冲突检测
private Long version = 0L;
```

修复后（`f3b36e5`，OCC 生效）：

```java
/** 乐观锁版本列: 并发发布/更新读-改-写防丢失更新(OCC) */
@jakarta.persistence.Version                  // JPA flush 时以实体 version 比对冲突
@Column(name = "version", nullable = false)
private Long version = 0L;
```

## 四、学生复现实验：完整命令序列

> 注意：全程**不要 push**；实验结束必须切回 master。

### 1. 从 master 切到 pre-occ 分支并运行教学环境

```bash
cd personalized-learning-platform-plus
git status                 # 确认工作区干净，无未提交改动
git checkout teaching-pre-occ
git log --oneline -1       # 应显示: 7e93820 (tag: teaching-pre-occ-v1, teaching-pre-occ) P1-4 优雅关停...

# 重新构建并部署 teaching-service（本地/组内教学 K8s 环境，按课程既有部署脚本执行）
```

### 2. 步骤 1（复现）：双线程并发调用复习接口，统计间隔丢失次数

- 复习调度接口（kt-service）：`GET /kt/review/{student_id}?quality=...`（`kt-service/serve/app.py:179` → `memory.py review_schedule`，SM-2 读-改-写）
- 教学域并发写（teaching-service）：对同一 learning_path 并发发布/更新，观察 `version` 被后写覆盖

双线程各发 N 次并发请求，统计"两次写入只生效一次"的丢失次数。

### 3. 步骤 2（读修复）：切回 master 对照 version 实现

```bash
git checkout master
# 打开修复后代码逐行讲解:
# teaching-service/src/main/java/com/platform/teaching/infrastructure/persistence/entity/LearningPathEntity.java:46-49
```

讲解要点：`@Version` 注解 → JPA UPDATE 自动带 `WHERE version=?` → 0 行受影响抛 `OptimisticLockException` → 重读重算重试（退避，上限转 409）。

### 4. 步骤 3（验证）：同样并发下验证丢失=0

再次构建部署 master 代码，重复步骤 1 的并发脚本，冲突应表现为可重试异常而非静默覆盖，丢失次数 = 0。

### 5. 实验后切回 master（必做）

```bash
git checkout master
git status                 # 确认回 master 且工作区干净
```

## 五、注意事项

1. **只允许在本组教学环境使用**该分支，禁止部署到生产或共享环境。
2. 实验**只读代码、不提交**：在 pre-occ 分支上不要做任何 commit；实验结束切回 master。
3. 不要删除/移动 `teaching-pre-occ` 分支与 `teaching-pre-occ-v1` tag（后续班级复用）。
4. 该分支**不会也不应推送远程**；如需在别的机器使用，用 `git fetch origin && git worktree` 或按本指南在本地重建。
5. 禁 L2/L3 越权操作（见任务单安全红线）。

## 六、SRS 相关文件路径清单

| 文件 | 作用 | pre-occ 版本状态 |
|---|---|---|
| `teaching-service/src/main/java/com/platform/teaching/infrastructure/persistence/entity/LearningPathEntity.java` | 学习路径持久化实体（修复点） | `version` 为普通列、**无 @Version** → 并发读-改-写丢更新（第 46 行附近） |
| `teaching-service/src/main/java/com/platform/teaching/domain/model/LearningPath.java` | 域模型，含 version++ 逻辑 | 已有 version 字段自增，但无 JPA 层冲突检测（配合实体看"域版本号≠乐观锁"） |
| `teaching-service/src/main/java/com/platform/teaching/infrastructure/persistence/repository/LearningPathRepositoryImpl.java` | 读-改-写落库路径 | save 直接写库，无冲突重试 |
| `teaching-service/src/main/resources/db/migration/V1__init_teaching_schema.sql:17` | DDL | `version BIGINT NOT NULL DEFAULT 0` 列已存在 |
| `kt-service/serve/memory.py`（`review_schedule`, 第 111-136 行） | SM-2 间隔重复调度（读-改-写：读旧间隔→算新间隔→写回） | 并发下 `interval`/`ef` 互相覆盖，即任务单情境"间隔被覆盖丢了一次" |
| `kt-service/serve/app.py:179` | 复习接口 `GET /kt/review/{student_id}` | 并发复现实验的调用入口 |
| `graphql-gateway/src/main/java/com/platform/gateway/resolver/KTResolver.java` | 网关侧 KT/SRS 查询 | 参考 |

---
*生成于分支准备任务；master 未做任何改动（仍为 `0292f96`，与 origin/master 同步）。*
