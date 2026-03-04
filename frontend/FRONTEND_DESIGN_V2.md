# TimeTracker 前端详细设计方案

**版本**: 2.0  
**日期**: 2026-03-04  
**技术栈**: Next.js 14 + Tailwind CSS + TypeScript + Zustand

---

## 目录

1. [项目概述](#1-项目概述)
2. [技术架构](#2-技术架构)
3. [页面详细设计](#3-页面详细设计)
4. [组件设计系统](#4-组件设计系统)
5. [数据流与状态管理](#5-数据流与状态管理)
6. [API接口规范](#6-api接口规范)
7. [国际化方案](#7-国际化方案)
8. [路由结构](#8-路由结构)
9. [类型定义](#9-类型定义)
10. [目录结构](#10-目录结构)
11. [后续开发计划](#11-后续开发计划)

---

## 1. 项目概述

### 1.1 产品定位
TimeTracker 是一款**目标导向的时间追踪系统**，帮助用户：
- 创建和管理人生愿景
- 将愿景拆解为年度/季度目标
- 记录时间投入，分析效率
- 生成数据报表，优化时间分配

### 1.2 核心用户流程
```
愿景 → 年度目标 → 季度目标 → 时间记录 → 数据分析
   ↓           ↓           ↓           ↓
  愿景管理    目标创建    计时/记录    报表分析
```

### 1.3 目标用户
- 个人效率爱好者
- 自由职业者
- 学生/终身学习者
- 需要时间管理的职场人士

---

## 2. 技术架构

### 2.1 技术栈详情

| 层级 | 技术选型 | 版本 | 说明 |
|------|----------|------|------|
| 框架 | Next.js | 14.x | App Router, Server Components |
| UI | Tailwind CSS | 3.x | 原子化CSS框架 |
| 语言 | TypeScript | 5.x | 类型安全 |
| 状态 | Zustand | 4.x | 轻量级状态管理 |
| HTTP | Axios | 1.x | 请求库 + 拦截器 |
| 表单 | React Hook Form | 7.x | 表单状态管理 |
| 验证 | Zod | 3.x | Schema验证 |
| 国际化 | i18next | 23.x | 多语言支持 |
| 图标 | Lucide React | 0.x | 图标库 |
| 提示 | React Hot Toast | 4.x | 轻量提示组件 |

### 2.2 项目架构图

```
┌─────────────────────────────────────────────────────────────┐
│                        Pages (Next.js)                      │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐      │
│  │  Login   │ │Dashboard │ │ Visions  │ │  Goals   │      │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘      │
│       │            │            │            │             │
├───────┴────────────┴────────────┴────────────┴─────────────┤
│                     Components Layer                         │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐             │
│  │    UI      │ │   Layout   │ │  Business  │             │
│  │ Components │ │ Components │ │ Components │             │
│  └────────────┘ └────────────┘ └────────────┘             │
├─────────────────────────────────────────────────────────────┤
│                      Hooks Layer                             │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                   │
│  │useVisions│ │ useGoals  │ │useTimelogs│                   │
│  └──────────┘ └──────────┘ └──────────┘                   │
├─────────────────────────────────────────────────────────────┤
│                       API Layer                              │
│  ┌──────────────────────────────────────────────────┐        │
│  │              Axios Instance + Interceptors       │        │
│  │  • Request: Add JWT Token                        │        │
│  │  • Response: Token Refresh                       │        │
│  └──────────────────────────────────────────────────┘        │
├─────────────────────────────────────────────────────────────┤
│                    State Layer (Zustand)                     │
│  ┌──────────┐ ┌──────────┐                                 │
│  │  Auth    │ │ Language  │                                 │
│  │  Store   │ │  Store   │                                 │
│  └──────────┘ └──────────┘                                 │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                      Backend (FastAPI)                       │
│                 http://111.229.215.126:8000                 │
└─────────────────────────────────────────────────────────────┘
```

### 2.3 状态管理架构

```
┌─────────────────────────────────────────────────────────────┐
│                    Global State (Zustand)                   │
│  ┌────────────────────┐  ┌────────────────────┐            │
│  │    AuthStore       │  │  LanguageStore      │            │
│  │ ─────────────────  │  │ ─────────────────  │            │
│  │ • accessToken      │  │ • locale           │            │
│  │ • refreshToken     │  │ • setLocale()      │            │
│  │ • user             │  │ • hasHydrated      │            │
│  │ • setTokens()      │  │                    │            │
│  │ • setUser()        │  │                    │            │
│  │ • logout()         │  │                    │            │
│  └────────────────────┘  └────────────────────┘            │
└─────────────────────────────────────────────────────────────┘
```

---

## 3. 页面详细设计

### 3.1 登录页 (/login)

#### 页面布局
```
┌─────────────────────────────────────────────────────────────┐
│  [Language Switcher]                    (右上角悬浮)        │
│                                                             │
│                    ┌───────────────────┐                   │
│                    │                   │                   │
│                    │      🕐            │                   │
│                    │    TimeTracker    │                   │
│                    │                   │                   │
│                    │  欢迎回来          │                   │
│                    │  登录你的账号      │                   │
│                    │                   │                   │
│                    │  [Email Input   ] │                   │
│                    │  [Password Input] │                   │
│                    │                   │                   │
│                    │  [  登 录  ]      │                   │
│                    │                   │                   │
│                    │  没有账号? 注册    │                   │
│                    └───────────────────┘                   │
│                                                             │
│              背景: 渐变蓝 (primary-50 → primary-100)        │
└─────────────────────────────────────────────────────────────┘
```

#### 组件规格

| 元素 | 样式 | 交互 |
|------|------|------|
| 语言切换器 | 右上角悬浮，白色背景 | 点击切换中/英文 |
| Logo图标 | 64x64, 圆形背景 primary-100, 图标 primary-600 | - |
| 标题 | 2xl, font-bold, gray-900 | - |
| 副标题 | base, gray-500, mt-1 | - |
| 输入框 | 全宽, rounded-lg, border-gray-300 | 聚焦: primary-500 |
| 登录按钮 | 全宽, primary-600, hover:primary-700 | loading时显示 spinner |
| 注册链接 | primary-600, hover:underline | 跳转 /register |

#### 表单验证规则
```typescript
const schema = z.object({
  email: z.string().email("请输入有效的邮箱地址"),
  password: z.string().min(1, "请输入密码"),
});
```

#### 错误处理
- 网络错误: 显示"网络错误，请稍后重试"
- 401错误: 显示"邮箱或密码错误"
- 其他: 显示后端返回的 detail

---

### 3.2 注册页 (/register)

#### 页面布局
```
┌─────────────────────────────────────────────────────────────┐
│  [Language Switcher]                                        │
│                                                             │
│                    ┌───────────────────┐                   │
│                    │      🕐            │                   │
│                    │    TimeTracker    │                   │
│                    │                   │                   │
│                    │  创建账号         │                   │
│                    │  开始你的时间管理  │                   │
│                    │                   │                   │
│                    │  [Email Input   ] │                   │
│                    │  [Username Input] │                   │
│                    │  [Password Input] │                   │
│                    │  [Confirm Password]                  │
│                    │                   │                   │
│                    │  [  注 册  ]      │                   │
│                    │                   │                   │
│                    │  已有账号? 登录    │                   │
│                    └───────────────────┘                   │
└─────────────────────────────────────────────────────────────┘
```

#### 表单验证规则
```typescript
const schema = z.object({
  email: z.string().email("请输入有效的邮箱地址"),
  username: z.string()
    .min(3, "用户名至少3个字符")
    .max(20, "用户名最多20个字符")
    .regex(/^[a-zA-Z0-9_]+$/, "只能包含字母、数字、下划线"),
  password: z.string()
    .min(8, "密码至少8个字符")
    .regex(/^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)/, "需包含大小写字母和数字"),
});
```

---

### 3.3 仪表盘 (/dashboard)

#### 页面布局
```
┌─────────────────────────────────────────────────────────────┐
│  [←]  TimeTracker                              [用户名] [退出]│
├──────────┬──────────────────────────────────────────────────┤
│          │  欢迎回来, 张三                                   │
│  📊 仪表盘│  2026年 Q1                                       │
│  🎯 愿景  │                                                  │
│  🚩 目标  │  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐              │
│  ⏱️ 追踪  │  │  3  │ │  5  │ │12.5h│ │ 45% │              │
│  📈 报表  │  │愿景 │ │目标 │ │本周 │ │进度 │              │
│          │  └─────┘ └─────┘ └─────┘ └─────┘              │
│  [EN/中]  │                                                  │
│  [退出]   │  ┌──────────────────────────────────┐            │
│          │  │ 🔴 正在进行中的计时              │            │
│          │  │   开始于 14:30        [查看详情] │            │
│          │  └──────────────────────────────────┘            │
│          │                                                  │
│          │  ┌─────────────┐  ┌─────────────┐               │
│          │  │ 本季度目标  │  │ 周分布      │               │
│          │  │ ─────────── │  │ ─────────── │               │
│          │  │ 🎯 学习前端 │  │ 周一  ████  │               │
│          │  │    45%      │  │ 周二  █████│               │
│          │  │ 🎯 健身    │  │ ...        │               │
│          │  │    30%      │  │             │               │
│          │  └─────────────┘  └─────────────┘               │
│          │                                                  │
│          │  ┌─────────────┐  ┌─────────────┐               │
│          │  │ 愿景概览    │  │ 本周TOP目标 │               │
│          │  │ ─────────── │  │ ─────────── │               │
│          │  │ 🔵 2026目标 │  │ 1. 学习前端 │               │
│          │  │ 🔴 财务自由 │  │ 2. 健身    │               │
│          │  └─────────────┘  └─────────────┘               │
└──────────┴──────────────────────────────────────────────────┘
```

#### 统计数据卡片

| 指标 | 图标颜色 | 说明 |
|------|----------|------|
| 愿景数量 | purple-600 | 当前用户愿景总数 |
| 季度目标 | blue-600 | 本季度目标数 |
| 本周投入 | green-600 | 本周记录的总小时数 |
| 平均进度 | orange-600 | 季度目标平均完成百分比 |

#### 状态颜色映射

| 状态 | 标签样式 | 说明 |
|------|----------|------|
| not_started | bg-gray-100 text-gray- |
| in_progress600 | 未开始 | bg-blue-100 text-blue-600 | 进行中 |
| completed | bg-green-100 text-green-600 | 已完成 |
| paused | bg-yellow-100 text-yellow-600 | 已暂停 |
| cancelled | bg-red-100 text-red-600 | 已取消 |

---

### 3.4 愿景管理 (/visions)

#### 页面布局
```
┌─────────────────────────────────────────────────────────────┐
│  [←]  TimeTracker                              [用户名] [退出]│
├──────────┬──────────────────────────────────────────────────┤
│          │  我的愿景                           [+ 添加愿景]  │
│  📊 仪表盘│                                                  │
│  🎯 愿景  │  ┌────────┐ ┌────────┐ ┌────────┐               │
│  🚩 目标  │  │ ●2026  │ │ ●财务  │ │ ●健康  │               │
│  ⏱️ 追踪  │  │ 目标   │ │ 自由   │ │        │               │
│  📈 报表  │  │        │ │        │ │        │               │
│          │  │ 5个目标 │ │ 3个目标 │ │ 2个目标 │               │
│  [EN/中]  │  └────────┘ └────────┘ └────────┘               │
│  [退出]   │                                                  │
│          │                                                  │
└──────────┴──────────────────────────────────────────────────┘
```

#### 愿景卡片组件

```typescript
interface VisionCardProps {
  vision: Vision;
  onEdit: (id: string) => void;
  onDelete: (id: string) => void;
  onClick: (id: string) => void;
}

// 卡片样式
// • 白色背景 rounded-xl shadow-sm border border-gray-100
// • 左侧 4px 宽度颜色条 (vision.color)
// • hover: shadow-md, cursor-pointer
```

#### 愿景创建/编辑弹窗

| 字段 | 类型 | 必填 | 验证规则 |
|------|------|------|----------|
| 标题 | Input | 是 | 1-50字符 |
| 描述 | Textarea | 否 | 0-500字符 |
| 目标年份 | Select | 否 | 2024-2030 |
| 颜色 | ColorPicker | 否 | 默认 #3b82f6 |

---

### 3.5 目标管理 (/goals)

#### 页面布局
```
┌─────────────────────────────────────────────────────────────┐
│  [←]  TimeTracker                              [用户名] [退出]│
├──────────┬──────────────────────────────────────────────────┤
│          │  目标管理                                        │
│  📊 仪表盘│         [2026年 ▼]  [Q1 ▼]  [+ 添加目标]        │
│  🎯 愿景  │                                                  │
│  🚩 目标  │  ▼ 年度目标                                      │
│  ⏱️ 追踪  │  ┌────────────────────────────────────────┐   │
│  📈 报表  │  │ 🎯 2026年目标                      [⋯] │   │
│          │  │    5个子目标 | 累计 120h                   │   │
│  [EN/中]  │  └────────────────────────────────────────┘   │
│  [退出]   │     ↳ Q1 学习前端 (45h/100h) ████████░░       │
│          │     ↳ Q1 健身计划 (30h/50h)  ██████░░░░         │
│          │     ↳ Q2 ...                                   │
│          │                                                  │
│          │  ▼ 年度目标 2                                    │
│          │  ┌────────────────────────────────────────┐       │
│          │  │ ...                                     │       │
│          │  └────────────────────────────────────────┘       │
└──────────┴──────────────────────────────────────────────────┘
```

#### 目标层级结构
```
年度目标 (Yearly Goal)
  ├── Q1 目标
  │   ├── 子目标1
  │   └── 子目标2
  ├── Q2 目标
  ├── Q3 目标
  └── Q4 目标
```

#### 目标创建表单字段

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| 标题 | Input | 是 | 目标名称 |
| 描述 | Textarea | 否 | 目标描述 |
| 目标类型 | Select | 是 | yearly / quarterly |
| 年份 | Select | 是 | 2024-2030 |
| 季度 | Select | 季度时必填 | Q1-Q4 |
| 关联愿景 | Select | 否 | 选择所属愿景 |
| 父目标 | Select | 否 | 选择父目标(季度目标) |
| 目标小时 | Number | 否 | 计划投入小时数 |
| 颜色 | ColorPicker | 否 | 自定义颜色 |

---

### 3.6 时间追踪 (/tracker)

#### 页面布局
```
┌─────────────────────────────────────────────────────────────┐
│  [←]  TimeTracker                              [用户名] [退出]│
├──────────┬──────────────────────────────────────────────────┤
│          │  时间追踪                                        │
│  📊 仪表盘│                                                  │
│  🎯 愿景  │  ┌────────────────────────────────────────┐     │
│  🚩 目标  │  │           00:45:32                      │     │
│  ⏱️ 追踪  │  │        [ 停止计时 ]    [选择目标 ▼]     │     │
│  📈 报表  │  └────────────────────────────────────────┘     │
│          │                                                  │
│  [EN/中]  │  [+ 手动添加]                                     │
│  [退出]   │                                                  │
│          │  ── 今日记录 ──                                   │
│          │  ┌────────────────────────────────────────┐        │
│          │  │ 🎯 学习前端    14:30-16:00  1.5h   [⋮]│        │
│          │  │ 🎯 健身        08:00-09:00  1.0h   [⋮]│        │
│          │  └────────────────────────────────────────┘        │
│          │                                                  │
│          │  ── 昨日记录 ──                                   │
│          │  ...                                             │
└──────────┴──────────────────────────────────────────────────┘
```

#### 计时器状态

| 状态 | 显示 | 按钮 |
|------|------|------|
| 未开始 | 00:00:00 | [开始计时] |
| 进行中 | 实时计数 | [停止计时] |

---

### 3.7 报表分析 (/reports)

#### 页面布局
```
┌─────────────────────────────────────────────────────────────┐
│  [←]  TimeTracker                              [用户名] [退出]│
├──────────┬──────────────────────────────────────────────────┤
│          │  报表分析    [周报 ▼]  [< 2026/03/01-03/07 >]    │
│  📊 仪表盘│                                                  │
│  🎯 愿景  │  总计: 35.5 小时                                 │
│  🚩 目标  │                                                  │
│  ⏱️ 追踪  │  ── 时间分布 ──                                  │
│  📈 报表  │  周一 ████████████████ 6.5h                     │
│          │  周二 ██████████████████ 8.0h                     │
│  [EN/中]  │  周三 ██████████████     5.5h                    │
│  [退出]   │  ...                                             │
│          │                                                  │
│          │  ── TOP 目标 ──                                  │
│          │  1. 学习前端    15.0h  42%                        │
│          │  2. 健身计划     8.0h  22%                        │
│          │  3. 阅读         5.5h  15%                        │
│          │                                                  │
│          │  ── 愿景对齐 ──                                    │
│          │  🔵 2026目标   20.0h  56%                         │
│          │  🔴 财务自由    8.0h  22%                         │
│          │  🟢 健康        7.5h  21%                         │
└──────────┴──────────────────────────────────────────────────┘
```

---

## 4. 组件设计系统

### 4.1 组件层级

```
src/components/
├── ui/                    # 基础UI组件 (可复用)
│   ├── Button.tsx
│   ├── Input.tsx
│   ├── Select.tsx
│   ├── Modal.tsx
│   ├── Card.tsx
│   ├── ProgressBar.tsx
│   ├── Badge.tsx
│   ├── Dropdown.tsx
│   ├── Skeleton.tsx
│   └── Toast.tsx
│
├── layout/                # 布局组件
│   ├── Sidebar.tsx
│   ├── Header.tsx
│   ├── DashboardLayout.tsx
│   └── AuthLayout.tsx
│
├── visions/               # 愿景相关组件
│   ├── VisionCard.tsx
│   ├── VisionForm.tsx
│   └── VisionList.tsx
│
├── goals/                 # 目标相关组件
│   ├── GoalCard.tsx
│   ├── GoalForm.tsx
│   ├── GoalTree.tsx
│   └── ProgressBar.tsx
│
├── tracker/               # 追踪相关组件
│   ├── Timer.tsx
│   ├── TimeLogList.tsx
│   └── TimeLogForm.tsx
│
└── reports/               # 报表组件
    ├── WeeklyChart.tsx
    ├── GoalProgress.tsx
    └── VisionAlignment.tsx
```

### 4.2 组件 Props 规范

#### Button 组件
```typescript
interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  /** 按钮变体 */
  variant?: 'primary' | 'secondary' | 'danger' | 'ghost' | 'outline';
  /** 按钮尺寸 */
  size?: 'sm' | 'md' | 'lg' | 'icon';
  /** 加载状态 */
  isLoading?: boolean;
  /** 左图标 */
  leftIcon?: React.ReactNode;
  /** 右图标 */
  rightIcon?: React.ReactNode;
}
```

#### Card 组件
```typescript
interface CardProps extends React.HTMLAttributes<HTMLDivElement> {
  /** 悬停效果 */
  hover?: boolean;
  /** 内边距 */
  padding?: 'none' | 'sm' | 'md' | 'lg';
}
```

#### Input 组件
```typescript
interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  /** 标签 */
  label?: string;
  /** 错误信息 */
  error?: string;
  /** 帮助文本 */
  helperText?: string;
  /** 左图标 */
  leftIcon?: React.ReactNode;
  /** 右图标 */
  rightIcon?: React.ReactNode;
}
```

### 4.3 设计令牌

#### 颜色系统
```typescript
const colors = {
  // 主色 (Blue)
  primary: {
    50: '#eff6ff',
    100: '#dbeafe',
    200: '#bfdbfe',
    300: '#93c5fd',
    400: '#60a5fa',
    500: '#3b82f6',  // 主色
    600: '#2563eb',
    700: '#1d4ed8',
    800: '#1e40af',
    900: '#1e3a8a',
  },
  
  // 功能色
  success: { 500: '#10b981', 600: '#059669' },
  warning: { 500: '#f59e0b', 600: '#d97706' },
  error:   { 500: '#ef4444', 600: '#dc2626' },
  info:    { 500: '#06b6d4', 600: '#0891b2' },
  
  // 中性色
  gray: {
    50: '#f9fafb',
    100: '#f3f4f6',
    200: '#e5e7eb',
    300: '#d1d5db',
    400: '#9ca3af',
    500: '#6b7280',
    600: '#4b5563',
    700: '#374151',
    800: '#1f2937',
    900: '#111827',
  },
};
```

#### 间距系统
```typescript
const spacing = {
  0: '0px',
  1: '4px',
  2: '8px',
  3: '12px',
  4: '16px',
  5: '20px',
  6: '24px',
  8: '32px',
  10: '40px',
  12: '48px',
  16: '64px',
};
```

#### 圆角系统
```typescript
const borderRadius = {
  none: '0px',
  sm: '4px',
  DEFAULT: '8px',
  md: '8px',
  lg: '12px',
  xl: '16px',
  '2xl': '20px',
  full: '9999px',
};
```

---

## 5. 数据流与状态管理

### 5.1 认证流程

```
┌──────────┐     ┌──────────┐     ┌──────────┐
│  Login   │────▶│  API     │────▶│  Store   │
│  Page    │     │  (JWT)   │     │  (Zustand)│
└──────────┘     └──────────┘     └──────────┘
                                    │
                                    ▼
                               ┌──────────┐
                               │  Local   │
                               │  Storage │
                               └──────────┘
```

### 5.2 Token 刷新机制

```typescript
// Axios 响应拦截器
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;
    
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;
      
      try {
        // 尝试刷新 token
        const response = await authApi.refreshToken(refreshToken);
        const { access_token, refresh_token } = response.data;
        
        // 更新 store
        useAuthStore.getState().setTokens(access_token, refresh_token);
        
        // 重试原请求
        originalRequest.headers.Authorization = `Bearer ${access_token}`;
        return api(originalRequest);
      } catch (refreshError) {
        // 刷新失败，登出
        useAuthStore.getState().logout();
        window.location.href = '/login';
      }
    }
    
    return Promise.reject(error);
  }
);
```

### 5.3 Store 定义

#### AuthStore
```typescript
interface AuthState {
  accessToken: string | null;
  refreshToken: string | null;
  user: User | null;
  
  // Actions
  setTokens: (access: string, refresh: string) => void;
  setUser: (user: User) => void;
  logout: () => void;
  
  // Computed
  isAuthenticated: boolean;
}
```

#### LanguageStore
```typescript
interface LanguageState {
  locale: 'zh-CN' | 'en-US';
  hasHydrated: boolean;
  
  // Actions
  setLocale: (locale: 'zh-CN' | 'en-US') => void;
  setHasHydrated: () => void;
}
```

---

## 6. API接口规范

### 6.1 认证接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/v1/auth/login | 登录 (form-data) |
| POST | /api/v1/auth/register | 注册 (JSON) |
| POST | /api/v1/auth/refresh | 刷新Token |
| GET | /api/v1/users/me | 获取当前用户 |

### 6.2 愿景接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/v1/visions | 获取愿景列表 |
| POST | /api/v1/visions | 创建愿景 |
| GET | /api/v1/visions/{id} | 获取单个愿景 |
| PUT | /api/v1/visions/{id} | 更新愿景 |
| DELETE | /api/v1/visions/{id} | 删除愿景 |

### 6.3 目标接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/v1/goals | 获取目标列表 (支持筛选) |
| POST | /api/v1/goals | 创建目标 |
| GET | /api/v1/goals/{id} | 获取单个目标 |
| PUT | /api/v1/goals/{id} | 更新目标 |
| DELETE | /api/v1/goals/{id} | 删除目标 |

### 6.4 时间记录接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/v1/timelogs | 获取时间记录 |
| POST | /api/v1/timelogs/start | 开始计时 |
| PATCH | /api/v1/timelogs/{id}/stop | 停止计时 |
| POST | /api/v1/timelogs | 手动添加记录 |
| GET | /api/v1/timelogs/current | 获取当前进行中的记录 |

### 6.5 报表接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/v1/reports/weekly | 周报 |
| GET | /api/v1/reports/vision-alignment | 愿景对齐报告 |
| GET | /api/v1/reports/goal-progress | 目标进度报告 |

---

## 7. 国际化方案

### 7.1 支持语言

| 代码 | 语言 | 地区 |
|------|------|------|
| zh-CN | 简体中文 | 中国 |
| en-US | English | 美国 |

### 7.2 翻译文件结构

```typescript
// zh-CN.ts
export default {
  common: {
    save: '保存',
    cancel: '取消',
    delete: '删除',
    edit: '编辑',
    create: '创建',
    loading: '加载中...',
  },
  auth: {
    login: '登录',
    register: '注册',
    email: '邮箱',
    password: '密码',
    welcomeBack: '欢迎回来',
  },
  nav: {
    dashboard: '仪表盘',
    visions: '愿景',
    goals: '目标',
    tracker: '时间追踪',
    reports: '报表分析',
    logout: '退出登录',
  },
  // ...更多
};
```

### 7.3 使用方式

```typescript
// 在组件中使用
const { t, locale } = useTranslation();

// 翻译 key
<h1>{t('auth.welcomeBack')}</h1>
```

---

## 8. 路由结构

```
/                           → 重定向 /dashboard
/login                      → 登录页
/register                   → 注册页
/dashboard                  → 仪表盘
/visions                    → 愿景列表
/visions/new                → 创建愿景
/visions/[id]               → 愿景详情
/visions/[id]/edit          → 编辑愿景
/goals                      → 目标列表
/goals/new                  → 创建目标
/goals/[id]                 → 目标详情
/goals/[id]/edit            → 编辑目标
/tracker                    → 时间追踪
/reports                    → 报表分析
/reports/weekly             → 周报
/reports/monthly            → 月报
```

---

## 9. 类型定义

### 9.1 核心类型

```typescript
// 用户
interface User {
  id: string;
  email: string;
  username: string;
  is_active: boolean;
  created_at: string;
}

// 令牌
interface Token {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

// 愿景
interface Vision {
  id: string;
  user_id: string;
  title: string;
  description?: string;
  target_year?: number;
  color?: string;
  icon?: string;
  sort_order: number;
  is_archived: boolean;
  created_at: string;
  updated_at: string;
}

// 目标
interface Goal {
  id: string;
  user_id: string;
  vision_id?: string;
  parent_id?: string;
  title: string;
  description?: string;
  goal_type: 'yearly' | 'quarterly';
  status: GoalStatus;
  year: number;
  quarter?: number;
  target_hours?: number;
  accumulated_hours: number;
  progress_percentage: number;
  sort_order: number;
  children?: Goal[];
}

// 时间记录
interface TimeLog {
  id: string;
  user_id: string;
  goal_id: string;
  log_type: 'clock_in' | 'manual' | 'planned';
  status?: 'pending' | 'completed' | 'not_completed';
  start_time: string;
  end_time?: string;
  duration_minutes?: number;
  note?: string;
  is_running: boolean;
}
```

---

## 10. 目录结构

```
frontend/
├── public/
│   └── ...                  # 静态资源
│
├── src/
│   ├── app/                 # Next.js App Router
│   │   ├── (auth)/          # 认证路由组
│   │   │   ├── login/
│   │   │   │   └── page.tsx
│   │   │   └── register/
│   │   │       └── page.tsx
│   │   │
│   │   ├── (dashboard)/     # 仪表盘路由组
│   │   │   ├── layout.tsx
│   │   │   ├── dashboard/
│   │   │   ├── visions/
│   │   │   ├── goals/
│   │   │   ├── tracker/
│   │   │   └── reports/
│   │   │
│   │   ├── globals.css
│   │   ├── layout.tsx
│   │   └── page.tsx
│   │
│   ├── components/
│   │   ├── ui/              # 基础UI组件
│   │   ├── layout/          # 布局组件
│   │   ├── visions/         # 愿景组件
│   │   ├── goals/           # 目标组件
│   │   ├── tracker/         # 追踪组件
│   │   └── reports/         # 报表组件
│   │
│   ├── hooks/               # 自定义Hooks
│   │   ├── useVisions.ts
│   │   ├── useGoals.ts
│   │   ├── useTimelogs.ts
│   │   └── useAuth.ts
│   │
│   ├── lib/                 # 工具库
│   │   ├── api.ts           # API封装
│   │   ├── utils.ts         # 工具函数
│   │   └── axios.ts         # Axios实例
│   │
│   ├── store/               # 状态管理
│   │   ├── auth.ts
│   │   └── language.ts
│   │
│   ├── i18n/                # 国际化
│   │   ├── config.ts
│   │   ├── index.ts
│   │   └── locales/
│   │       ├── zh-CN.ts
│   │       └── en-US.ts
│   │
│   ├── types/               # 类型定义
│   │   └── index.ts
│   │
│   └── messages/            # 翻译消息
│       ├── zh-CN.json
│       └── en-US.json
│
├── package.json
├── next.config.js
├── tailwind.config.ts
├── tsconfig.json
└── .env.local
```

---

## 11. 后续开发计划

### Phase 1: 基础功能完善
- [ ] 表单验证优化
- [ ] 错误边界处理
- [ ] 加载状态优化
- [ ] 空状态设计

### Phase 2: UI/UX 提升
- [ ] 暗色模式支持
- [ ] 动画效果增强
- [ ] 响应式布局优化
- [ ] 移动端适配

### Phase 3: 功能增强
- [ ] 拖拽排序
- [ ] 快捷键支持
- [ ] 数据导出 (Excel/CSV)
- [ ] 番茄钟模式
- [ ] 数据可视化图表

### Phase 4: 性能优化
- [ ] 路由懒加载
- [ ] 组件代码分割
- [ ]