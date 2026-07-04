```markdown
This README explains each step performed in `main.ipynb` (notebook) used for news sentiment analysis and basic stock indicator analysis.

1. Environment setup
   - Import sys and Path; add the parent project directory to sys.path so `src` modules can be imported.

2. Basic imports and data loader
   - Import numpy, pandas, matplotlib, and load_data helper (if available).

3. Load raw news data
   - Read `raw_analyst_ratings.csv` into a DataFrame `df`.
   - Create `headline_length` by computing character length of the headline column and show descriptive statistics.

4. Missing values and publisher counts
   - Minimal NA check and compute publisher article counts via `value_counts()`.
   - Plot top publishers (bar chart) to visualize which sources publish most headlines.

5. Date parsing and trends
   - Convert `date` column to datetime (coerce errors) and create `date_only` (date part).
   - Compute `news_trend` as counts per `date_only`, plot time series, and identify top spike dates.

6. Spike inspection
   - Print sample headlines for top spike dates to inspect content driving spikes.

7. Text cleaning and keyword extraction
   - Import and reload `src.clean_text`, apply `clean_text` to headlines into `headline_clean`.
   - Use sklearn's CountVectorizer (2-3 ngrams, top 20) to find frequent multiword keywords.

8. Time series plotting of news volume
   - Group by `date_only` for daily counts and plot the series. Identify spikes using mean+2\*std threshold and print sample headlines on spike dates.

9. Publishing time analysis
   - Extract publication hour from `date` into `hourly`, count by hour and plot hourly distribution.

10. Publisher domain analysis
    - Extract email-like domains from publisher strings, count domains, and plot domain publication counts.

11. Load stock price data
    - Read multiple CSVs (AAPL, AMZN, GOOG, META, NVDA), tag with `stock` identifiers, concat into `df_all` and inspect missing values.

12. Technical indicators
    - Compute SMA (20) and EMA (20) per stock.
    - Compute RSI (14) per stock using TA-Lib and label RSI signals (overbought/oversold/neutral).
    - Compute MACD (12,26,9) per stock and store MACD, MACD_signal, MACD_hist columns.

13. Plotting indicators
    - Plot MACD and histogram for AAPL; plot closing price with SMA/EMA overlays.

14. Returns and volatility
    - Compute daily percentage change (`daily_return` / `daily_pct_change`), cumulative returns, and 20-day rolling volatility per stock.

15. Composite visualizations
    - Create multi-panel plots showing price, RSI, MACD, and mark RSI-based buy/sell signals on the price chart.

16. Align news to trading days
    - Build a sorted array of trading days from `df_all['Date']`, convert news `date_only` to numpy date array, and use `np.searchsorted` to align each news date to the next available trading day. Store as `aligned_trade_date`.

17. Sentiment analysis with VADER
    - Download VADER lexicon and initialize SentimentIntensityAnalyzer.
    - Use cleaned headlines when available; compute VADER polarity scores per headline and extract compound, neg, neu, pos scores.
    - Aggregate daily (by `aligned_trade_date`) mean compound score as `daily_vader_compound` and merge into `df_all` by trade_date.

18. Daily stock returns
    - Compute `daily_pct_change` per stock (percentage change of Close) for correlation analysis.

19. Aggregate sentiment per stock-date and correlate
    - Group news by `stock` and aligned trade date to compute `avg_daily_sentiment` per stock/day.
    - Merge sentiment with stock returns, drop NA rows, compute Pearson correlation between avg daily sentiment and daily % change.
    - Plot scatter of avg sentiment vs daily % change and report correlation.

20. Sentiment categories and average returns
    - Classify days into 'positive', 'neutral', 'negative' using thresholds on avg sentiment (>0.05, <-0.05), compute mean return per category, and plot a bar chart.

21. Interpretation and limitations
    - Provide a short summary computing a strength label for the correlation and list common limitations (correlation vs causation, timing/lag effects, aggregation noise, coverage bias, sentiment measurement error).

Notes and suggestions - Many plotting lines in the notebook set titles/labels by assignment (e.g., plt.title = ...) instead of calling functions; consider using plt.title('...') and plt.show() for correct behavior. - Ensure TA-Lib is installed and available; alternatively use pandas/numpy for indicator calculations if TA-Lib is not installed.
```
