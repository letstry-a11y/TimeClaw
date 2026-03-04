# TimeTracker 前端设计需求与方案文档

## 一、项目概述

### 1.1 技术栈
- **框架**: Next.js 14 (App Router)
- **UI框架**: Tailwind CSS + shadcn/ui 风格组件
- **状态管理**: Zustand
- **国际化**: i18next (中英文双语)
- **图标**: Lucide React
- **后端通信**: REST API (FastAPI)

### 1.2 项目结构
```
frontend/src/
├── app/                    # Next.js App Router
│   ├── (auth)/            # 认证路由组
│   │   ├── login/         # 登录页
│   │   └── register/      # 注册页
│   ├── (dashboard)/       # 仪表盘路由组
│   │   ├── layout.tsx     # 仪表盘布局(含侧边栏)
│   │   ├── dashboard/     # 首页
│   │   ├── visions/       # 愿景管理
│   │   ├── goals/         # 目标管理
│   │   ├── tracker/       # 时间追踪
│   │   └── reports/       # 报表分析
│   ├── globals.css        # 全局样式
│   └── layout.tsx         # 根布局
├── components/
│   ├── ui/               # 基础UI组件
│   │   ├── Button.tsx
│   │   ├── Card.tsx
│   │   ├── Input.tsx
│   │   ├── Modal.tsx
│   │   ├── ProgressBar.tsx
│   │   └── Select.tsx
│   ├── layout/            # 布局组件
│   │   ├── DashboardLayout.tsx
│   │   └── Sidebar.tsx
│   ├── Timer.tsx          # 计时器组件
│   └── LanguageSwitcher.tsx
├── hooks/                 # 自定义Hooks
│   ├── useVisions.ts
│   ├── useGoals.ts
│   └── useTimelogs.ts
├── lib/                   # 工具函数
│   ├── api.ts            # API封装
│   └── utils.ts          # 工具函数
├── store/                 # 状态管理
│   └── auth.ts           # 认证状态
├── i18n/                  # 国际化
│   ├── config.ts
│   ├── locales/
│   │   ├── zh-CN.ts
│   │   └── en-US.ts
│   └── ...
└── types/                 # TypeScript类型
    └── index.ts
```

---

## 二、页面设计分析

### 2.1 登录页 (Login)
**当前实现**:
- 渐变背景 (from-primary-50 to-primary-100)
- 居中卡片布局
- Logo + 欢迎文字
- 邮箱/密码输入框
- 登录按钮 (loading状态)
- 注册链接
- 语言切换器

