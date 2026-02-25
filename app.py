from flask import Flask, request, jsonify
from flask_cors import CORS
from knowledge_base import KnowledgeBase

app = Flask(__name__)
CORS(app)

kb = KnowledgeBase()

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({'error': 'Mensagem vazia'}), 400
        
        response = kb.find_answer(user_message)
        
        return jsonify({'response': response})
    
    except Exception as e:
        print(f"Erro: {str(e)}")
        return jsonify({
            'response': 'Desculpe, ocorreu um erro ao processar sua pergunta.'
        }), 500

@app.route('/api/topics', methods=['GET'])
def topics():
    return jsonify({'topics': kb.get_topics_list()})

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    print("🚀 Assistente Virtual iniciada!")
    print("📚 Base de conhecimento carregada com sucesso")
    print("🌐 API rodando em: http://localhost:5001")
    app.run(debug=True, port=5001)
