#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SQL 优化智能体 - Flask 后端服务器
使用 OpenAI SDK 调用千问大模型
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from openai import OpenAI
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# 配置 OpenAI 客户端（兼容千问 API）
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY", "sk-0a4d38746e854c3e99b00c6f70a5ff95"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)


@app.route('/')
def index():
    """返回前端页面"""
    return send_from_directory('.', 'index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    """分析 SQL 优化"""
    try:
        data = request.json
        db_type = data.get('db_type', 'MySQL')
        table_schema = data.get('table_schema', '')
        target_sql = data.get('target_sql', '')
        prompt = data.get('prompt', '')

        if not table_schema or not target_sql:
            return jsonify({
                'success': False,
                'error': '表结构和 SQL 语句不能为空'
            }), 400

        # 调用千问大模型
        response = client.chat.completions.create(
            model="qwen-max",
            messages=[
                {
                    "role": "system",
                    "content": "你是一位专业的数据库性能优化专家，擅长 SQL 调优、索引优化、查询重写。请用专业、清晰的方式提供优化建议。"
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=4000
        )

        result = response.choices[0].message.content

        return jsonify({
            'success': True,
            'result': result,
            'timestamp': datetime.now().isoformat()
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    print("=" * 60)
    print("🚀 SQL 优化智能体 - 后端服务")
    print("=" * 60)
    print("📍 访问地址：http://localhost:5000")
    print("📡 API 端点：POST /analyze")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5002, debug=True)
