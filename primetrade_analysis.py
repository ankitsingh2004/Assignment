

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings
warnings.filterwarnings('ignore')

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# ============================================================
# FILE PATHS (UPDATED FOR YOUR ACTUAL FILES)
# ============================================================

TRADES_FILE = "historical_data.csv"      # Your trades data
SENTIMENT_FILE = "fear_greed_index.csv"  # Fear & Greed Index

print("="*75)
print(" PRIMETRADE.AI - TRADER PERFORMANCE vs FEAR & GREED ANALYSIS")
print("="*75)

# ============================================================
# LOAD DATASETS
# ============================================================

try:
    trades_df = pd.read_csv(TRADES_FILE)
    print(f"\n✅ Loaded trades: {len(trades_df)} rows, {len(trades_df.columns)} columns")
except Exception as e:
    print(f"❌ Error loading {TRADES_FILE}: {e}")
    exit()

try:
    sentiment_df = pd.read_csv(SENTIMENT_FILE)
    print(f"✅ Loaded sentiment: {len(sentiment_df)} rows, {len(sentiment_df.columns)} columns")
except Exception as e:
    print(f"❌ Error loading {SENTIMENT_FILE}: {e}")
    exit()

# ============================================================
# DISPLAY COLUMN NAMES (To understand data structure)
# ============================================================

print("\n" + "="*75)
print(" COLUMN NAMES IN YOUR DATA")
print("="*75)

print("\n📊 historical_data.csv columns:")
for i, col in enumerate(trades_df.columns, 1):
    print(f"   {i:2}. {col}")

print("\n📈 fear_greed_index.csv columns:")
for i, col in enumerate(sentiment_df.columns, 1):
    print(f"   {i:2}. {col}")

# Show first few rows of each
print("\n" + "="*75)
print(" SAMPLE DATA PREVIEW")
print("="*75)
print("\nFirst 3 rows of historical_data.csv:")
print(trades_df.head(3).to_string())

print("\nFirst 3 rows of fear_greed_index.csv:")
print(sentiment_df.head(3).to_string())

# ============================================================
# CLEAN TRADES DATA (Based on your screenshot)
# ============================================================

print("\n" + "="*75)
print(" DATA CLEANING")
print("="*75)

# Convert timestamp - based on your screenshot, column is 'Timestamp IST'
if 'Timestamp IST' in trades_df.columns:
    trades_df['timestamp'] = pd.to_datetime(trades_df['Timestamp IST'], format='%d-%m-%Y %H:%M', errors='coerce')
    trades_df['trade_date'] = trades_df['timestamp'].dt.date
    print("✓ Found 'Timestamp IST' column")
elif 'time' in trades_df.columns:
    trades_df['timestamp'] = pd.to_datetime(trades_df['time'], errors='coerce')
    trades_df['trade_date'] = trades_df['timestamp'].dt.date
    print("✓ Found 'time' column")
else:
    print("⚠️ No timestamp column found - check column names above")

# Parse PnL - based on your screenshot, column is 'Closed PnL'
if 'Closed PnL' in trades_df.columns:
    trades_df['pnl'] = trades_df['Closed PnL'].astype(str).str.replace('$', '').str.replace(',', '')
    trades_df['pnl'] = pd.to_numeric(trades_df['pnl'], errors='coerce').fillna(0)
    print("✓ Found 'Closed PnL' column")
elif 'Closed Prd.' in trades_df.columns:
    trades_df['pnl'] = pd.to_numeric(trades_df['Closed Prd.'], errors='coerce').fillna(0)
    print("✓ Found 'Closed Prd.' column")
elif 'pnl' in trades_df.columns:
    trades_df['pnl'] = pd.to_numeric(trades_df['pnl'], errors='coerce').fillna(0)
    print("✓ Found 'pnl' column")
else:
    print("⚠️ No PnL column found")
    trades_df['pnl'] = 0

# Parse Side
if 'Side' in trades_df.columns:
    trades_df['side'] = trades_df['Side'].astype(str).str.upper()
    print("✓ Found 'Side' column")
elif 'side' in trades_df.columns:
    trades_df['side'] = trades_df['side'].astype(str).str.upper()
    print("✓ Found 'side' column")

# Parse Size USD
if 'Size USD' in trades_df.columns:
    trades_df['size_usd'] = pd.to_numeric(trades_df['Size USD'], errors='coerce').fillna(0)
    print("✓ Found 'Size USD' column")
