# IMD Cloudburst Prediction Pipeline

## 🎯 Project Overview

A **production-grade ML pipeline** for predicting dangerous rain events (cloudbursts) and classifying rain intensity using 300+ weather station CSV files from Kerala.

### Key Features
- ✅ Processes 133 CSV files from KERALA_ALL folder
- ✅ Selects top 20 stations using data science quality scoring
- ✅ Multiple ML models (LightGBM, LSTM, GRU)
- ✅ 31+ comprehensive visualizations
- ✅ End-to-end automation

## 🚀 Quick Start (3 Methods)

### Method 1: Jupyter Notebook (RECOMMENDED)
```bash
# Install dependencies
pip install -r requirements.txt

# Open and run
jupyter notebook MASTER_PIPELINE.ipynb
# Click: Kernel → Restart & Run All
```

### Method 2: One-Command Execution
```bash
python run_pipeline.py
```

## ✨ Recent Updates (2026-01-27)

### Enhanced Visualizations
The pipeline now includes **31 comprehensive visualizations** across 5 publication-quality figures (300 DPI):

1. **01_enhanced_quality_analysis.png** - 7 charts analyzing data quality
2. **02_temporal_coverage.png** - Timeline and missing data heatmap
3. **03_feature_distributions.png** - 12 feature distribution histograms
4. **03_feature_correlation.png** - Feature correlation heatmap
5. **04_model_performance.png** - 6 model evaluation charts

### Cleaned Project Structure
Removed 7 redundant documentation files. Project now has clean, focused documentation:
- `README.md` - This file (project overview)
- `VISUALIZATION_GUIDE.md` - Complete visualization documentation
- `CHANGES_SUMMARY.md` - Detailed change log

## 🚀 Quick Start

### 1. Run the Pipeline
```bash
jupyter notebook MASTER_PIPELINE.ipynb
# Run all cells (Kernel → Restart & Run All)
```

### 2. View Results
All visualizations automatically saved to: `reports/figures/`

### 3. Interpret Results
See `VISUALIZATION_GUIDE.md` for detailed interpretation tips.

## 📊 What You'll Get

### Data Quality Analysis
- Geographic distribution of 133 stations across Kerala
- Quality scores for all stations
- Selection of top 20 high-quality stations
- Missing data patterns and temporal coverage

### Feature Engineering
- 12 feature distribution plots
- Correlation analysis with target variable
- Lag and rolling statistics
- Time-based features

### Model Performance
- Confusion matrix
- ROC curve (discrimination ability)
- Precision-Recall curve (rare event detection)
- Feature importance (what drives predictions)
- Class distribution analysis
- Performance metrics comparison

## 📁 Project Structure

```
IMD_Model/
├── MASTER_PIPELINE.ipynb          # Main pipeline (RUN THIS!)
├── config.yaml                     # All parameters
├── requirements.txt                # Dependencies
│
├── README.md                       # This file
├── VISUALIZATION_GUIDE.md          # Viz interpretation guide
├── CHANGES_SUMMARY.md              # Detailed changes
├── WHAT_CHANGED.md                 # Quick reference
│
├── KERALA_ALL/                     # 133 CSV station files
│
├── data/processed/                 # Cleaned datasets
│
├── models/                         # Trained models (.pkl)
│
├── outputs/
│   ├── manifest.csv               # All 133 stations metadata
│   ├── selected_stations.csv      # Top 20 selected
│   └── pipeline.log               # Execution log
│
└── reports/figures/                # 5 visualization files (NEW!)
    ├── 01_quality_scoring.png
    ├── 01_enhanced_quality_analysis.png
    ├── 02_temporal_coverage.png
    ├── 03_feature_distributions.png
    ├── 03_feature_correlation.png
    └── 04_model_performance.png
```

## ⚙️ Configuration

Edit `config.yaml` to adjust:

```yaml
selection:
  top_n_stations: 20              # Number of stations to select

targets:
  cloudburst:
    threshold_mm: 100              # Cloudburst threshold (mm/hour)

timeseries:
  forecast_horizon: 3              # Predict 3 hours ahead
  input_window: 48                 # Use 48 hours history

split:
  train_ratio: 0.70               # 70% training
  val_ratio: 0.15                 # 15% validation
  test_ratio: 0.15                # 15% testing
```

## 🎯 Expected Results

### Data Quality
- **Stations processed**: ~120-130 out of 133 files
- **Stations selected**: 20 (configurable)
- **Quality criteria**: 
  - Duration ≥ 30 days
  - Missing data ≤ 70%
  - Minimum 100 observations

### Model Performance Targets
- **ROC-AUC**: > 0.75 (good discrimination)
- **PR-AUC**: > 0.40 (good for rare events)
- **Recall**: > 0.70 (catch most cloudbursts)
- **Precision**: > 0.50 (reasonable false alarms)

