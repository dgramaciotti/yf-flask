import logging
import os
from flask import (
    Blueprint,
    jsonify,
    render_template,
    request,
    abort
)

from flaskr.api import yf
from . import cache

bp = Blueprint('finance', __name__, url_prefix='/finance')

@bp.route('/')
@cache.cached(query_string=True, timeout=86400)
def register():
    range = request.args.get("range")
    if not range:
        range = yf.DEFAULT_DAY_RANGE
    try:
        range = int(range)
        if range < 0:
            raise ValueError("Range must be a positive number")
    except:
        abort(400, description="Invalid range value")

    tickers = request.args.get("tickers")

    if not tickers:
        tickers = yf.DEFAULT_TICKERS
    else:
        try:
            tickers = tickers.split(',')
        except:
            abort(400, description="Invalid ticker value")


    graph_data = yf.fetch_yf_data(tickers=tickers, range=range)
    if graph_data is None or graph_data.empty:
        abort(400, description="No data for tickers/range.")
    json = yf.export_to_json(graph_data)

    normalized = yf.normalize_prices(graph_data)

    last_row = normalized.iloc[-1]
    final_variations = [
        {
            "ticker": t, 
            "variation": float(last_row[t]), 
            "type": "positive" if last_row[t] > 0 else "negative"
        }
        for t in normalized.columns
    ]

    return render_template('finance.html', graph_data=json, final_variations=final_variations, range=range)

@bp.errorhandler(Exception)
def handle_finance_errors(e):
    from werkzeug.exceptions import HTTPException
    if isinstance(e, HTTPException):
        code = e.code
        description = e.description
    else:
        code = 500
        description = "An unexpected error occurred."

    logging.exception(f"Finance route error: {e}")

    return jsonify(error=description), code