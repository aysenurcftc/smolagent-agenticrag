import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from flask import Flask, request, jsonify, render_template  # render_template_string replaced with render_template
from dotenv import load_dotenv
from src.config import Config
from src.loader import load_and_process_pdf
from src.vectorstore import create_faiss_vectorstore
from src.tool import SemanticRetrieverTool, FinalAnswerTool
from src.agent import create_agent
from src.utils import validate_environment, get_pdf_stats

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')

# Global variables
vector_store = None
agent = None
config = None
system_ready = False

def setup_system():
    global vector_store, agent, config, system_ready

    try:
        load_dotenv()
        validate_environment()
        config = Config()

        stats = get_pdf_stats(config.PDF_FOLDER)
        if stats['total_files'] == 0:
            raise RuntimeError(f"No PDFs found in {config.PDF_FOLDER}")

        docs_processed = load_and_process_pdf(config.PDF_FOLDER, config)
        vector_store = create_faiss_vectorstore(docs_processed, config)
        semantic_tool = SemanticRetrieverTool(vector_store, config.TOP_K_DOCUMENTS)
        final_answer_tool = FinalAnswerTool()
        agent = create_agent([semantic_tool, final_answer_tool], config)

        system_ready = True

    except Exception as e:
        system_ready = False
        raise

@app.route('/', methods=['GET', 'POST'])
def home():
    global agent, system_ready

    response = None
    error = None

    if request.method == 'POST':
        if not system_ready:
            error = "The system is not ready yet. Please wait a few seconds."
        else:
            question = request.form.get('question', '').strip()
            if question:
                try:
                    response = agent.run(question)
                except Exception as e:
                    error = "An error occurred while processing your question. Please try again."
            else:
                error = "Please enter a valid question."

    return render_template('index.html',
                           response=response,
                           error=error,
                           system_ready=system_ready)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "ok" if system_ready else "initializing",
        "system_ready": system_ready
    })

@app.route('/api/query', methods=['POST'])
def api_query():
    """API endpoint for programmatic queries"""
    global agent, system_ready

    if not system_ready:
        return jsonify({
            "error": "System not ready",
            "message": "The RAG system is still initializing"
        }), 503

    data = request.get_json()
    if not data or 'question' not in data:
        return jsonify({
            "error": "Invalid request",
            "message": "Question field is required"
        }), 400

    question = data['question'].strip()
    if not question:
        return jsonify({
            "error": "Empty question",
            "message": "Question cannot be empty"
        }), 400

    try:
        response = agent.run(question)
        return jsonify({
            "question": question,
            "response": response,
            "status": "success"
        })
    except Exception as e:
        return jsonify({
            "error": "Processing error",
            "message": "Failed to process the question"
        }), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    setup_system()
    # Environment variables
    debug_mode = os.environ.get('FLASK_ENV') == 'development'
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')

    app.run(host=host, port=port, debug=debug_mode, threaded=True)
