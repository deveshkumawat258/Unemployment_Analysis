"""
Module: unemployment_analysis.py
Author: Devesh Kumawat
Purpose: Load, clean, analyze, and visualize the unemployment rate datasets in India before and during COVID-19.
Date: 2026-07-06
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Tuple, Dict

# Set plotting style to be premium and dark themed
sns.set_theme(style="dark")
plt.rcParams.update({
    'figure.facecolor': '#0F172A',      # Slate 900
    'axes.facecolor': '#1E293B',        # Slate 800
    'text.color': '#F8FAFC',            # Slate 50
    'axes.labelcolor': '#E2E8F0',       # Slate 200
    'xtick.color': '#94A3B8',           # Slate 400
    'ytick.color': '#94A3B8',           # Slate 400
    'axes.edgecolor': '#334155',        # Slate 700
    'grid.color': '#334155',            # Slate 700
    'font.family': 'sans-serif',
    'figure.dpi': 150
})

# Brand colors
COLORS = {
    'primary': '#6366F1',     # Indigo 500
    'secondary': '#06B6D4',   # Cyan 500
    'accent': '#F43F5E',      # Rose 500
    'warning': '#F59E0B',     # Amber 500
    'rural': '#10B981',       # Emerald 500
    'urban': '#3B82F6',       # Blue 500
    'background': '#0F172A',
    'card': '#1E293B',
    'border': '#334155'
}

def load_and_clean_data(df1_path: str, df2_path: str) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Loads and cleans both unemployment datasets.
    
    Args:
        df1_path (str): Path to "Unemployment in India.csv"
        df2_path (str): Path to "Unemployment_Rate_upto_11_2020.csv"
        
    Returns:
        Tuple[pd.DataFrame, pd.DataFrame]: Cleaned dataframes (df1, df2)
    """
    if not os.path.exists(df1_path):
        raise FileNotFoundError(f"File not found at: {df1_path}")
    if not os.path.exists(df2_path):
        raise FileNotFoundError(f"File not found at: {df2_path}")
        
    # Read CSV files
    df1 = pd.read_csv(df1_path)
    df2 = pd.read_csv(df2_path)
    
    # 1. Clean column names (strip trailing/leading spaces)
    df1.columns = df1.columns.str.strip()
    df2.columns = df2.columns.str.strip()
    
    # 2. Drop completely null rows
    df1 = df1.dropna(how='all')
    df1 = df1.dropna(subset=['Region', 'Date'])
    
    # 3. Clean string columns
    for col in ['Region', 'Frequency', 'Area']:
        if col in df1.columns:
            df1[col] = df1[col].astype(str).str.strip()
    for col in ['Region', 'Frequency', 'Region.1']:
        if col in df2.columns:
            df2[col] = df2[col].astype(str).str.strip()
            
    # 4. Standardize Frequency column
    df1['Frequency'] = 'Monthly'
    df2['Frequency'] = 'Monthly'
    
    # Rename Region.1 in df2 to 'Zone'
    if 'Region.1' in df2.columns:
        df2 = df2.rename(columns={'Region.1': 'Zone'})
        
    # 5. Clean and format Dates
    df1['Date'] = pd.to_datetime(df1['Date'].astype(str).str.strip(), format='%d-%m-%Y')
    df2['Date'] = pd.to_datetime(df2['Date'].astype(str).str.strip(), format='%d-%m-%Y')
    
    # Sort values chronologically
    df1 = df1.sort_values(by=['Date', 'Region', 'Area']).reset_index(drop=True)
    df2 = df2.sort_values(by=['Date', 'Region']).reset_index(drop=True)
    
    return df1, df2

