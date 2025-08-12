from flask import Flask, request, jsonify
import yfinance as yf

app = Flask(__name__)

@app.route('/api/stock-data', methods=['GET'])
def stock_data():
    try:
        symbol = request.args.get('symbol')
        symbolSR = f"{symbol}.SR" 

        stock = yf.Ticker(symbolSR)
        history = stock.history(period="22d")
        if history.empty:
            return jsonify({'error': 'No data found'}), 404

        last_row = history.iloc[-1]
        open_price = float(last_row['Open'])
        close_price = float(last_row['Close'])
        avg_22 = float(history['Close'].mean())
        num_deals = int(last_row['Volume'])

        return jsonify({
            'open': open_price,
            'close': close_price,
            'avg_22': avg_22,
            'num_deals': num_deals
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True,port=5001)