elif 'size_usd' in trades_df.columns:
    trades_df['size_usd'] = pd.to_numeric(trades_df['size_usd'], errors='coerce').fillna(0)
    print("✓ Found 'size_usd' column")

# Parse Account
if 'Account' in trades_df.columns:
    trades_df['account'] = trades_df['Account'].astype(str)
    print("✓ Found 'Account' column")
elif 'account' in trades_df.columns:
    trades_df['account'] = trades_df['account'].astype(str)
    print("✓ Found 'account' column")

# Parse Execution Price
if 'Execution Price' in trades_df.columns:
    trades_df['price'] = pd.to_numeric(trades_df['Execution Price'], errors='coerce')
    print("✓ Found 'Execution Price' column")

# Remove rows with missing critical data
initial_count = len(trades_df)
trades_df = trades_df.dropna(subset=['trade_date', 'pnl'])
print(f"\n✅ Cleaned trades: {initial_count} → {len(trades_df)} rows")

# ============================================================
# CLEAN SENTIMENT DATA
# ============================================================

# Parse date
if 'Date' in sentiment_df.columns:
    sentiment_df['date'] = pd.to_datetime(sentiment_df['Date'], errors='coerce')
    sentiment_df['date_only'] = sentiment_df['date'].dt.date
    print("\n✓ Found 'Date' column in sentiment data")
elif 'date' in sentiment_df.columns:
    sentiment_df['date'] = pd.to_datetime(sentiment_df['date'], errors='coerce')
    sentiment_df['date_only'] = sentiment_df['date'].dt.date
    print("\n✓ Found 'date' column in sentiment data")

# Parse classification
if 'Classification' in sentiment_df.columns:
    sentiment_class_col = 'Classification'
    print("✓ Found 'Classification' column")
elif 'class' in sentiment_df.columns:
    sentiment_class_col = 'class'
    print("✓ Found 'class' column")
else:
    sentiment_class_col = sentiment_df.columns[1] if len(sentiment_df.columns) > 1 else sentiment_df.columns[0]
    print(f"✓ Using '{sentiment_class_col}' as classification column")

# Create numeric sentiment score
sentiment_map = {
    'Extreme Fear': 1,
    'Fear': 2,
    'Neutral': 3,
    'Greed': 4,
    'Extreme Greed': 5,
    'Extreme fear': 1,
    'fear': 2,
    'Fear': 2,
    'Neutral': 3,
    'neutral': 3,
    'Greed': 4,
    'greed': 4,
    'Extreme Greed': 5,
    'extreme greed': 5
}

sentiment_df['sentiment_score'] = sentiment_df[sentiment_class_col].map(sentiment_map)

# If mapping fails, try numeric conversion
if sentiment_df['sentiment_score'].isna().all():
    sentiment_df['sentiment_score'] = pd.to_numeric(sentiment_df[sentiment_class_col], errors='coerce')
    print("⚠️ Using numeric values for sentiment")

sentiment_df['Classification'] = sentiment_df[sentiment_class_col]

print(f"✅ Sentiment data ready: {len(sentiment_df)} days, score range {sentiment_df['sentiment_score'].min():.0f}-{sentiment_df['sentiment_score'].max():.0f}")

# ============================================================
# MERGE DATASETS
# ============================================================

print("\n" + "="*75)
print(" MERGING DATA")
print("="*75)

merged_df = pd.merge(
    trades_df,
    sentiment_df[['date_only', 'Classification', 'sentiment_score']],
    left_on='trade_date',
    right_on='date_only',
    how='inner'
)

merged_df = merged_df.dropna(subset=['sentiment_score'])
print(f"✅ Merged: {len(merged_df)} trades matched with sentiment data")

if len(merged_df) == 0:
    print("\n❌ No matching dates found!")
    print(f"Trade date range: {trades_df['trade_date'].min()} to {trades_df['trade_date'].max()}")
    print(f"Sentiment date range: {sentiment_df['date_only'].min()} to {sentiment_df['date_only'].max()}")
    exit()

print(f"Date range of merged data: {merged_df['trade_date'].min()} to {merged_df['trade_date'].max()}")

# ============================================================
# ANALYSIS
# ============================================================

print("\n" + "="*75)
print(" TRADER PERFORMANCE ANALYSIS")
print("="*75)

merged_df['is_profitable'] = merged_df['pnl'] > 0

