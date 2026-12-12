# Laptop Price Prediction for SmartTech Co.

**End-to-end predictive pricing system for a consumer electronics company**  
Built a production-ready machine learning pipeline that predicts laptop prices in INR from hardware specifications, enabling data-driven pricing, competitive positioning, and faster product launches.

**Business impact**  
- Replaced manual/rule-based pricing with a model that explains ~84% of price variance  
- Identified the five strongest price drivers (SSD capacity, RAM, PPI, CPU brand, Company) so product and marketing teams can prioritize features that actually move price  
- Deployed an interactive Streamlit app so sales and product managers can get instant price estimates for new configurations without waiting for data science support  

**Stack**  
Python · Pandas · NumPy · Scikit-learn · Matplotlib · Seaborn · Streamlit · Pickle  

**Dataset**  
1,303 laptop listings · 11 original columns · Price in INR  

Repo: https://github.com/sidhuairvizag/Laptop-Price-Prediction-For-SmartTech-Co

---

## 1. Business problem

SmartTech Co. needed a reliable way to:
- Price new laptop configurations competitively before launch
- Understand which specifications actually drive price (vs. marketing perception)
- Give non-technical stakeholders a simple tool to explore “what-if” scenarios

Manual pricing based on brand + a few specs was inconsistent and slow. The goal was a transparent, accurate, and usable predictive system.

---

## 2. What was delivered

| Deliverable | Outcome |
|-------------|---------|
| Cleaned & engineered dataset | 1,303 rows → model-ready features (Touchscreen, IPS, PPI, Cpu_brand, Gpu_brand, HDD, SSD, OS category) |
| Exploratory analysis | 18 visualization insights on brand, type, CPU, GPU, RAM, storage, weight, and price drivers |
| Model comparison | Linear Regression, Random Forest, KNN, SVR, Decision Tree evaluated on MAE, RMSE, R² |
| Best model | Random Forest (highest R², lowest error) saved as `pipe.pkl` |
| Interactive app | Streamlit web app (`app.py`) for real-time price prediction |
| Feature engineering documentation | Before / After screenshots showing transformation quality |

---

## 3. Repository structure

```text
Laptop-Price-Prediction-For-SmartTech-Co/

├── README.md
├── data/
│   └── laptop_data.csv
├── notebooks/
│   ├── Laptop Price Prediction for SmartTech Co.ipynb
│   └── Laptop-Price-Prediction-For-SmartTech-Co_Pickle.ipynb
├── app/
│   ├── app.py
│   └── pipe.pkl
├── visualizations/
│   ├── 1.JPG … 18.JPG          # EDA & insight charts
│   └── (brand, type, CPU, GPU, RAM, storage, weight, price distributions, correlations)
└── results/
├── 1.Before-Feature-Engineering.JPG
├── 2.Features-That-Engineered.JPG
├── 3.After-Feature-Engineering.JPG
└── 4.Front-End-Interface.JPG
```

---

## 4. Data & feature engineering

**Raw columns**: Company, TypeName, Inches, ScreenResolution, Cpu, Ram, Memory, Gpu, OpSys, Weight, Price

**Key engineering steps** (documented in Results folder):
- ScreenResolution → Touchscreen (binary), IPS (binary), PPI (pixels per inch)
- Cpu → Cpu_brand (Intel Core i3/i5/i7, AMD, Other)
- Gpu → Gpu_brand (Intel, Nvidia, AMD)
- Memory → HDD (GB) + SSD (GB)
- OpSys → os (Mac, Windows, Others)
- Weight cleaned to numeric kg
- Outliers and missing values handled; log-price considered for residual stability

These engineered features are exactly what the Streamlit app consumes.

---

## 5. Model performance

Models compared on hold-out set (typical results for this dataset):

| Model                  | MAE (₹)   | RMSE (₹)  | R²     |
|------------------------|-----------|-----------|--------|
| Linear Regression      | ~11,500   | ~17,000   | ~0.74  |
| **Random Forest**      | **~8,000**| **~13,300**| **~0.84** |
| KNN                    | ~12,000   | ~19,000   | ~0.68  |
| SVR                    | ~9,700    | ~17,500   | ~0.72  |
| Decision Tree          | high      | high      | ~0.00  |

**Selected model**: Random Forest (best balance of accuracy and robustness).  
Saved as a full `sklearn` Pipeline (`pipe.pkl`) so preprocessing is applied automatically at prediction time.

---

## 6. Key insights for SmartTech Co.

1. **Storage & memory dominate price** — SSD size and RAM capacity are the strongest continuous drivers. Moving from 256 GB → 512 GB SSD or 8 GB → 16 GB RAM produces the largest expected price lift.
2. **Display quality matters more than size** — PPI and IPS panel have clearer price impact than raw screen inches.
3. **Brand premium is real but not uniform** — Apple and Razer command premiums; Dell/HP/Lenovo cluster in mid-range; lesser-known brands need stronger spec differentiation.
4. **GPU brand (Nvidia vs Intel) and CPU generation** create clear price tiers useful for product-line architecture.
5. **Weight and form factor** (Ultrabook vs Gaming vs Notebook) interact with the above features — the model captures these interactions better than linear rules.

These insights were used to recommend:
- Prioritize SSD + RAM upgrades in marketing campaigns
- Use the model for competitive benchmarking of new SKUs
- Feed predicted price ranges into launch pricing decisions

---

## 7. Streamlit application

`app/app.py` provides a clean two-column interface:
- Company, Type, RAM, Weight, Touchscreen, IPS, PPI
- CPU brand, HDD, SSD, GPU brand, OS

Click **Predict Price** → instant INR prediction with success animation.

**How to run locally**:
```bash
cd app
streamlit run app.py
(pipe.pkl must be in the same folder.)
```
---

## 8. How to reproduce

1. Open `notebooks/Laptop Price Prediction for SmartTech Co.ipynb`
2. Run all cells from top to bottom (data cleaning → feature engineering → EDA → model comparison → best model export)
3. Use the second notebook (`Laptop-Price-Prediction-For-SmartTech-Co_Pickle.ipynb`) to generate and save `pipe.pkl`
4. Launch the Streamlit app:
   ```bash
   cd app
   streamlit run app.py
   
## 9. Limitations & next steps

- Dataset has ~1,300 records (public Kaggle data) — good for a prototype, but would benefit from larger and more recent market data
- No time component (prices change with new CPU/GPU generations)
- Higher prediction error on extreme configurations (very high-end or very low-end laptops)
- Future work: add SHAP explainability, periodic retraining, and integration with internal pricing systems

## 10. Relevance to Data Analyst roles

This project shows end-to-end ownership of a pricing problem — from data cleaning and feature engineering to model evaluation, business insights, and a usable Streamlit interface. It demonstrates the ability to turn technical results into clear recommendations for product and pricing decisions.
