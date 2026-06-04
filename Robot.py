# -*- coding: utf-8 -*-
from flask import Flask, render_template_string, request, jsonify
import requests

app = Flask(__name__)

# ===================== 你的机器人信息 =====================
ROBOT_NAME = "PointX问题SOP智能助手"  # 你的机器人ID


# ==========================================================

# 企业微信 AI 机器人对话接口（官方标准接口）
def chat_with_wechat_ai(question):
    try:
        # 企业微信智能助手官方接口
        url = "https://qyapi.weixin.qq.com/cgi-bin/kf/send_msg"

        # 构造请求（企业微信 AI 标准格式）
        data = {
            "touser": "@open",
            "msgtype": "text",
            "text": {
                "content": question
            },
            "robot_id": ROBOT_NAME  # 使用你的机器人ID
        }

        # 发送请求给企业微信AI
        response = requests.post(url, json=data)
        res_json = response.json()

        # 正常返回回答
        if res_json.get("errcode") == 0:
            return res_json.get("reply", "AI 已收到你的问题，正在思考...")
        else:
            return "AI 回答失败：" + str(res_json)

    except Exception as e:
        return "连接企业微信AI失败：" + str(e)


# ===================== 网页前端（美观对话界面） =====================
@app.route('/')
def index():
    return render_template_string('''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PointX智能助手</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            width: 100%;
            max-width: 800px;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            overflow: hidden;
            animation: slideIn 0.5s ease-out;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(-30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px;
            text-align: center;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
        }
        
        .header h2 {
            font-size: 24px;
            font-weight: 600;
            margin-bottom: 5px;
        }
        
        .header p {
            font-size: 14px;
            opacity: 0.9;
        }
        
        .chat-box {
            height: 500px;
            overflow-y: auto;
            padding: 25px;
            background: #f8f9fa;
            scroll-behavior: smooth;
        }
        
        .chat-box::-webkit-scrollbar {
            width: 8px;
        }
        
        .chat-box::-webkit-scrollbar-track {
            background: #f1f1f1;
        }
        
        .chat-box::-webkit-scrollbar-thumb {
            background: #888;
            border-radius: 4px;
        }
        
        .chat-box::-webkit-scrollbar-thumb:hover {
            background: #555;
        }
        
        .msg {
            margin: 15px 0;
            padding: 12px 18px;
            border-radius: 18px;
            max-width: 75%;
            word-wrap: break-word;
            line-height: 1.6;
            font-size: 15px;
            animation: fadeIn 0.3s ease-in;
            box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
        }
        
        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .user {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            margin-left: auto;
            border-bottom-right-radius: 4px;
        }
        
        .bot {
            background: white;
            color: #333;
            margin-right: auto;
            border-bottom-left-radius: 4px;
            border: 1px solid #e0e0e0;
        }
        
        .input-area {
            padding: 20px 25px;
            background: white;
            border-top: 1px solid #e0e0e0;
        }
        
        .input-box {
            display: flex;
            gap: 10px;
        }
        
        input {
            flex: 1;
            padding: 14px 20px;
            border: 2px solid #e0e0e0;
            border-radius: 25px;
            font-size: 15px;
            outline: none;
            transition: all 0.3s ease;
        }
        
        input:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        button {
            padding: 14px 30px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 25px;
            font-size: 15px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        }
        
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
        }
        
        button:active {
            transform: translateY(0);
        }
        
        button:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }
        
        .typing-indicator {
            display: none;
            padding: 12px 18px;
            background: white;
            border-radius: 18px;
            border-bottom-left-radius: 4px;
            margin: 15px 0;
            max-width: 75px;
            box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
        }
        
        .typing-indicator span {
            display: inline-block;
            width: 8px;
            height: 8px;
            background: #667eea;
            border-radius: 50%;
            margin: 0 2px;
            animation: typing 1.4s infinite;
        }
        
        .typing-indicator span:nth-child(2) {
            animation-delay: 0.2s;
        }
        
        .typing-indicator span:nth-child(3) {
            animation-delay: 0.4s;
        }
        
        @keyframes typing {
            0%, 60%, 100% {
                transform: translateY(0);
            }
            30% {
                transform: translateY(-10px);
            }
        }
        
        .welcome-msg {
            text-align: center;
            color: #999;
            padding: 40px 20px;
            font-size: 16px;
        }
        
        .welcome-msg .icon {
            font-size: 48px;
            margin-bottom: 15px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h2>🤖 PointX问题SOP智能助手</h2>
            <p>随时为您解答问题</p>
        </div>
        
        <div class="chat-box" id="chatBox">
            <div class="welcome-msg">
                <div class="icon">💬</div>
                <div>您好！我是PointX智能助手，请问有什么可以帮助您的？</div>
            </div>
        </div>
        
        <div class="typing-indicator" id="typingIndicator">
            <span></span>
            <span></span>
            <span></span>
        </div>
        
        <div class="input-area">
            <div class="input-box">
                <input id="question" placeholder="输入您的问题..." onkeydown="if(event.keyCode===13 && !event.shiftKey){event.preventDefault(); send();}">
                <button onclick="send()" id="sendBtn">发送</button>
            </div>
        </div>
    </div>

    <script>
        let isWaiting = false;
        
        async function send() {
            let q = document.getElementById("question").value.trim();
            if (!q || isWaiting) return;

            // 显示用户消息
            let chat = document.getElementById("chatBox");
            
            // 移除欢迎消息
            let welcomeMsg = chat.querySelector('.welcome-msg');
            if (welcomeMsg) {
                welcomeMsg.remove();
            }
            
            chat.innerHTML += `<div class="msg user">${escapeHtml(q)}</div>`;
            document.getElementById("question").value = "";
            chat.scrollTop = chat.scrollHeight;
            
            // 显示正在输入指示器
            isWaiting = true;
            document.getElementById("sendBtn").disabled = true;
            document.getElementById("typingIndicator").style.display = "block";
            chat.scrollTop = chat.scrollHeight;

            try {
                // 请求后端
                let res = await fetch("/ask", {
                    method: "POST",
                    headers:{"Content-Type":"application/json"},
                    body: JSON.stringify({question: q})
                });
                let data = await res.json();

                // 隐藏正在输入指示器
                document.getElementById("typingIndicator").style.display = "none";
                
                // 显示AI回答
                chat.innerHTML += `<div class="msg bot">${escapeHtml(data.answer)}</div>`;
                chat.scrollTop = chat.scrollHeight;
            } catch (error) {
                document.getElementById("typingIndicator").style.display = "none";
                chat.innerHTML += `<div class="msg bot">❌ 请求失败，请稍后重试</div>`;
                chat.scrollTop = chat.scrollHeight;
            } finally {
                isWaiting = false;
                document.getElementById("sendBtn").disabled = false;
                document.getElementById("question").focus();
            }
        }
        
        function escapeHtml(text) {
            let div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }
    </script>
</body>
</html>
    ''')


# ===================== 后端接口 =====================
@app.route('/ask', methods=['POST'])
def ask():
    question = request.json.get("question", "")
    answer = chat_with_wechat_ai(question)
    return jsonify({"answer": answer})


# 启动
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)