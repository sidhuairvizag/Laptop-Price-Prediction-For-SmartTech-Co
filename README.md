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