def analyze_covid_impact(df1: pd.DataFrame, df2: pd.DataFrame) -> Dict[str, pd.DataFrame]:
    """
    Analyzes the impact of COVID-19 on unemployment rates across pre-COVID,
    lockdown peak, and post-lockdown recovery periods.
    
    Args:
        df1 (pd.DataFrame): Cleaned "Unemployment in India" dataframe.
        df2 (pd.DataFrame): Cleaned "Unemployment_Rate_upto_11_2020" dataframe.
        
    Returns:
        Dict[str, pd.DataFrame]: Extracted statistics and impact results.
    """
    # Define period bounds
    # Pre-COVID: May 2019 to Feb 2020
    # Peak Lockdown: March 2020 to June 2020
    # Recovery: July 2020 to October 2020 (using df2 for Recovery as it goes up to Nov 2020)
    
    # Assign period label to df1 (Rural vs Urban)
    def assign_period(date):
        if date <= pd.Timestamp('2020-02-29'):
            return 'Pre-COVID'
        elif date <= pd.Timestamp('2020-06-30'):
            return 'Lockdown Peak'
        else:
            return 'Recovery'
            
    df1['Period'] = df1['Date'].apply(assign_period)
    
    # For df2, assign periods (only starts from Jan 2020)
    df2['Period'] = df2['Date'].apply(assign_period)
    
    # 1. Rural vs Urban impact
    area_summary = df1.groupby(['Period', 'Area'], observed=False)['Estimated Unemployment Rate (%)'].mean().unstack()
    
    # 2. National monthly trends
    # For long-term trend, let's combine their monthly averages.
    # Note that df1 has rural/urban duplicates, so we average them per region per month first.
    df1_monthly_state = df1.groupby(['Date', 'Region'])['Estimated Unemployment Rate (%)'].mean().reset_index()
    df1_national = df1_monthly_state.groupby('Date')['Estimated Unemployment Rate (%)'].mean().reset_index()
    df1_national['Source'] = 'Dataset 1 (Rural/Urban)'
    
    df2_national = df2.groupby('Date')['Estimated Unemployment Rate (%)'].mean().reset_index()
    df2_national['Source'] = 'Dataset 2 (Regional/Coordinates)'
    
    # 3. State-wise lockdown impact (absolute increase)
    # We will use df1 (India dataset) as it covers pre-COVID and peak lockdown for both rural/urban.
    # We aggregate by Region and Period
    state_period = df1.groupby(['Region', 'Period'], observed=False)['Estimated Unemployment Rate (%)'].mean().unstack()
    state_period['Absolute Increase'] = state_period['Lockdown Peak'] - state_period['Pre-COVID']
    state_period = state_period.sort_values(by='Absolute Increase', ascending=False)
    
    # 4. Zone-wise analysis (using df2)
    zone_summary = df2.groupby(['Period', 'Zone'], observed=False)['Estimated Unemployment Rate (%)'].mean().unstack()
    
    return {
        'area_summary': area_summary,
        'df1_national': df1_national,
        'df2_national': df2_national,
        'state_period': state_period,
        'zone_summary': zone_summary
    }

