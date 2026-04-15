from flask import *
from sqlalchemy.exc import *
from datetime import datetime
from app.services.livro_service import *

livro_bp = Blueprint('livro', __name__, url_prefix='/livros')

@livro_bp.route('/',methods=['POST','GET'])
def create_and_select_livro():
    if request.method == 'POST':
        try:
            livro = request.json
            result = LivroService.create(livro)
            return jsonify({
                    "message": f"{result}",
                    "data": None,
                    "timestamp": datetime.today().strftime("%d-%m-%Y - %H:%M:%S")
                }), 201
        except Exception as e:
            return jsonify({
                    "message": f"{e}",
                    "data": None,
                    "timestamp": datetime.today().strftime("%d-%m-%Y - %H:%M:%S")
                }), 500
    
    if request.method == 'GET':
        try:
            field = request.args.to_dict()

            if field:
                result = LivroService.find_by_fields(field)
                return jsonify({
                    "message": f"{result}",
                    "data": None,
                    "timestamp": datetime.today().strftime("%d-%m-%Y - %H:%M:%S")
                }), 201
            
            result = LivroService.find_all()
            return jsonify({
                    "message": "Alunos cadastrados no sistema:",
                    "data": f"{result}",
                    "timestamp": datetime.today().strftime("%d-%m-%Y - %H:%M:%S")
                }), 200
        
        except Exception as e:
            return jsonify({
                    "message": f"{e}",
                    "data": None,
                    "timestamp": datetime.today().strftime("%d-%m-%Y - %H:%M:%S")
                }), 500

