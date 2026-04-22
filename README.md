\# Binance Futures Demo Trading Bot



\## Setup Steps

1\. Install Python 3.x

2\. Install dependencies:

&#x20;  pip install -r requirements.txt

3\. Set API credentials:

&#x20;  set BINANCE\_API\_KEY=your\_api\_key

&#x20;  set BINANCE\_API\_SECRET=your\_secret\_key



\## How to Run



\### Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001



\### Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 85000



\### Stop-Market Order (Bonus)

python cli.py --symbol BTCUSDT --side BUY --type STOP\_MARKET --quantity 0.001 --stop-price 25000



\## Assumptions

\- Uses Binance Futures Demo API (demo-fapi.binance.com)

\- LIMIT orders use GTC (Good Till Cancel)

\- API credentials set via environment variables or entered manually

