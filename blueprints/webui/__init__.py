from flask import Blueprint

webui_bp = Blueprint(
    'webui',
    __name__,
    template_folder='templates'
)

from . import routes 