## 🛠️ Requirements

```bash
pip install -r requirements.txt
```

Key dependencies:
- pandas, numpy
- scikit-learn
- lightgbm
- matplotlib, seaborn
- torch (for deep learning models)
- optuna (hyperparameter tuning)

## 📖 Documentation

| File | Purpose |
|------|---------|
| `README.md` | Project overview (this file) |
| `VISUALIZATION_GUIDE.md` | How to interpret all visualizations |
| `CHANGES_SUMMARY.md` | Detailed list of recent changes |
| `WHAT_CHANGED.md` | Quick reference of updates |
| `config.yaml` | All configurable parameters |

## 🔍 Key Features

### Data Processing
- ✅ Robust date parsing (handles multiple formats)
- ✅ Multi-criteria quality scoring
- ✅ Geographic diversity in station selection
- ✅ Missing data imputation (KNN, seasonal)
- ✅ Outlier detection and handling

### Feature Engineering
- ✅ Lag features (1, 3, 6, 12, 24 hours)
- ✅ Rolling statistics (mean, std, min, max)
- ✅ Time-based features (hour, day, month, season)
- ✅ Difference features
- ✅ Monsoon indicators

### Models Included
1. **Baseline**: LightGBM (gradient boosting)
2. **Deep Learning**: LSTM (sequential patterns)
3. **Deep Learning**: GRU (efficient variant)
4. **Optional**: TimeGAN (data augmentation)

### Evaluation
- ✅ Comprehensive metrics (ROC-AUC, PR-AUC, F1, etc.)
- ✅ Confusion matrix analysis
- ✅ Feature importance
- ✅ Class imbalance handling
- ✅ Cross-validation ready

## 🎨 Visualization Highlights

### Geographic Map
Shows distribution of all 133 stations with selected 20 marked as red stars

### Temporal Coverage
Timeline showing data availability for each station over time

### Missing Data Heatmap
Color-coded matrix (green=good, yellow=moderate, red=poor) by station and sensor

### Feature Correlations
Identifies relationships between weather variables and cloudburst events

### Model Performance
6-panel comprehensive evaluation including confusion matrix, ROC, PR curves

## 💡 Tips

1. **First Run**: Delete old outputs to see improvement
   ```bash
   rm outputs/manifest.csv
   rm outputs/selected_stations.csv
   ```

2. **Faster Testing**: Reduce `top_n_stations` to 5 in `config.yaml`

3. **Better Quality**: Increase filtering thresholds in quality filter cell

4. **More Visualizations**: See `VISUALIZATION_GUIDE.md` for customization

5. **Troubleshooting**: Check `outputs/pipeline.log` for errors

## 📊 Performance Metrics

| Metric | Description | Target |
|--------|-------------|--------|
| ROC-AUC | Overall discrimination | > 0.75 |
| PR-AUC | Rare event detection | > 0.40 |
| Recall | % of cloudbursts caught | > 0.70 |
| Precision | % of alarms that are real | > 0.50 |
| F1-Score | Balance of precision/recall | > 0.60 |

## 🎓 Model Interpretation

### Feature Importance
- **Top predictors**: Recent rainfall, humidity, pressure changes
- **Lag features**: 3-6 hour lags most important
- **Rolling stats**: 3-hour rolling mean highly predictive

### Geographic Patterns
- Coastal vs inland stations show different patterns
- High-altitude stations (Idukki) have unique characteristics
- Monsoon effects vary by region

## ⚠️ Important Notes

1. **Class Imbalance**: Cloudbursts are rare events (~1-5% of data)
   - Focus on Precision-Recall curve over ROC
   - Use class weights in model training
   - Consider SMOTE if needed

2. **Temporal Dependencies**: 
   - Never shuffle time series data
   - Use temporal train/val/test split
   - Account for autocorrelation

3. **Missing Data**:
   - Some sensors have systematic gaps
   - Imputation helps but can't recover true values
   - Document assumptions clearly

## 📞 Support

For questions about:
- **Visualizations**: See `VISUALIZATION_GUIDE.md`
- **Configuration**: Check `config.yaml` comments
- **Changes**: Read `CHANGES_SUMMARY.md`
- **Quick tips**: See `WHAT_CHANGED.md`

## 🔄 Updates

**Latest** (2026-01-27):
- Added 31 new visualizations
- Enhanced data quality analysis
- Improved temporal coverage insights
- Added feature distribution plots
- Comprehensive model evaluation charts
- Cleaned up redundant documentation

---

**Status**: ✅ Production Ready
**Last Updated**: 2026-01-27
**Pipeline Version**: 2.0 (Enhanced Visualizations)
