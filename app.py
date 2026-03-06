from flask import Flask, request, jsonify, render_template
from retriever import retrieve_chunks
from llm import call_llm

joker_app = Flask(__name__)

@joker_app.route("/")
def index():
    return render_template('index.html')

@joker_app.route("/chat", methods=['POST'])
def chat():
    data = request.json
    query = data.get("query", "")
    chat_history = data.get("chat_history", [])
    
    if not query:
        return jsonify({"error": "Query is empty"}), 400

    context = retrieve_chunks(query)

    prompt = f"Context:\n{context}\n\nQuestion: {query}"
    answer = call_llm(prompt, context, chat_history)

    return jsonify({"query": query, "answer": answer})

if __name__ == '__main__':
    joker_app.run(host='0.0.0.0', port=5000, debug=True)