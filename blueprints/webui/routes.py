from . import webui_bp
from flask import render_template

@webui_bp.route('/')
def index():
    return render_template('index.html')

@webui_bp.route('/personas')
def personas():
    return render_template('personas.html')

@webui_bp.route('/conteudos')
def conteudos():
    return render_template('conteudos.html')

@webui_bp.route('/comunidade')
def comunidade():
    return render_template('comunidade.html')