def generate_visualizations(df1: pd.DataFrame, df2: pd.DataFrame, results: Dict[str, pd.DataFrame], output_dir: str):
    """
    Generates 5 highly professional visualizations and saves them to the output directory.
    """
    os.makedirs(output_dir, exist_ok=True)
    
    # ----------------------------------------------------
    # Plot 1: National Unemployment Trend Line Plot (May 2019 - Oct 2020)
    # ----------------------------------------------------
    plt.figure(figsize=(11, 6))
    
    df1_nat = results['df1_national'].copy()
    df2_nat = results['df2_national'].copy()
    
    plt.plot(df1_nat['Date'], df1_nat['Estimated Unemployment Rate (%)'], 
             color=COLORS['primary'], marker='o', linewidth=2.5, label='Dataset 1 (Rural/Urban Avg)')
    plt.plot(df2_nat['Date'], df2_nat['Estimated Unemployment Rate (%)'], 
             color=COLORS['secondary'], marker='s', linestyle='--', linewidth=2, label='Dataset 2 (Regional Avg)')
    
    # Highlight lockdown period (March 2020 - June 2020)
    plt.axvspan(pd.Timestamp('2020-03-24'), pd.Timestamp('2020-06-30'), 
                color=COLORS['accent'], alpha=0.15, label='COVID-19 Severe Lockdown Peak')
    
    # Add annotation for peak
    peak_date = pd.Timestamp('2020-04-30')
    peak_val = max(df1_nat['Estimated Unemployment Rate (%)'].max(), df2_nat['Estimated Unemployment Rate (%)'].max())
    plt.annotate(f'Peak Unemployment (~{peak_val:.1f}%)', 
                 xy=(peak_date, peak_val), 
                 xytext=(pd.Timestamp('2020-01-01'), peak_val - 2),
                 arrowprops=dict(facecolor=COLORS['accent'], shrink=0.08, width=1.5, headwidth=6),
                 fontsize=10, color=COLORS['accent'], weight='bold')
    
    plt.title('Timeline of National Unemployment Rate in India (2019-2020)', fontsize=14, pad=20, weight='bold')
    plt.xlabel('Date', fontsize=11, labelpad=10)
    plt.ylabel('Average Unemployment Rate (%)', fontsize=11, labelpad=10)
    plt.grid(True, linestyle=':', alpha=0.5)
    plt.legend(frameon=True, facecolor=COLORS['card'], edgecolor=COLORS['border'])
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'national_trend.png'), facecolor=COLORS['background'])
    plt.close()
    
    # ----------------------------------------------------
    # Plot 2: Rural vs. Urban Dynamics (Pre-COVID vs. Lockdown Peak)
    # ----------------------------------------------------
    plt.figure(figsize=(9, 6))
    area_df = df1.groupby(['Date', 'Area'])['Estimated Unemployment Rate (%)'].mean().reset_index()
    
    sns.lineplot(data=area_df, x='Date', y='Estimated Unemployment Rate (%)', hue='Area',
                 palette=[COLORS['rural'], COLORS['urban']], linewidth=2.5, marker='o')
    
    plt.axvspan(pd.Timestamp('2020-03-24'), pd.Timestamp('2020-06-30'), 
                color=COLORS['accent'], alpha=0.12, label='Lockdown Period')
    
    plt.title('Unemployment Rate Dynamics: Rural vs. Urban (May 2019 - June 2020)', fontsize=14, pad=20, weight='bold')
    plt.xlabel('Date', fontsize=11, labelpad=10)
    plt.ylabel('Average Unemployment Rate (%)', fontsize=11, labelpad=10)
    plt.grid(True, linestyle=':', alpha=0.5)
    plt.legend(frameon=True, facecolor=COLORS['card'], edgecolor=COLORS['border'])
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'rural_vs_urban.png'), facecolor=COLORS['background'])
    plt.close()
    
    # ----------------------------------------------------
    # Plot 3: Zone-wise Unemployment Comparison (Pre-COVID, Lockdown, Recovery)
    # ----------------------------------------------------
    plt.figure(figsize=(10, 6))
    
    zone_grouped = df2.groupby(['Zone', 'Period'], observed=False)['Estimated Unemployment Rate (%)'].mean().reset_index()
    period_order = ['Pre-COVID', 'Lockdown Peak', 'Recovery']
    zone_grouped['Period'] = pd.Categorical(zone_grouped['Period'], categories=period_order, ordered=True)
    zone_grouped = zone_grouped.sort_values('Period')
    
    sns.barplot(data=zone_grouped, x='Zone', y='Estimated Unemployment Rate (%)', hue='Period',
                palette=[COLORS['secondary'], COLORS['accent'], COLORS['primary']])
    
    plt.title('Average Unemployment Rate by Geographical Zone and Period (2020)', fontsize=14, pad=20, weight='bold')
    plt.xlabel('Geographical Zone', fontsize=11, labelpad=10)
    plt.ylabel('Average Unemployment Rate (%)', fontsize=11, labelpad=10)
    plt.grid(True, axis='y', linestyle=':', alpha=0.5)
    plt.legend(frameon=True, facecolor=COLORS['card'], edgecolor=COLORS['border'])
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'regional_comparison.png'), facecolor=COLORS['background'])
    plt.close()
    
    # ----------------------------------------------------
    # Plot 4: Top 10 Most Affected States (Lockdown Increase)
    # ----------------------------------------------------
    plt.figure(figsize=(10, 6))
    top_affected = results['state_period'].head(10).reset_index()
    
    sns.barplot(data=top_affected, x='Absolute Increase', y='Region', hue='Region', legend=False,
                palette='Reds_r', edgecolor='none')
    
    plt.title('Top 10 Indian States Most Impacted by COVID-19 Lockdown\n(Absolute Increase in Unemployment Rate: Pre-COVID to Lockdown Peak)', 
              fontsize=13, pad=20, weight='bold')
    plt.xlabel('Unemployment Rate Increase (%)', fontsize=11, labelpad=10)
    plt.ylabel('State / UT', fontsize=11, labelpad=10)
    plt.grid(True, axis='x', linestyle=':', alpha=0.5)
    
    # Annotate bar values
    for i, v in enumerate(top_affected['Absolute Increase']):
        plt.text(v + 0.5, i, f"+{v:.2f}%", va='center', color=COLORS['accent'], fontweight='bold', fontsize=9)
        
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'lockdown_impact.png'), facecolor=COLORS['background'])
    plt.close()
    
    # ----------------------------------------------------
    # Plot 5: Correlation Heatmap (Indicators)
    # ----------------------------------------------------
    plt.figure(figsize=(8, 6))
    
    corr_cols = [
        'Estimated Unemployment Rate (%)',
        'Estimated Employed',
        'Estimated Labour Participation Rate (%)'
    ]
    
    corr_matrix = df2[corr_cols].corr()
    
    corr_matrix.columns = ['Unemployment Rate (%)', 'Employed Population', 'Labour Participation Rate (%)']
    corr_matrix.index = ['Unemployment Rate (%)', 'Employed Population', 'Labour Participation Rate (%)']
    
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", vmin=-1.0, vmax=1.0,
                square=True, linewidths=0.5, cbar_kws={"shrink": .8},
                annot_kws={"size": 11, "weight": "bold"})
    
    plt.title('Correlation Matrix of Labour Market Indicators', fontsize=14, pad=20, weight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'correlation_heatmap.png'), facecolor=COLORS['background'])
    plt.close()

