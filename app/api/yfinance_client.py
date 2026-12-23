from datetime import datetime

import yfinance as yf


class SingleStockYFinance:
    def __init__(self, symbol: str) -> None:
        self.ticker = yf.Ticker(symbol.upper())

    def get_ticker_info(self):
        try:
            dvd_value = self.ticker.info["lastDividendValue"]
            dvd_date = datetime.fromtimestamp(self.ticker.info["lastDividendDate"])
            dvd_date_formatted = dvd_date.strftime("%Y-%m-%d")
            last_dvd = f"\nLast dvd: ${dvd_value}, {dvd_date_formatted}\n"
        except KeyError:
            last_dvd = f"\nNo DVD for {self.ticker.info['symbol']}"

        daily_prec_change = (
            (self.ticker.info["currentPrice"] - self.ticker.info["previousClose"])
            / self.ticker.info["previousClose"]
            * 100
        )
        basic_info = f"""${self.ticker.info['symbol']} {self.ticker.info['longName']}\n
        {self.ticker.info['longBusinessSummary']}\n
        Current Price: ${self.ticker.info['currentPrice']}, {round(daily_prec_change, 2)}%\n
        Market Cap: ${self.ticker.info['marketCap']:_}\n
        52 Week High: ${self.ticker.info['fiftyTwoWeekHigh']}\n
        52 Week Low: ${self.ticker.info['fiftyTwoWeekLow']}\n
        52 Change: ${round(self.ticker.info['52WeekChange']*100,2)}\n
        Volume: {self.ticker.info['volume']:_}\n
        Average Volume: {self.ticker.info['averageVolume']:_}"""

        return basic_info + last_dvd

    def get_ticker_momentum(self):

        hist_1mo = self.ticker.history(period="1mo").iloc[0]["Open"].round(2)
        hist_3mo = self.ticker.history(period="3mo").iloc[0]["Open"].round(2)
        hist_6mo = self.ticker.history(period="6mo").iloc[0]["Open"].round(2)
        hist_12mo = self.ticker.history(period="1y").iloc[0]["Open"].round(2)
        hist_YTD = self.ticker.history(period="ytd").iloc[0]["Open"].round(2)
        current_price = self.ticker.info["currentPrice"]
        momentum_msg = f"""{self.ticker.info['longName']} ${current_price}\nMomentum\n
            1 month return: {((current_price / hist_1mo - 1) * 100).round(2)}%\n
            3 months return: {((current_price / hist_3mo - 1) * 100).round(2)}%\n
            6 months return: {((current_price / hist_6mo - 1) * 100).round(2)}%\n
            12 months return: {((current_price / hist_12mo - 1) * 100).round(2)}%\n
            YTD return: {((current_price / hist_YTD - 1) * 100).round(2)}%\n
            50 day MA: ${self.ticker.info['fiftyDayAverage']}\n
            200 day MA: ${self.ticker.info['twoHundredDayAverage']}\n
            """

        return momentum_msg

    def get_ticker_news(self):
        news = yf.Search(self.ticker.ticker, news_count=3).news

        dates_published = []
        for i in range(3):
            dates_published.append(
                datetime.fromtimestamp(news[i]["providerPublishTime"]).strftime(
                    "%Y-%m-%d %H:%M"
                )
            )
        news_msg = ""
        for i, latest_news in enumerate(news):
            news_msg += f"""
                News for {self.ticker.info['longName']}:\n
                Title: {latest_news['title']}\n
                Time published: {dates_published[i]}\n
                Related tickers: {latest_news.get('relatedTickers', '')}\n
                News Type: {latest_news.get('type', '')}\n
                Link: {latest_news.get('link','')}\n
                ----------------------------------------
            """

        return news_msg


# s = SingleStockYFinance("AMKR")
# s.get_ticker_info()
# s.get_ticker_momentum()
# s.get_ticker_news()
