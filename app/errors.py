from flask import Blueprint, render_template

error_bp = Blueprint('error', __name__)

@error_bp.app_errorhandler(403)
def forbidden_error(error):
    return render_template('403.html'), 403