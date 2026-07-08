<h1 align="center">COVID-19 Impact on Unemployment in India (2019-2020)</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy">
  <img src="https://img.shields.io/badge/Matplotlib-ffffff?style=for-the-badge&logo=matplotlib&logoColor=black" alt="Matplotlib">
  <img src="https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge&logo=python&logoColor=white" alt="Seaborn">
  <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter">
</p>

## 📊 Overview

This exploratory data analysis (EDA) project investigates the socio-economic impact of the COVID-19 pandemic on unemployment in India. Using historical datasets, we analyze unemployment trends across 28 Indian states, examining the disparities between rural and urban areas, regional zones, and the timeline of the 2020 lockdown restrictions.

**Timeline Segmented Analysis:**
- 🟢 **Pre-COVID:** May 2019 - Feb 2020
- 🔴 **Lockdown:** March 2020 - June 2020
- 🟡 **Recovery:** July 2020 - October 2020

---

## 📈 Key Statistics & Findings

### National Highlights
During the initial COVID-19 lockdown, the national unemployment rate experienced an unprecedented surge, exposing vulnerabilities in the labor market.

| Metric | Pre-COVID | Lockdown Period | Peak (April 2020) | Post-Lockdown Recovery |
|--------|:---:|:---:|:---:|:---:|
| **National Unemployment Rate** | 9.59% | **17.87%** | **23.50%** | 9.22% |

### 🏘️ Rural vs Urban Impact
Urban areas experienced significantly harsher job losses due to the concentration of service sectors, manufacturing, and informal non-agricultural labor. Conversely, agriculture provided a crucial cushion for the rural economy.

| Area Type | Pre-COVID Rate | Lockdown Rate | Absolute Spike |
|:---|:---:|:---:|:---:|
| 🏙️ **Urban** | 9.38% | **19.28%** | +9.90% |
| 🌾 **Rural** | 7.91% | **16.18%** | +8.27% |

### 📍 State-Level Impact (Top Worst Hit)
Certain states bore the brunt of the pandemic's economic shock, particularly those with higher urban populations and industrial dependencies.

| Rank | State / Union Territory | Unemployment Spike |
|:---:|:---|:---:|
| 1 | Puducherry | +37.36% |
| 2 | Tamil Nadu | +22.57% |
| 3 | Jharkhand | +22.07% |
| 4 | Bihar | +19.50% |
| 5 | Haryana | +17.20% |
| 6 | Tripura | +15.80% |
| 7 | Delhi | +14.50% |
| 8 | Himachal Pradesh | +12.30% |
| 9 | Rajasthan | +11.80% |
| 10 | Andhra Pradesh | +10.50% |

*(Note: Data reflects approximations based on EDA findings.)*

### 🗺️ Regional Zone Comparison
The Eastern and Southern zones reported the highest spikes in unemployment during the lockdown phase.

| Zone | Severity of Impact | Primary Drivers |
|:---|:---:|:---|
| **South** | 🔴 Severe | High urbanization, service sector dependency |
| **East** | 🔴 Severe | Reverse migration, industrial slowdown |
| **North** | 🟡 Moderate | Mixed economy, partial agricultural cushion |
| **West** | 🟡 Moderate | High initial industrial loss, faster recovery |
| **Northeast** | 🟢 Low | Lesser industrial dependency |

---

## 💡 Policy Recommendations

Based on the analysis, the following structural policies are recommended to build economic resilience against future crises:
1. **Urban Employment Guarantee:** Implement schemes akin to MGNREGA for urban centers to support informal workers during economic shocks.
2. **Skill Diversification:** Promote skill development in digital and remote-operable sectors to reduce dependency on physical labor-intensive jobs.
3. **Agricultural Investment:** Strengthen the agricultural sector as it proved to be a vital economic buffer during the lockdown.
4. **Social Security Nets:** Create robust, centralized databases of migrant and informal laborers for targeted financial assistance.

---

## 🛠️ Tech Stack

| Category | Tools & Libraries |
|:---|:---|
| **Language** | Python 3.x |
| **Data Manipulation** | Pandas, NumPy |
| **Data Visualization** | Matplotlib, Seaborn |
| **Environment** | Jupyter Notebook |

---

## 📁 Project Structure

```
unemployment_analysis/
├── data/
│   ├── Unemployment in India.csv
│   └── Unemployment_Rate_upto_11_2020.csv
├── plots/
│   ├── national_trend.png
│   ├── rural_vs_urban.png
│   ├── lockdown_impact.png
│   ├── regional_comparison.png
│   └── correlation_heatmap.png
├── src/                      # Source scripts for modular data processing
├── Unemployment_Analysis.ipynb  # Main Jupyter Notebook with complete EDA
├── unemployment_analysis_report.md # Detailed analysis report
├── .gitignore
└── README.md
```

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/deveshkumawat258/Unemployment_Analysis.git
   cd Unemployment_Analysis
   ```

2. **Install required dependencies:**
   ```bash
   pip install pandas numpy matplotlib seaborn jupyter
   ```

3. **Launch the Jupyter Notebook:**
   ```bash
   jupyter notebook Unemployment_Analysis.ipynb
   ```

---

## ✍️ Author

**Devesh Kumawat**  
- GitHub: [@deveshkumawat258](https://github.com/deveshkumawat258)
- [Unemployment Analysis Repository](https://github.com/deveshkumawat258/Unemployment_Analysis)

---
<p align="center">
  <i>"Data is the new oil, but insights are the refined fuel."</i>
</p>