def main():
    print("=" * 60)
    print("STARTING UNEMPLOYMENT ANALYSIS WORKFLOW...")
    print("=" * 60)
    
    base_dir = "c:/Users/Harsh/Desktop/CodeAlpha/unemployment_analysis"
    data_dir = os.path.join(base_dir, "data")
    plots_dir = os.path.join(base_dir, "plots")
    
    df1_path = os.path.join(data_dir, "Unemployment in India.csv")
    df2_path = os.path.join(data_dir, "Unemployment_Rate_upto_11_2020.csv")
    
    # Load and clean
    print("1. Loading and cleaning datasets...")
    df1, df2 = load_and_clean_data(df1_path, df2_path)
    print(f"   Dataset 1 (Rural/Urban) Shape: {df1.shape}")
    print(f"   Dataset 2 (Zone/Coordinates) Shape: {df2.shape}")
    
    # Analyze
    print("2. Performing statistical analysis on COVID-19 impact...")
    results = analyze_covid_impact(df1, df2)
    
    # Print high-level metrics
    print("\n" + "-"*40)
    print("SUMMARY METRICS: NATIONAL AVERAGE UNEMPLOYMENT (%)")
    print("-"*40)
    d1_pre = results['df1_national'][results['df1_national']['Date'] <= '2020-02-29']['Estimated Unemployment Rate (%)'].mean()
    d1_lock = results['df1_national'][(results['df1_national']['Date'] > '2020-02-29') & (results['df1_national']['Date'] <= '2020-06-30')]['Estimated Unemployment Rate (%)'].mean()
    print(f"Dataset 1 - Pre-COVID (May 19 - Feb 20): {d1_pre:.2f}%")
    print(f"Dataset 1 - Lockdown Peak (Mar 20 - Jun 20): {d1_lock:.2f}%")
    print(f"Absolute Increase in Dataset 1: {d1_lock - d1_pre:.2f}%")
    
    d2_lock = results['df2_national'][results['df2_national']['Date'] <= '2020-06-30']['Estimated Unemployment Rate (%)'].mean()
    d2_rec = results['df2_national'][(results['df2_national']['Date'] > '2020-06-30') & (results['df2_national']['Date'] <= '2020-10-31')]['Estimated Unemployment Rate (%)'].mean()
    print(f"Dataset 2 - Lockdown Peak (Jan 20 - Jun 20): {d2_lock:.2f}%")
    print(f"Dataset 2 - Recovery Phase (Jul 20 - Oct 20): {d2_rec:.2f}%")
    print(f"Absolute Decrease during Recovery: {d2_lock - d2_rec:.2f}%")
    
    print("\n" + "-"*40)
    print("AREA-WISE UNEMPLOYMENT SUMMARY (RURAL VS. URBAN)")
    print("-"*40)
    print(results['area_summary'])
    
    print("\n" + "-"*40)
    print("TOP 5 MOST AFFECTED STATES BY LOCKDOWN SPIKE")
    print("-"*40)
    print(results['state_period'][['Pre-COVID', 'Lockdown Peak', 'Absolute Increase']].head(5))
    
    print("\n" + "-"*40)
    print("ZONE-WISE UNEMPLOYMENT SUMMARY")
    print("-"*40)
    print(results['zone_summary'])
    
    # Visualizations
    print("\n3. Generating and saving 5 premium dark-themed plots...")
    generate_visualizations(df1, df2, results, plots_dir)
    print(f"   Visualizations saved successfully in: {plots_dir}")
    
    print("\n" + "=" * 60)
    print("ANALYSIS WORKFLOW COMPLETED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    main()
