import os
import subprocess
import pandas as pd
import yfinance as yf
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from pypfopt.efficient_frontier import EfficientFrontier
from pypfopt.expected_returns import mean_historical_return
from pypfopt.risk_models import sample_cov

app = Flask(__name__, static_folder='static')
CORS(app)

# ------------------- Run LSTM Batch Prediction -------------------
@app.route('/predict-lstm-batch', methods=['GET'])
def run_lstm_batch():
    try:
        result = subprocess.run(
            ['python', 'training/lstm_batch_predictor.py'],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            return jsonify({
                "message": "Batch LSTM prediction completed successfully.",
                "output": result.stdout
            })
        else:
            return jsonify({
                "error": "Prediction failed.",
                "details": result.stderr
            }), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ------------------- Optimize Portfolio -------------------
@app.route('/optimize-portfolio', methods=['POST'])
def optimize_portfolio():
    try:
        data = request.get_json(force=True)
        tickers = data.get('tickers', [
            'AAPL', 'GOOGL', 'MS', 'JNJ', 'HD',
            'COP', 'FDX', 'AMZN', 'META', 'TSLA',
            'PFE', 'NVDA', 'WMT', 'BAC', 'NFLX'
        ])
        advice = data.get('advice', '')
        market_mood = data.get('marketMood', 'Neutral')
        prediction_metrics = data.get('metrics', [])

        # Download stock data
        raw_data = yf.download(tickers, start="2022-01-01", end="2024-01-01", group_by='ticker', auto_adjust=False)

        if isinstance(raw_data.columns, pd.MultiIndex):
            valid_tickers = [ticker for ticker in tickers if ticker in raw_data.columns.get_level_values(0)]
            if not valid_tickers:
                return jsonify({"error": "No valid price data found for the selected tickers."}), 400
            price_data = pd.DataFrame({ticker: raw_data[ticker]['Close'] for ticker in valid_tickers})
        else:
            price_data = raw_data

        # Portfolio optimization
        mu = mean_historical_return(price_data)
        S = sample_cov(price_data)

        ef = EfficientFrontier(mu, S)
        weights = ef.max_sharpe()
        cleaned_weights = ef.clean_weights()

        expected_return, volatility, sharpe_ratio = ef.portfolio_performance(verbose=False)

        # Generate summary
        summary_parts = []

        if 'fear' in advice.lower():
            summary_parts.append("Markets show signs of fear — consider a conservative approach.")
        elif 'greed' in advice.lower():
            summary_parts.append("Investors are leaning towards greed — potential for growth-oriented investments.")

        if 'negative' in market_mood.lower():
            summary_parts.append("Market sentiment is negative — diversify with low-volatility stocks.")
        elif 'positive' in market_mood.lower():
            summary_parts.append("Sentiment is positive — aggressive portfolio strategies may perform well.")

        if prediction_metrics:
            bad_tickers = [m['Ticker'] for m in prediction_metrics if float(m.get('RMSE', 0)) > 10]
            if bad_tickers:
                summary_parts.append(f"⚠️ LSTM forecasts show high error for: {', '.join(bad_tickers)}.")
            else:
                summary_parts.append("✅ LSTM models indicate reliable forecasts across all selected stocks.")

        final_summary = " ".join(summary_parts)

        return jsonify({
            "recommended_allocations": cleaned_weights,
            "expected_return": expected_return,
            "volatility": volatility,
            "sharpe_ratio": sharpe_ratio,
            "summary": final_summary
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ------------------- Serve Static Plot -------------------
@app.route('/plot/<filename>', methods=['GET'])
def serve_plot(filename):
    return send_from_directory(app.static_folder, filename)

# ------------------- Prediction Metrics Endpoint -------------------
@app.route('/prediction-metrics', methods=['GET'])
def get_prediction_metrics():
    try:
        metrics_path = os.path.join('stock_plots', 'stock_prediction_errors.csv')
        df = pd.read_csv(metrics_path)
        return jsonify(df.to_dict(orient='records'))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ------------------- Run the Server -------------------
if __name__ == '__main__':
    app.run(port=5002)
