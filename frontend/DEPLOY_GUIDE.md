# CrewAI 智能营销助手 - 部署指南

## 📁 项目结构

```
crewAIWithFlows/
├── backend/              # 后端 (FastAPI)
│   ├── main.py
│   ├── flows.py
│   ├── crews/
│   └── utils/
└── frontend/             # 前端 (React + Ant Design)
    ├── src/
    │   ├── App.jsx
    │   ├── main.jsx
    │   └── services/api.js
    ├── package.json
    └── vite.config.js
```

---

## 🚀 本地运行

### 1. 启动后端

```bash
cd crewAIWithFlows
pip install -r requirements.txt
python main.py
```

后端将在 `http://localhost:8012` 启动

### 2. 启动前端

```bash
cd frontend
npm install
npm run dev
```

前端将在 `http://localhost:3000` 启动

---

## 📤 上传到 GitHub

### 方案一：前后端在一个仓库

```bash
cd d:\Downloads\CrewAITest-main\crewAIWithFlows

# 初始化仓库
git init

# 创建 .gitignore
cat > .gitignore << EOF
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Node
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.pnpm-debug.log*
dist/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
EOF

# 提交代码
git add .
git commit -m "feat: 初始化 CrewAI 智能营销助手项目"

# 关联远程仓库
# 先在 GitHub 创建仓库: https://github.com/new
git remote add origin https://github.com/你的用户名/crewAIWithFlows.git
git branch -M main
git push -u origin main
```

### 方案二：前后端分离仓库

```bash
# 1. 后端仓库
cd crewAIWithFlows
git init
git add .
git commit -m "feat: 后端项目初始化"
git remote add origin https://github.com/你的用户名/crewAIWithFlows-backend.git
git branch -M main
git push -u origin main

# 2. 前端仓库
cd frontend
git init
git add .
git commit -m "feat: 前端项目初始化"
git remote add origin https://github.com/你的用户名/crewAIWithFlows-frontend.git
git branch -M main
git push -u origin main
```

---

## 🌐 使用 Vercel 部署前端（推荐）

1. 访问 [vercel.com](https://vercel.com/) 并登录
2. 点击 "Import Project"，导入你的 GitHub 仓库
3. Vercel 会自动检测 React 项目并部署
4. 部署后更新 `vite.config.js` 中的代理地址为你的后端地址

---

## 🐳 Docker 部署（可选）

创建 `docker-compose.yml`:

```yaml
version: '3.8'
services:
  backend:
    build:
      context: .
      dockerfile: Dockerfile.backend
    ports:
      - "8012:8012"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile.frontend
    ports:
      - "3000:3000"
    depends_on:
      - backend
```

---

## 📝 注意事项

1. 不要将 API Key 直接提交到 GitHub（使用环境变量）
2. 可以在项目根目录创建 `.env` 文件存储密钥
3. 前端生产环境部署时需要配置反向代理或使用 CORS

---

## 🎉 完成

现在你的项目已经准备好上传到 GitHub 并部署了！
