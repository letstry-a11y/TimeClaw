#!/usr/bin/env python3
import re

with open('/root/.openclaw/workspace/timetracker/frontend/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. 替换 :root CSS变量定义
old_vars = ':root { --primary: #3B82F6; --primary-dark: #2563EB; --danger: #EF4444; --success: #10B981; --gray: #6B7280; --bg: #f5f5f5; }'
new_vars = ''':root {
            --primary: #3B82F6;
            --primary-dark: #2563EB;
            --primary-light: #60A5FA;
            --danger: #EF4444;
            --danger-dark: #DC2626;
            --success: #10B981;
            --success-dark: #059669;
            --warning: #F59E0B;
            --gray-50: #F9FAFB;
            --gray-100: #F3F4F6;
            --gray-200: #E5E7EB;
            --gray-300: #D1D5DB;
            --gray-400: #9CA3AF;
            --gray-500: #6B7280;
            --gray-600: #4B5563;
            --gray-700: #374151;
            --gray-800: #1F2937;
            --gray-900: #111827;
            --bg: #f5f5f5;
            --bg-card: #FFFFFF;
            --text-primary: #1F2937;
            --text-secondary: #6B7280;
            --text-muted: #9CA3AF;
            --border: #E5E7EB;
            --shadow-sm: 0 1px 2px rgba(0,0,0,0.05);
            --shadow: 0 1px 3px rgba(0,0,0,0.1);
            --shadow-md: 0 4px 6px rgba(0,0,0,0.1);
            --shadow-lg: 0 10px 15px rgba(0,0,0,0.1);
            --radius-sm: 6px;
            --radius: 8px;
            --radius-lg: 12px;
            --radius-xl: 16px;
            --font-sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
        }
        
        @media (prefers-color-scheme: dark) {
            :root {
                --bg: #111827;
                --bg-card: #1F2937;
                --text-primary: #F9FAFB;
                --text-secondary: #D1D5DB;
                --text-muted: #9CA3AF;
                --border: #374151;
            }
        }
        
        .dark {
            --bg: #111827;
            --bg-card: #1F2937;
            --text-primary: #F9FAFB;
            --text-secondary: #D1D5DB;
            --text-muted: #9CA3AF;
            --border: #374151;
        }'''

content = content.replace(old_vars, new_vars)

# 2. 替换 body
content = content.replace(
    "body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: var(--bg); }",
    '''body { 
            font-family: var(--font-sans); 
            background: var(--bg); 
            color: var(--text-primary);
            line-height: 1.6;
            transition: background-color 0.3s, color 0.3s;
        }'''
)

# 3. 替换登录框
content = content.replace(
    '.login-box { background: white; padding: 40px; border-radius: 12px; box-shadow: 0 4px 20px rgba(0,0,0,0.1); width: 100%; max-width: 360px; }',
    '.login-box { background: var(--bg-card); padding: 40px; border-radius: var(--radius-xl); box-shadow: var(--shadow-lg); width: 100%; max-width: 360px; transition: background-color 0.3s; }'
)

# 4. 登录标题
content = content.replace(
    '.login-box h1 { text-align: center; margin-bottom: 30px; color: #333; }',
    '.login-box h1 { text-align: center; margin-bottom: 30px; color: var(--text-primary); font-size: 28px; font-weight: 700; letter-spacing: -0.5px; }'
)

# 5. 表单输入
content = content.replace(
    '.form-group input { width: 100%; padding: 12px; border: 1px solid #ddd; border-radius: 8px; font-size: 14px; }',
    '''.form-group input { 
            width: 100%; 
            padding: 12px; 
            border: 2px solid var(--border); 
            border-radius: var(--radius); 
            font-size: 14px; 
            background: var(--bg-card);
            color: var(--text-primary);
            transition: border-color 0.2s, box-shadow 0.2s;
        }
        .form-group input:focus { 
            outline: none; 
            border-color: var(--primary); 
            box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15);
        }'''
)

# 6. header
content = content.replace(
    '.header { background: white; padding: 12px 16px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; }',
    '.header { background: var(--bg-card); padding: 12px 16px; box-shadow: var(--shadow); display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; transition: background-color 0.3s; }'
)

# 7. header h1
content = content.replace(
    '.header h1 { font-size: 18px; color: #333; }',
    '.header h1 { font-size: 20px; color: var(--text-primary); font-weight: 700; }'
)

# 8. stat-card
content = content.replace(
    '.stat-card { background: white; padding: 16px; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.06); }',
    '.stat-card { background: var(--bg-card); padding: 16px; border-radius: var(--radius-lg); box-shadow: var(--shadow); transition: all 0.3s; }'
)

# 9. list
content = content.replace(
    '.list { background: white; border-radius: 12px; overflow: hidden; box-shadow: 0 2px 8px rgba(0,0,0,0.06); margin-bottom: 16px; }',
    '.list { background: var(--bg-card); border-radius: var(--radius-lg); overflow: hidden; box-shadow: var(--shadow); margin-bottom: 16px; transition: background-color 0.3s; }'
)

# 10. tab
content = content.replace(
    '.tab { padding: 10px 16px; background: white; border: none; border-radius: 8px; cursor: pointer; font-size: 13px; color: #666; white-space: nowrap; flex-shrink: 0; }',
    '.tab { padding: 10px 16px; background: var(--bg-card); border: none; border-radius: var(--radius); cursor: pointer; font-size: 13px; color: var(--text-secondary); white-space: nowrap; flex-shrink: 0; font-weight: 500; }'
)

# 11. item-title
content = content.replace(
    '.item-title { font-weight: 500; color: #333; font-size: 15px; }',
    '.item-title { font-weight: 600; color: var(--text-primary); font-size: 15px; }'
)

# 12. modal-content
content = content.replace(
    '.modal-content { background: white; padding: 24px; border-radius: 16px 16px 0 0; width: 100%; max-height: 85vh; overflow-y: auto; animation: slideUp 0.3s ease; }',
    '.modal-content { background: var(--bg-card); padding: 24px; border-radius: var(--radius-xl) var(--radius-xl) 0 0; width: 100%; max-height: 85vh; overflow-y: auto; animation: slideUp 0.3s ease; transition: background-color 0.3s; }'
)

# 13. modal h2
content = content.replace(
    '.modal h2 { margin-bottom: 20px; font-size: 18px; }',
    '.modal h2 { margin-bottom: 20px; font-size: 20px; font-weight: 600; color: var(--text-primary); }'
)

# 14. modal inputs
content = content.replace(
    '.modal .form-group input, .modal .form-group select, .modal .form-group textarea { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 6px; font-size: 14px; }',
    '''.modal .form-group input, .modal .form-group select, .modal .form-group textarea { 
            width: 100%; padding: 12px; border: 2px solid var(--border); border-radius: var(--radius); font-size: 14px; 
            background: var(--bg-card); color: var(--text-primary); transition: border-color 0.2s, box-shadow 0.2s;
        }
        .modal .form-group input:focus, .modal .form-group select:focus, .modal .form-group textarea:focus {
            outline: none; border-color: var(--primary); box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15);
        }'''
)

# 15. loading-overlay
content = content.replace(
    '.loading-overlay { position: fixed; top: 0; left: 0; right: 0; bottom: 0; background: rgba(255,255,255,0.8); display: flex; align-items: center; justify-content: center; z-index: 9999; }',
    '.loading-overlay { position: fixed; top: 0; left: 0; right: 0; bottom: 0; background: rgba(0,0,0,0.6); display: flex; align-items: center; justify-content: center; z-index: 9999; }'
)

# 16. 添加空状态和主题切换CSS
extra_css = '''
        
        .empty-state { text-align: center; padding: 40px 20px; color: var(--text-muted); }
        .empty-state p { font-size: 14px; margin-bottom: 16px; }
        
        .theme-toggle {
            background: none; border: none; cursor: pointer; padding: 8px; border-radius: var(--radius);
            color: var(--text-secondary); transition: all 0.2s;
        }
        .theme-toggle:hover { background: var(--gray-100); color: var(--text-primary); }'''

content = content.replace('    </style>', extra_css + '\n    </style>')

# 17. 添加主题切换按钮
content = content.replace(
    '<span id="userName"></span>',
    '<button class="theme-toggle" onclick="toggleTheme()" title="切换主题">🌓</button>\n                <span id="userName"></span>'
)

# 18. 替换空的list内容
content = content.replace(
    '<div class="list-item">暂无愿景，点击添加</div>',
    '<div class="empty-state"><p>暂无愿景</p><button class="btn btn-primary" onclick="showVisionModal()">+ 添加第一个愿景</button></div>'
)
content = content.replace(
    '<div class="list-item">暂无目标，点击添加</div>',
    '<div class="empty-state"><p>暂无目标</p><button class="btn btn-primary" onclick="showGoalModal()">+ 添加第一个目标</button></div>'
)

# 19. 添加JS函数 - 在initTheme前添加
js_code = '''
        
        function toggleTheme() {
            document.body.classList.toggle('dark');
            localStorage.setItem('theme', document.body.classList.contains('dark') ? 'dark' : 'light');
        }
        
        function initTheme() {
            const savedTheme = localStorage.getItem('theme');
            if (savedTheme === 'dark') document.body.classList.add('dark');
            else if (savedTheme === 'light') document.body.classList.remove('dark');
        }'''
        
content = content.replace('function showApp()', js_code + '\n        function showApp()')

# 20. 修改初始化调用
content = content.replace(
    'if (token) {\n            showApp();\n        }',
    'initTheme();\n        if (token) {\n            showApp();\n        }'
)

with open('/root/.openclaw/workspace/timetracker/frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Optimization complete!')
