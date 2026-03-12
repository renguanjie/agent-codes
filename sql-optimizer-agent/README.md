# 🚀 SQL 优化智能体

基于 OpenAI SDK + 千问大模型的智能 SQL 调优分析工具。

## 技术栈

- **前端**: 原生 HTML + CSS + JavaScript
- **后端**: Flask + OpenAI SDK
- **大模型**: 阿里云千问 (Qwen-Max)

## 快速启动

### 1. 安装依赖

```bash
cd /Users/rgj/.openclaw/workspace/sql-optimizer-agent
pip3 install -r requirements.txt
```

### 2. 配置 API Key

编辑 `~/.zshrc`，添加有效的千问 API Key：

```bash
export DASHSCOPE_API_KEY="sk-你的有效 API_Key"
source ~/.zshrc
```

**获取 API Key**: https://bailian.console.aliyun.com/

### 3. 启动服务

```bash
python3 server.py
```

### 4. 访问界面

打开浏览器：**http://localhost:5002**

## 项目结构

```
sql-optimizer-agent/
├── index.html          # 前端页面（HTML+CSS+JS）
├── server.py           # Flask 后端 + OpenAI SDK 调用
├── requirements.txt    # Python 依赖
├── test_openai.py      # API 测试脚本
└── README.md          # 说明文档
```

## 功能特点

- ✅ 纯 HTML 界面，无需 Streamlit
- ✅ OpenAI SDK 调用，非 requests
- ✅ 左右分栏布局
- ✅ 实时分析显示
- ✅ 导出 TXT 报告
- ✅ 支持 8 种数据库类型

## API 配置

默认使用阿里云百炼兼容接口：

```python
client = OpenAI(
    api_key="sk-xxx",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)
```

## 常见问题

### API Key 无效

当前配置的 `sk-0a4d38746e854c3e99b00c6f70a5ff95` 已失效，需要：

1. 访问 https://bailian.console.aliyun.com/
2. 创建新的 API Key
3. 更新 `~/.zshrc` 中的 `DASHSCOPE_API_KEY`
4. 重启服务

### 端口被占用

修改 `server.py` 中的端口号：

```python
app.run(host='0.0.0.0', port=5002, debug=True)
```

---

*SQL 优化智能体 v2.0 | Powered by OpenAI SDK + Qwen-Max*
