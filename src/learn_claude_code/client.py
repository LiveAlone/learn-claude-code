#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'yaoqijun'
__mail__ = 'yaoqijunmail@foxmail.com'

'''
description: TODO
'''

import os
from openai import OpenAI

# os.environ["http_proxy"] = "http://127.0.0.1:9999"

client = OpenAI(
    api_key=os.environ.get("ANTHROPIC_AUTH_TOKEN"),
    base_url=os.environ.get("ANTHROPIC_BASE_URL"),
)

if __name__ == '__main__':
    try:
        response = client.chat.completions.create(
            model="gpt-5.5",  # 对应模型的名称
            messages=[
                {"role": "system", "content": "你是一个乐于助人的 AI 助手。"},
                {"role": "user", "content": "你好，请问你是谁？介绍一下你的模型名称和版本"}
            ],
        )
        # 打印回复内容
        print("AI 回复:", response.choices[0].message.content)
    except Exception as e:
        print(f"发生错误: {e}")
