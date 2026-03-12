# 🔑 获取千问 API Key 详细步骤

## 问题

当前 API Key (`sk-0a4d38746e854c3e99b00c6f70a5ff95`) 已失效，需要获取新的有效密钥。

---

## 获取步骤

### 1️⃣ 访问阿里云百炼控制台

打开浏览器访问：
```
https://dashscope.console.aliyun.com/apiKey
```

### 2️⃣ 登录阿里云账号

- 使用你的阿里云账号登录
- 如果没有账号，需要先注册

### 3️⃣ 进入 API-KEY 管理

登录后，在左侧菜单找到：
- **API-KEY 管理** 或 **密钥管理**

### 4️⃣ 创建新的 API Key

1. 点击 **"创建新的 API-KEY"** 按钮
2. 系统会生成一个新的密钥（格式：`sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`）
3. **立即复制** 这个密钥（只显示一次！）

### 5️⃣ 配置到本地

编辑 `~/.zshrc` 文件：

```bash
nano ~/.zshrc
```

找到并更新这一行：

```bash
export DASHSCOPE_API_KEY="sk-你刚复制的新密钥"
```

保存后重新加载：

```bash
source ~/.zshrc
```

### 6️⃣ 验证配置

```bash
echo $DASHSCOPE_API_KEY
```

应该显示你刚配置的新密钥。

### 7️⃣ 测试 API

```bash
cd /Users/rgj/.openclaw/workspace/sql-optimizer-agent
python3 test_openai.py
```

如果显示分析结果，说明配置成功！

### 8️⃣ 重启服务

```bash
pkill -f server.py
python3 server.py
```

访问 http://localhost:5002 即可正常使用。

---

## 快速命令汇总

```bash
# 1. 获取新 Key 后更新配置
echo 'export DASHSCOPE_API_KEY="sk-新密钥"' >> ~/.zshrc

# 2. 重新加载
source ~/.zshrc

# 3. 验证
echo $DASHSCOPE_API_KEY

# 4. 测试 API
cd /Users/rgj/.openclaw/workspace/sql-optimizer-agent
python3 test_openai.py

# 5. 重启服务
pkill -f server.py
python3 server.py
```

---

## 常见问题

### 免费额度

- 新账号有免费额度
- 免费额度用完后自动转为按量付费
- 请及时关注余额

### 密钥安全

- ⚠️ 不要将 API Key 上传到 GitHub
- ⚠️ 不要分享给他人
- ✅ 已添加到 `.gitignore`

### 权限问题

如果创建失败，检查账号是否有：
- 百炼服务使用权限
- 足够的账户余额

---

*配置完成后，SQL 优化智能体即可正常工作！*
