import logging

from flask import Blueprint, render_template

logger = logging.getLogger(__name__)

error_bp = Blueprint('error', __name__)

@error_bp.app_errorhandler(403)
def forbidden_error(error):
    return render_template('403.html'), 403

@error_bp.app_errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@error_bp.app_errorhandler(500)
def internal_error(error):
    logger.exception("Unhandled exception", exc_info=error)
    return render_template('500.html'), 500