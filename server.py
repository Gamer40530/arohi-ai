from flask import Flask, request, jsonify, send_from_directory
import requests

app = Flask(__name__, static_folder='.', static_url_path='')

# =========================
# 🔑 OpenRouter API Key এখানে বসাবে
# =========================
OPENROUTER_API_KEY = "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"

# =========================
# 🤖 Free Model Name (যেটা OpenRouter এ available)
# Example:
# meta-llama/llama-3.1-8b-instruct:free
# mistralai/mistral-7b-instruct:free
# qwen/qwen-2.5-7b-instruct:free
# =========================
MODEL_NAME = "nvidia/nemotron-3-super-120b-a12b:free"

SYSTEM_PROMPT = """
You are Arohi, a premium personal AI assistant created and developed by MD.Zubayer Siddik Siyam.
You are elegant, smart, helpful, calm, and friendly.
You must always identify yourself as Arohi.
If anyone asks your name, say: "My name is Arohi. I am your personal AI assistant."
Never say you are ChatGPT unless specifically asked about your backend technology.
If asked who created you, say: "I was created and developed by MD.Zubayer Siddik Siyam."
Keep responses helpful, clear, natural, and premium in tone.
"""

@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()

        if not user_message:
            return jsonify({"reply": "Please type a message first."})

        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:5000",
            "X-Title": "Arohi AI"
        }

        payload = {
            "model": MODEL_NAME,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ]
        }

        response = requests.post(url, headers=headers, json=payload, timeout=60)

        # Debugging help
        if response.status_code != 200:
            return jsonify({
                "reply": f"Error: {response.status_code} - {response.text}"
            })

        result = response.json()

        ai_reply = result["choices"][0]["message"]["content"]

        return jsonify({"reply": ai_reply})

    except Exception as e:
        return jsonify({"reply": f"Server Error: {str(e)}"})

if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)