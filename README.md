# 🤖 Agent Codes - AI 智能体代码仓库

存放各类 AI Agent 应用的源代码和文档。

---

## 📦 已收录智能体

| 智能体名称 | 描述 | 技术栈 | 创建日期 | 状态 |
|-----------|------|--------|---------|------|
| [sql-optimizer-agent](./sql-optimizer-agent/) | SQL 优化智能体 - 基于千问大模型的 SQL 调优分析工具 | Flask + OpenAI SDK + HTML | 2026-03-12 | ✅ 运行中 |

---

## 📁 目录结构

```
agent-codes/
├── README.md                    # 本说明文件
├── sql-optimizer-agent/        # SQL 优化智能体
│   ├── index.html              # 前端页面
│   ├── server.py               # Flask 后端
│   ├── requirements.txt        # Python 依赖
│   └── README.md              # 智能体说明
└── ...                         # 更多智能体待添加
```

---

## 🚀 快速开始

### 运行智能体

每个智能体都有独立的 README 说明，一般步骤：

```bash
# 进入智能体目录
cd sql-optimizer-agent

# 安装依赖
pip3 install -r requirements.txt

# 配置环境变量（如需要）
export DASHSCOPE_API_KEY="sk-your-key"

# 启动服务
python3 server.py
```

### 添加新智能体

1. 在根目录创建新文件夹：`mkdir new-agent-name`
2. 将代码放入文件夹
3. 创建 README.md 说明
4. 更新本文件的智能体列表

---

## 📝 开发规范

### 命名规范

- 文件夹名：`小写 + 连字符` (如：`sql-optimizer-agent`)
- 智能体名：`中文名称 + 英文 slug`

### 必备文件

每个智能体应包含：

- ✅ `README.md` - 使用说明
- ✅ `requirements.txt` 或 `package.json` - 依赖列表
- ✅ `.gitignore` - 忽略文件配置
- ✅ 主程序文件

### 推荐配置

- ✅ 环境变量配置文件示例 (`.env.example`)
- ✅ 启动脚本 (`start.sh` 或 `run.py`)
- ✅ 测试脚本 (`test.py`)

---

## 🛠️ 技术栈

当前智能体使用的技术：

| 技术 | 用途 | 智能体 |
|------|------|--------|
| Flask | Python Web 框架 | sql-optimizer-agent |
| OpenAI SDK | 大模型 API 调用 | sql-optimizer-agent |
| HTML/CSS/JS | 前端界面 | sql-optimizer-agent |
| Streamlit | 快速 UI 原型 | (可选) |

---

## 📅 更新日志

### 2026-03-12

- ✅ 创建仓库
- ✅ 收录第一个智能体：SQL 优化智能体

---

## 🔗 相关链接

- GitHub: https://github.com/renguanjie/agent-codes
- 阿里云百炼：https://bailian.console.aliyun.com/
- OpenAI SDK 文档：https://platform.openai.com/docs

---

*Last Updated: 2026-03-12*