**设计风格**:
- 现代化简约风格
- 圆角卡片 (rounded-xl)
- 主色调: Primary Blue (#3b82f6)
- 响应式设计

### 2.2 注册页 (Register)
- 与登录页风格一致
- 额外字段: 用户名
- 密码强度要求提示

### 2.3 仪表盘 (Dashboard)
**当前实现**:
- 顶部: 欢迎语 + 当前年份/季度
- 快捷统计卡片 (4列网格):
  - 愿景数量 (紫色)
  - 季度目标数 (蓝色)
  - 本周投入时长 (绿色)
  - 平均进度 (橙色)
- 进行中的计时提示卡片 (绿色脉冲动画)
- 双列布局:
  - 本季度目标列表 (进度条)
  - 周分布图表
  - 愿景概览
  - 本周TOP目标

### 2.4 愿景管理 (Visions)
- 愿景卡片网格展示
- 颜色标记
- 拖拽排序
- 创建/编辑/删除弹窗

### 2.5 目标管理 (Goals)
- 年度目标 + 季度目标层级展示
- 进度条显示
- 状态标签 (not_started/in_progress/completed/paused)
- 目标与愿景关联

### 2.6 时间追踪 (Tracker)
- 开始/停止计时按钮
- 当前进行中的计时显示
- 时间记录列表
- 手动添加记录

### 2.7 报表分析 (Reports)
- 周报/月报视图
- 时间分布图表
- 目标对齐报告
- 数据可视化

### 2.8 侧边栏 (Sidebar)
- 可折叠设计 (w-64 / w-16)
- 导航项:
  - 仪表盘
  - 愿景
  - 目标
  - 追踪
  - 报表
- 用户信息展示
- 退出登录
- 语言切换

---

## 三、设计系统规范

### 3.1 色彩系统
```css
/* 主色调 - Primary Blue */
primary-50: #eff6ff
primary-100: #dbeafe
primary-200: #bfdbfe
primary-300: #93c5fd
primary-400: #60a5fa
primary-500: #3b82f6  /* 主色 */
primary-600: #2563eb
primary-700: #1d4ed8
primary-800: #1e40af
primary-900: #1e3a8a

/* 功能色 */
purple-600: 愿景相关
blue-600: 目标相关
green-600: 时间/成功相关
orange-600: 进度/警告相关
red-600: 危险/删除相关

/* 中性色 */
gray-50 ~ gray-900: 文本、边框、背景
```

### 3.2 间距系统
```css
/* 基于 4px 网格 */
space-1: 4px
space-2: 8px
space-3: 12px
space-4: 16px
space-6: 24px
space-8: 32px
```

### 3.3 圆角系统
```css
rounded-lg: 8px      /* 按钮、输入框 */
rounded-xl: 12px      /* 卡片 */
rounded-full: 9999px  /* 圆形图标 */
```

### 3.4 阴影系统
```css
shadow-sm: 0 1px 2px rgba(0,0,0,0.05)
shadow-md: 0 4px 6px rgba(0,0,0,0.1)
shadow-lg: 0 10px 15px rgba(0,0,0,0.1)
```

### 3.5 字体系统
```css
/* 字体栈 */
font-sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif

/* 字号 */
text-xs: 12px    /* 辅助文本 */
text-sm: 14px    /* 次要文本 */
text-base: 16px  /* 正文 */
text-lg: 18px    /* 小标题 */
text-xl: 20px    /* 标题 */
text-2xl: 24px   /* 大标题 */
```

---

## 四、组件清单

### 4.1 基础UI组件 (src/components/ui/)
| 组件 | 用途 | Props |
|------|------|-------|
| Button | 按钮 | variant, size, isLoading, disabled |
| Card | 卡片容器 | className, children |
| Input | 输入框 | id, label, type, error, placeholder |
| Modal | 弹窗 | isOpen, onClose, title, children |
| ProgressBar | 进度条 | value, size, showLabel |
| Select | 下拉选择 | options, value, onChange |

### 4.2 业务组件
| 组件 | 用途 |
|------|------|
| Sidebar | 侧边栏导航 |
| DashboardLayout | 仪表盘布局 |
| Timer | 计时器组件 |
| LanguageSwitcher | 语言切换器 |

---

## 五、国际化

### 5.1 支持语言
- 中文 (zh-CN) - 默认
- 英文 (en-US)

### 5.2 翻译内容
- 导航菜单
- 表单标签
- 按钮文本
- 提示信息
- 错误消息
- 状态标签

---

## 六、后续优化建议

### 6.1 UI/UX优化
1. **暗色模式** - 支持系统/手动切换
2. **动画效果** - 页面过渡、列表入场、按钮反馈
3. **骨架屏** - 数据加载时显示
4. **响应式优化** - 移动端适配
5. **空状态设计** - 数据为空时的友好提示

### 6.2 功能增强
1. **拖拽排序** - 愿景/目标排序
2. **快捷键** - 常用操作键盘快捷键
3. **数据导出** - Excel/CSV 导出
4. **番茄钟** - 专注计时模式
5. **数据统计图表** - ECharts/Chart.js 可视化

### 6.3 性能优化
1. **路由懒加载** - 减少首屏加载
2. **图片优化** - Next.js Image 组件
3. **API缓存** - React Query / SWR
4. **代码分割** - 动态导入

### 6.4 移动端适配
1. **底部导航栏** - 移动端侧边栏改底部
2. **手势操作** - 滑动返回、拖拽
3. **PWA支持** - 添加到主屏幕
4. **离线支持** - Service Worker缓存

---

## 七、开发规范

### 7.1 命名规范
- 组件: PascalCase (e.g., DashboardLayout)
- 文件: kebab-case (e.g., login-page.tsx)
- CSS类: Tailwind utilities + 自定义
- 变量/函数: camelCase

### 7.2 代码组织
- 组件放在 components/ui 或 components/features
- Hooks 统一在 hooks/ 目录
- API 相关在 lib/api.ts
- 类型定义在 types/index.ts

### 7.3 状态管理
- 简单状态: useState
- 全局认证状态: Zustand store
- 服务端数据: React Query / SWR (推荐)

---

## 八、部署说明

### 8.1 开发环境
```bash
npm install
npm run dev
# 访问 http://localhost:3000
```

### 8.2 生产环境
```bash
npm run build
npm start
# 或使用 Vercel 部署
```

### 8.3 环境变量
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

*文档版本: 1.0*
*创建时间: 2026-03-04*
