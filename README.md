# Yahoo finance

A small web application using the [yfinance](https://pypi.org/project/yfinance/) lib to fetch ticker information within a range. Uses [flask](https://flask.palletsprojects.com/en/stable/) with caching. Calculates the stock variation based on closing prices.

## Run

To run as dev

1. python -m venv env
2. source env/bin/activate
3. pip install -r requirements.txt
4. python -m flask --app flaskr run --debug

To run in prod mode

1. docker compose up --build

## Example

Go to `http://127.0.0.1:5000/finance/?tickers=GOOG,AAPL&range=30`

Check values for google and apple stocks for the past 30 days.