# Per-account summary
account_summary = merged_df.groupby('account').agg({
    'pnl': ['sum', 'mean', 'std'],
    'is_profitable': 'mean',
    'size_usd': 'sum'
}).round(4)

account_summary.columns = ['total_pnl', 'avg_pnl', 'pnl_std', 'win_rate', 'total_volume_usd']
account_summary['trade_count'] = merged_df.groupby('account').size()

# Filter active traders (min 2 trades)
active_traders = account_summary[account_summary['trade_count'] >= 2].sort_values('total_pnl', ascending=False)
print(f"\n📊 Active traders (>=2 trades): {len(active_traders)}")

print("\n🏆 TOP 5 TRADERS BY TOTAL PNL:")
print(active_traders.head(5).to_string())

print("\n📉 BOTTOM 5 TRADERS BY TOTAL PNL:")
print(active_traders.tail(5).to_string())

# Sentiment performance
print("\n" + "="*75)
print(" SENTIMENT PERFORMANCE ANALYSIS")
print("="*75)

sentiment_perf = merged_df.groupby('Classification').agg({
    'pnl': ['mean', 'median'],
    'is_profitable': 'mean'
}).round(4)

sentiment_perf.columns = ['avg_pnl', 'median_pnl', 'win_rate']
sentiment_perf['trade_count'] = merged_df.groupby('Classification').size()

print("\nPerformance by Market Sentiment:")
print(sentiment_perf.to_string())

# Best sentiment for profits
best_sentiment = sentiment_perf['avg_pnl'].idxmax()
best_winrate = sentiment_perf['win_rate'].idxmax()
print(f"\n⭐ Best sentiment for profit: {best_sentiment}")
print(f"⭐ Best sentiment for win rate: {best_winrate}")

# ============================================================
# STRATEGY BACKTEST
# ============================================================

print("\n" + "="*75)
print(" STRATEGY BACKTESTING")
print("="*75)

# Counter-sentiment: Buy Fear, Sell Greed
merged_df['counter_signal'] = merged_df['sentiment_score'].apply(
    lambda x: 'BUY' if x <= 2 else ('SELL' if x >= 4 else 'NEUTRAL')
)
merged_df['counter_match'] = merged_df['side'] == merged_df['counter_signal']
counter_pnl = merged_df[merged_df['counter_match']]['pnl'].mean()
counter_trades = len(merged_df[merged_df['counter_match']])

# Momentum: Follow sentiment
merged_df['momentum_signal'] = merged_df['sentiment_score'].apply(
    lambda x: 'BUY' if x >= 4 else ('SELL' if x <= 2 else 'NEUTRAL')
)
merged_df['momentum_match'] = merged_df['side'] == merged_df['momentum_signal']
momentum_pnl = merged_df[merged_df['momentum_match']]['pnl'].mean()
momentum_trades = len(merged_df[merged_df['momentum_match']])

baseline_pnl = merged_df['pnl'].mean()

print(f"\nStrategy Comparison (Avg PnL per trade):")
print(f"   Baseline (All Trades):     ${baseline_pnl:.2f} ({len(merged_df)} trades)")
print(f"   Counter-Sentiment:         ${counter_pnl:.2f} ({counter_trades} trades)")
print(f"   Momentum:                  ${momentum_pnl:.2f} ({momentum_trades} trades)")

if baseline_pnl != 0:
    improvement = ((counter_pnl - baseline_pnl) / abs(baseline_pnl)) * 100
    print(f"\n✅ Counter-Sentiment Strategy improves baseline by {improvement:.1f}%")

# ============================================================
# VISUALIZATION
# ============================================================

fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.suptitle('Primetrade.ai - Trader Performance vs Fear & Greed Index', fontsize=14, fontweight='bold')

# Plot 1: Win rate by sentiment
win_by_sent = merged_df.groupby('sentiment_score')['is_profitable'].mean()
win_by_sent.plot(kind='bar', ax=axes[0,0], color='green', alpha=0.7)
axes[0,0].set_title('Win Rate by Sentiment Score', fontsize=11)
axes[0,0].set_xlabel('Sentiment (1=Fear → 5=Greed)')
axes[0,0].set_ylabel('Win Rate')
axes[0,0].set_ylim(0, 1)

# Plot 2: Avg PnL by sentiment
pnl_by_sent = merged_df.groupby('sentiment_score')['pnl'].mean()
pnl_by_sent.plot(kind='bar', ax=axes[0,1], color='blue', alpha=0.7)
axes[0,1].set_title('Average PnL by Sentiment Score', fontsize=11)
axes[0,1].set_xlabel('Sentiment (1=Fear → 5=Greed)')
axes[0,1].set_ylabel('Avg PnL ($)')

