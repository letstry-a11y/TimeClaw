# TimeTracker 新后端适配开发计划

**版本**: 1.0  
**日期**: 2026-03-04  
**目标**: 将新版后端与现有前端适配

---

## 一、现状分析

### 1.1 新版后端特点

| 特性 | 说明 |
|------|------|
| 架构 | FastAPI + SQLAlchemy 2.0 (现代架构) |
| 数据库 | SQLite + Alembic 迁移 |
| 认证 | JWT (含 Refresh Token) |
| 异步 | 支持 aiosqlite |
| 任务队列 | Celery 支持 |

### 1.2 API 端点对比

```
新版后端 API:
├── /api/v1/auth/*
│   ├── POST /register
│   ├── POST /token (form-data)
│   └── POST /refresh
├── /api/v1/users
│   └── GET /me
├── /api/v1/visions
│   ├── GET / (分页)
│   ├── POST /
│   ├── GET /{id}
│   ├── PUT /{id}
│   └── DELETE /{id}
├── /api/v1/goals
│   ├── GET / (分页)
│   ├── POST /
│   ├── GET /{id}
│   ├── PUT /{id}
│   ├── DELETE /{id}
│   ├── GET /{id}/progress
│   └── PATCH /{id}/status
├── /api/v1/timelogs
│   ├── GET /
│   ├── POST /
│   ├── GET /{id}
│   ├── PATCH /{id}/stop
│   └── PATCH /{id}/status
└── /api/v1/reports
    ├── GET /weekly
    ├── GET /monthly
    └── GET /vision-alignment
```

### 1.3 主要差异

| 对比项 | 旧版后端 | 新版后端 |
|--------|----------|----------|
| 列表返回 | 数组 `[]` | 分页对象 `{items:[], total:0, page:1}` |
| ID类型 | 整数 `int` | UUID 字符串 |
| 认证方式 | OAuth2 form-data | OAuth2 form-data (相同) |
| Token刷新 | 不支持 | 支持 refresh_token |
| 目标层级 | 扁平 | 支持 parent_id 层级 |
| 时间记录 | 简单 | 支持 task、tags |

---

## 二、开发任务清单

### Phase 1: 基础配置 (30分钟)

#### 1.1 环境搭建
- [ ] 安装依赖: `pip install -r requirements.txt`
- [ ] 配置环境变量 `.env`
- [ ] 测试服务启动: `python run.py`
- [ ] 验证 API 可访问性

#### 1.2 数据库初始化
- [ ] 运行 Alembic 迁移 (如需要)
- [ ] 或直接使用打包的 `timetracker.db`

### Phase 2: 认证对接 (1小时)

#### 2.1 登录接口适配
```
当前前端 → POST /api/v1/auth/login
新版后端 → POST /api/v1/token (form-data, 参数名: username/password)
```
- [ ] 确认 `/api/v1/token` 接口兼容
- [ ] 测试登录流程

#### 2.2 Token 刷新
- [ ] 实现 refresh_token 逻辑
- [ ] 前端添加 token 刷新拦截器

#### 2.3 用户信息
```
GET /api/v1/users/me → GET /api/v1/me (新版)
```
- [ ] 前端 API 路径修改

### Phase 3: 核心业务适配 (2小时)

#### 3.1 愿景管理 (Visions)

**返回格式变化:**
```python
# 旧版返回
[{"id": 1, "title": "xxx", ...}]

# 新版返回
{"items": [{"id": "uuid", "title": "xxx", ...}], "total": 10, "page": 1, "page_size": 20}
```

**任务:**
- [ ] 前端适配分页格式 `response.items`
- [ ] 适配 UUID 类型 (字符串处理)
- [ ] 添加 `is_archived` 字段处理

#### 3.2 目标管理 (Goals)

**新增功能:**
- 目标层级 (parent_id)
- 进度计算 API: `GET /{id}/progress`
- 状态更新 API: `PATCH /{id}/status`

