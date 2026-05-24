def compute_sma(series, window):
    """
    Compute the Simple Moving Average (SMA) over a given number of days.

    Parameters
    ----------
    series : pd.Series   A column of closing prices
    window : int         Number of days to average over (e.g. 5, 10, 20)

    Returns
    -------
    pd.Series   SMA values (first window-1 rows will be NaN — not enough history yet)
    """
    return series.rolling(window=window).mean()


def get_daily_return(close):
    """
    Calculate the daily percentage change in closing price.

    Formula: (today's close - yesterday's close) / yesterday's close * 100

    Parameters
    ----------
    close : pd.Series   A column of closing prices

    Returns
    -------
    pd.Series   Daily return as a percentage (first row will be NaN)
    """
    return close.pct_change() * 100