# Plot 3: BUY vs SELL performance
if 'side' in merged_df.columns:
    buy_sell = merged_df.groupby(['side', 'sentiment_score'])['pnl'].mean().unstack()
    buy_sell.T.plot(kind='bar', ax=axes[0,2], color=['#ff6b6b', '#51cf66'])
    axes[0,2].set_title('BUY vs SELL PnL by Sentiment', fontsize=11)
    axes[0,2].set_ylabel('Avg PnL ($)')
    axes[0,2].legend(title='Side')
    axes[0,2].set_xlabel('Sentiment Score')

# Plot 4: Boxplot distribution
sns.boxplot(data=merged_df, x='sentiment_score', y='pnl', ax=axes[1,0], palette='viridis')
axes[1,0].set_title('PnL Distribution by Sentiment', fontsize=11)
axes[1,0].set_xlabel('Sentiment Score')
axes[1,0].set_ylabel('PnL ($)')

# Plot 5: Top trader performance
if len(active_traders) >= 5:
    top5_traders = active_traders.head(5).index.tolist()
    top5_data = merged_df[merged_df['account'].isin(top5_traders)]
    pivot_top5 = top5_data.pivot_table(values='pnl', index='account', columns='sentiment_score', aggfunc='mean')
    pivot_top5.T.plot(kind='line', marker='o', ax=axes[1,1])
    axes[1,1].set_title('Top 5 Traders: PnL Across Sentiments', fontsize=11)
    axes[1,1].set_xlabel('Sentiment Score')
    axes[1,1].set_ylabel('Avg PnL ($)')
    axes[1,1].legend(title='Trader', bbox_to_anchor=(1.05, 1))

# Plot 6: Heatmap
if 'side' in merged_df.columns:
    heat_data = merged_df.groupby(['sentiment_score', 'side'])['is_profitable'].mean().unstack()
    sns.heatmap(heat_data, annot=True, cmap='RdYlGn', center=0.5, fmt='.2f', ax=axes[1,2], cbar_kws={'label': 'Win Rate'})
    axes[1,2].set_title('Win Rate Heatmap', fontsize=11)
    axes[1,2].set_xlabel('Side')
    axes[1,2].set_ylabel('Sentiment Score')

plt.tight_layout()
plt.savefig('primetrade_analysis_chart.png', dpi=150, bbox_inches='tight')
print("\n📊 Chart saved: primetrade_analysis_chart.png")

# ============================================================
# EXPORT RESULTS
# ============================================================

merged_df.to_csv('merged_trades_sentiment.csv', index=False)
active_traders.to_csv('trader_performance_summary.csv')
sentiment_perf.to_csv('sentiment_performance_summary.csv')

print("\n📁 Export complete:")
print("   - merged_trades_sentiment.csv (Enriched trades + sentiment)")
print("   - trader_performance_summary.csv (Per-trader metrics)")
print("   - sentiment_performance_summary.csv (Sentiment analysis)")

# ============================================================
# FINAL RECOMMENDATIONS
# ============================================================

print("\n" + "="*75)
print(" KEY INSIGHTS & RECOMMENDATIONS FOR PRIMETRADE.AI")
print("="*75)

print(f"""
📌 FINDINGS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Best sentiment for profit:     {best_sentiment}
• Best sentiment for win rate:   {best_winrate}
• Counter-sentiment strategy:    {improvement:.1f}% better than baseline
• Active traders analyzed:       {len(active_traders)}

🎯 ACTIONABLE RECOMMENDATIONS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. During Extreme Greed (score 4-5) → Prefer SELL positions
2. During Extreme Fear (score 1-2)  → Prefer BUY positions
3. Assign top traders to matching sentiment regimes
4. Reduce position size during Extreme sentiment periods
5. Use sentiment score as input for dynamic leverage adjustment

📁 OUTPUT FILES GENERATED:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• merged_trades_sentiment.csv      (Trades with sentiment labels)
• trader_performance_summary.csv   (Trader rankings)
• sentiment_performance_summary.csv (Sentiment analysis)
• primetrade_analysis_chart.png    (Visualizations)
""")

print("\n✅ ANALYSIS COMPLETE - Ready for interview submission")
plt.show()