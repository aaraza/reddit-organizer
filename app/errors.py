from flask import Blueprint, render_template

error_bp = Blueprint('error', __name__)

@error_bp.app_errorhandler(403)
def forbidden_error(error):
    return render_template('403.html'), 403

@error_bp.app_errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404