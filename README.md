# 🚀 Funnel Analytics Project

End-to-end product analytics pipeline that simulates user behavior, tracks funnel events, and generates conversion insights across acquisition channels and devices.

This project replicates how real product/data teams analyze:

- User acquisition performance  
- Funnel drop-offs  
- Conversion efficiency  
- Time-to-purchase behavior  

Built using **Flask + PostgreSQL + SQL + Python Visualization**.

---

# 📊 Project Objectives

- Simulate 1,000+ users with behavioral events  
- Track funnel stages (Signup → View → Cart → Purchase)  
- Analyze conversion by source & device  
- Measure time taken to convert  
- Visualize performance through dashboards  

---

# 🧠 Funnel Stages Modeled

1. User Signup  
2. Page View  
3. Add to Cart  
4. Purchase  

Each user progresses probabilistically — mimicking real product funnels.

---

# 📈 Key Insights & Visualizations

---

## 1️⃣ Conversion Rate by Source & Device

Identifies which acquisition channels produce the highest-quality users.

![Conversion Rate](analysis/conversion_rate_by_source_device.png)

**Insights:**

- Facebook Mobile shows the highest conversion rate  
- LinkedIn Mobile performs strongly for high-intent users  
- Desktop traffic converts lower across most sources  
- Twitter Desktop shows weakest purchase efficiency  

👉 Marketing takeaway: prioritize mobile acquisition spend.

---

## 2️⃣ Purchasers Volume by Source & Device

Shows total buyers generated from each segment.

![Purchasers Volume](analysis/purchasers_by_source_device.png)

**Insights:**

- Facebook Mobile drives the highest purchase volume  
- LinkedIn Desktop produces high-value but fewer users  
- Google traffic distributes evenly but converts moderately  
- Twitter contributes lowest purchasing users overall  

👉 Growth takeaway: volume ≠ efficiency — optimize both.

---

## 3️⃣ Median Time to Conversion

Measures how long users take to convert after signup.

![Median Conversion Time](analysis/median_time_to_conversion.png)

**Insights:**

- Google Desktop converts fastest  
- Facebook Desktop users take longest to purchase  
- LinkedIn users show slower but steady conversion  
- Mobile users generally convert faster than desktop  

👉 Product takeaway: streamline desktop purchase UX.

---

## 4️⃣ Combined Funnel Dashboard

Unified visualization comparing:

- Conversion rate  
- Purchasers volume  
- Time to convert  

![Funnel Dashboard](analysis/funnel_dashboard.png)

**Insights:**

- Best converters ≠ fastest converters  
- Mobile drives both speed & efficiency  
- Desktop drives slower but sometimes higher-value conversions  
- Channel performance varies heavily by device  

👉 Strategy: segment optimization by source × device.

---

# 🏗️ System Architecture

Pipeline flow:

1. Backend API tracks users & events  
2. PostgreSQL stores behavioral data  
3. SQL builds analytical views  
4. Python generates dashboards  

This mirrors a real production analytics stack.

---

# ⚙️ Tech Stack

**Backend**
- Flask  
- SQLAlchemy  
- PostgreSQL  

**Data Layer**
- SQL (CTEs, Views, Aggregations)

**Simulation**
- Python event generator

**Visualization**
- Pandas  
- Matplotlib  

---

# 🔍 Analytical Queries Implemented

- Funnel conversion analysis  
- Cohort analysis by source  
- Cohort analysis by device  
- Purchasers segmentation  
- Time-to-conversion tracking  
- Conversion summary views  

---

# 📦 Data Simulation

Synthetic dataset includes:

- 1,000+ users  
- Multi-source acquisition  
- Device segmentation  
- Event timestamps  
- Purchase delays  

This enables realistic behavioral modeling.

---

# 🚀 How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Start backend
python backend/app.py

# Simulate users & events
python scripts/simulate.py

# Generate dashboards
python analysis/conversion_dashboard.py
