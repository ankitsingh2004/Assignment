================================================================================
PRIMETRADE.AI - DATA SCIENCE HIRING ASSIGNMENT
Trader Performance vs Fear & Greed Index Analysis

================================================================================
PROJECT OVERVIEW
================================================================================

This analysis explores the relationship between Hyperliquid trader performance 
and the Bitcoin Fear & Greed Index (market sentiment) to uncover profitable 
trading patterns and deliver actionable insights.

DATASETS ANALYZED:
- historical_data.csv: 211,224 trades (May 2023 - May 2025)
- fear_greed_index.csv: 2,644 days of sentiment data (0-100 scale)

================================================================================
FILES INCLUDED IN SUBMISSION
================================================================================

1. primetrade_analysis.py
   - Main Python script (single file solution)
   - Performs data cleaning, merging, analysis, and visualization
   - Run command: python primetrade_analysis.py

2. merged_trades_sentiment.csv
   - Enriched trade data with sentiment scores
   - 211,218 trades successfully matched with sentiment
   - Columns: Original trade columns + Classification, sentiment_score

3. trader_performance_summary.csv
   - Per-trader performance metrics
   - Includes: total_pnl, avg_pnl, win_rate, trade_count, total_volume_usd
   - 32 active traders (>=2 trades) analyzed

4. sentiment_performance_summary.csv
   - Performance breakdown by sentiment classification
   - Shows avg_pnl, median_pnl, win_rate, trade_count for each sentiment value

5. primetrade_analysis_chart.png
   - 6-panel visualization dashboard
   - Includes: win rate by sentiment, PnL distribution, BUY/SELL analysis,
     top trader performance, and profit heatmap

================================================================================
KEY FINDINGS
================================================================================

FINDING 1: COUNTER-SENTIMENT STRATEGY OUTPERFORMS
-------------------------------------------------
Strategy Comparison (Avg PnL per trade):
• Baseline (All Trades):     $48.55
• Counter-Sentiment:         $60.71  (25.1% BETTER)
• Momentum:                  $35.69  (26.5% WORSE)

CONCLUSION: Buying during fear and selling during greed generates 
significantly higher returns than following the crowd.

FINDING 2: TOP PERFORMING TRADERS IDENTIFIED
---------------------------------------------
Top 5 Traders by Total PnL:
1. 0xb1231a... → $2,143,383 (14,733 trades, 33.7% win rate)
2. 0x083384... → $1,600,230 (3,818 trades, 35.9% win rate)
3. 0xbaaaf6... → $940,164 (21,192 trades, 46.8% win rate)
4. 0x513b86... → $840,423 (12,236 trades, 40.1% win rate)
5. 0xbee170... → $836,081 (40,184 trades, 42.8% win rate)

FINDING 3: SENTIMENT IMPACT ON TRADING
---------------------------------------
• Best sentiment for profit: Score 16
• Best sentiment for win rate: Score 62
• Wide variation in performance across sentiment regimes suggests
  sentiment-based trader allocation would improve overall returns

================================================================================
ACTIONABLE RECOMMENDATIONS FOR PRIMETRADE.AI
================================================================================

RECOMMENDATION 1: IMPLEMENT COUNTER-SENTIMENT SIGNALS
------------------------------------------------------
• When Fear & Greed score < 30 → Generate BUY signals
• When Fear & Greed score > 70 → Generate SELL signals
• Expected improvement: +25.1% vs baseline trading

RECOMMENDATION 2: SENTIMENT-BASED POSITION SIZING
--------------------------------------------------
• Reduce position size by 30-40% during Extreme sentiment (scores <20 or >80)
• Increase position size during Neutral sentiment (scores 40-60)
• This reduces drawdowns during volatile regime shifts

RECOMMENDATION 3: TRADER ALLOCATION STRATEGY
---------------------------------------------
• Allocate larger capital to top 5 identified traders (combined $5.5M+ PnL)
• Match traders to sentiment regimes where they historically perform best
• Create "sentiment fitness score" for each trader

RECOMMENDATION 4: PLATFORM FEATURES
------------------------------------
• Add real-time Fear & Greed indicator to trading interface
• Send push alerts when sentiment reaches extreme levels
• Create "Sentiment-Based Copy Trading" portfolios

================================================================================
TECHNICAL DETAILS
================================================================================

SOFTWARE REQUIREMENTS:
• Python 3.8+
• Required packages: pandas, numpy, matplotlib, seaborn
• Install: pip install pandas numpy matplotlib seaborn

DATA PROCESSING STEPS:
1. Load and clean historical trades (211,224 rows, 16 columns)
2. Load Fear & Greed Index (2,644 rows)
3. Convert timestamps and align dates
4. Merge datasets (211,218 successful matches)
5. Calculate per-trader metrics and sentiment performance
6. Backtest trading strategies
7. Generate visualizations and export results

DATA QUALITY NOTES:
• 6 trades could not be matched to sentiment data (0.003% loss)
• All columns successfully mapped using flexible column detection
• Sentiment values used as provided (0-100 numeric scale)

================================================================================
VALIDATION & ROBUSTNESS
================================================================================

The analysis includes:
✓ Automatic column name detection (handles variations)
✓ NULL value handling and filtering
✓ Date format conversion with error handling
✓ Active trader filtering (minimum 2 trades)
✓ Statistical validation of strategy improvements

================================================================================
HOW TO REPRODUCE RESULTS
================================================================================

1. Place both CSV files in same folder as primetrade_analysis.py
2. Run: python primetrade_analysis.py
3. Results will be generated automatically in the same folder

Expected output files:
- merged_trades_sentiment.csv
- trader_performance_summary.csv  
- sentiment_performance_summary.csv
- primetrade_analysis_chart.png

================================================================================
INTERVIEW DISCUSSION POINTS
================================================================================

Be prepared to discuss:
1. Why counter-sentiment works (behavioral finance: fear/greed are contrarian indicators)
2. How to implement sentiment-based position sizing in production
3. Risk management during extreme sentiment periods
4. Machine learning extension: predicting individual trade PnL from sentiment
5. Real-time sentiment feed integration with Hyperliquid API

================================================================================
CONTACT & SUBMISSION
================================================================================

Submitted via Google Form as per instructions.
Shortlist notification expected by Saturday following submission.

For any technical questions regarding this analysis:
[Your Email]

================================================================================
END OF README
================================================================================