**任务:**
- [ ] 适配列表分页格式
- [ ] 适配 UUID 类型
- [ ] 对接新 API: 进度查询、状态更新
- [ ] 支持目标层级展示

#### 3.3 时间追踪 (Timelogs)

**新增功能:**
- 状态管理: pending/completed/not_completed
- 标签支持: tags
- 任务关联: task_id

**任务:**
- [ ] 适配列表分页
- [ ] 对接状态更新 API
- [ ] 添加 tags 显示

### Phase 4: 报表功能 (1小时)

#### 4.1 周报/进展
- [ ] 对接 `/api/v1/reports/weekly`
- [ ] 对接 `/api/v1/reports/monthly`

#### 4.2 愿景对齐
- [ ] 对接 `/api/v1/reports/vision-alignment`
- [ ] 数据可视化适配

### Phase 5: 测试与优化 (30分钟)

- [ ] 全流程测试 (登录→愿景→目标→计时→报表)
- [ ] 修复发现的问题
- [ ] 性能优化

---

## 三、技术改动详情

### 3.1 前端 API 层改动

```typescript
// api.ts 改动点

// 1. 登录 - 保持不变
POST /api/v1/token (form-data)

// 2. 用户信息 - 路径变化
- GET /api/v1/users/me
+ GET /api/v1/me

// 3. 列表接口 - 返回格式变化
// 旧: Response[]  
// 新: {items: Response[], total: number, page: number}

// 4. ID 类型变化
- id: number
+ id: string (UUID)
```

### 3.2 类型定义改动

```typescript
// types/index.ts

// Vision 改动
interface Vision {
-  id: number;
+  id: string;  // UUID
+  is_archived: boolean;
+  icon?: string;
}

// Goal 改动
interface Goal {
-  id: number;
+  id: string;  // UUID
+  parent_id?: string;  // 新增层级支持
+  children?: Goal[];   // 子目标
}
```

### 3.3 Hooks 层改动

```typescript
// useVisions.ts, useGoals.ts 等

// 适配分页返回
const { visions } = useVisions();
// 旧: visions = [...]
// 新: visions = data.items
```

---

## 四、接口映射表

| 功能 | 旧版API | 新版API | 状态 |
|------|---------|---------|------|
| 登录 | POST /api/v1/token | POST /api/v1/token | ✅ 兼容 |
| 注册 | POST /api/v1/register | POST /api/v1/register | ✅ 兼容 |
| 用户信息 | GET /api/v1/me | GET /api/v1/me | ✅ 兼容 |
| 愿景列表 | GET /api/v1/visions | GET /api/v1/visions | ⚠️ 需适配 |
| 目标列表 | GET /api/v1/goals | GET /api/v1/goals | ⚠️ 需适配 |
| 时间记录 | GET /api/v1/timelogs | GET /api/v1/timelogs | ⚠️ 需适配 |
| 目标进度 | 无 | GET /api/v1/goals/{id}/progress | 🆕 新增 |
| 目标状态 | 无 | PATCH /api/v1/goals/{id}/status | 🆕 新增 |

---

## 五、时间估算

| 阶段 | 任务 | 预计时间 |
|------|------|----------|
| Phase 1 | 基础配置 | 30分钟 |
| Phase 2 | 认证对接 | 1小时 |
| Phase 3 | 核心业务 | 2小时 |
| Phase 4 | 报表功能 | 1小时 |
| Phase 5 | 测试优化 | 30分钟 |
| **总计** | | **5小时** |

---

## 六、风险与解决方案

| 风险 | 影响 | 解决方案 |
|------|------|----------|
| 数据库不兼容 | 数据丢失 | 使用新版 DB 或迁移脚本 |
| API 格式变化大 | 适配工作量大 | 分阶段适配 |
| UUID 性能 | 查询性能 | 考虑索引优化 |

---

## 七、下一步行动

1. **确认**: 使用新版数据库还是迁移旧数据?
2. **启动**: 从 Phase 1 开始部署新版后端
3. **适配**: 按计划逐步适配前端

---

*计划制定时间: 2026-03-04*
