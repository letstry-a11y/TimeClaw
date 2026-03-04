# TimeTracker - 目标导向时间追踪系统

## 项目简介

一个完整的时间追踪系统，支持愿景管理、目标管理、时间记录和数据分析。

## 技术栈

- **后端**: Python FastAPI + SQLite
- **前端**: HTML5 + CSS3 + Vanilla JavaScript
- **数据库**: SQLite (无需配置)

## 快速启动

### 1. 启动后端

```bash
cd backend
pip3 install -r requirements.txt
python3 main.py
```

后端将在 http://localhost:8000 运行

### 2. 启动前端

直接用浏览器打开 `frontend/index.html`

或者使用简单HTTP服务器:

```bash
cd frontend
python3 -m http.server 3000
```

前端将在 http://localhost:3000 运行

## 功能列表

### 第一阶段 - 用户认证 + 愿景管理 ✅
- [x] 用户注册
- [x] 用户登录 (JWT)
- [x] 创建/查看/编辑/删除愿景
- [x] 愿景排序

### 第二阶段 - 目标管理 + 时间追踪 ✅
- [x] 创建年度/季度目标
- [x] 关联愿景
- [x] 打卡计时
- [x] 手动记录时间
- [x] 仪表盘统计

### 第三阶段 - 报表分析 (开发中)
- [ ] 愿景对齐报告
- [ ] 目标进度报告
- [ ] 周报/月报

## API 接口文档

启动后端后访问: http://localhost:8000/docs

### 认证接口
- `POST /register` - 注册用户
- `POST /token` - 登录获取Token
- `GET /me` - 获取当前用户

### 愿景接口
- `POST /visions` - 创建愿景
- `GET /visions` - 获取愿景列表
- `GET /visions/{id}` - 获取单个愿景
- `PUT /visions/{id}` - 更新愿景
- `DELETE /visions/{id}` - 删除愿景

### 目标接口
- `POST /goals` - 创建目标
- `GET /goals` - 获取目标列表
- `GET /goals/{id}` - 获取单个目标
- `PUT /goals/{id}` - 更新目标
- `DELETE /goals/{id}` - 删除目标

### 时间追踪接口
- `POST /timelogs` - 创建时间记录
- `GET /timelogs` - 获取时间记录列表
- `POST /timelogs/{id}/stop` - 停止计时

### 数据统计
- `GET /dashboard` - 获取仪表盘数据

## 测试账号

```
用户名: demo
密码: demo1234
```

## 项目结构

```
timetracker/
├── README.md
├── backend/
│   ├── main.py          # 后端主程序
│   ├── requirements.txt  # Python依赖
│   └── timetracker.db   # SQLite数据库
└── frontend/
    └── index.html       # 前端页面
```

## 部署

### 腾讯云Lighthouse部署

1. 购买Lighthouse服务器 (2核4G)
2. 使用应用模板安装OpenClaw
3. 上传项目文件
4. 运行后端和前端

## 许可证

MIT
