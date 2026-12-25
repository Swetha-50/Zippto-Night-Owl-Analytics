\# 🌙 Zippto – Night Owl Analytics



\### Late-Night Delivery: Growth, Customer Behaviour and Operational Performance



\## 📌 Project Overview



Zippto – Night Owl Analytics is a data analytics project focused on understanding late-night food delivery operations, customer behaviour, order patterns and delivery performance.



The project uses Python-based data analysis and an interactive Streamlit dashboard to identify patterns in late-night orders and compare performance across different cities and order sources.



\## 🎯 Project Objectives



\- Analyse late-night order trends between 10 PM and 6 AM.

\- Measure night order share and customer repeat behaviour.

\- Compare App and Legacy POS order sources.

\- Evaluate delivery performance and on-time delivery rates.

\- Understand order status distribution.

\- Analyse GMV across different order sources.

\- Explore city-wise late-night financial proxies.



\## 🛠️ Tools and Technologies



| Technology | Purpose |

|---|---|

| Python | Data analysis |

| Pandas | Data cleaning and manipulation |

| NumPy | Numerical operations |

| Plotly | Interactive visualizations |

| Streamlit | Interactive dashboard |

| Jupyter Notebook | Exploratory data analysis |

| Git and GitHub | Version control and project hosting |



\## 📊 Analysis Methodology



1\. \*\*Data Preparation:\*\* Loaded the dataset, standardized column names and processed timestamps into Indian Standard Time (IST).

2\. \*\*Exploratory Data Analysis:\*\* Examined order volumes, order statuses, customer activity and order sources.

3\. \*\*Night Order Analysis:\*\* Classified orders between 10 PM and 6 AM as night orders.

4\. \*\*Customer Behaviour:\*\* Analysed repeat purchasing patterns among night-order customers.

5\. \*\*Source Comparison:\*\* Compared App and Legacy POS order volumes and average GMV.

6\. \*\*Delivery Performance:\*\* Calculated on-time delivery rates and average delivery time.

7\. \*\*Financial Proxy Analysis:\*\* Calculated a city-wise night contribution proxy using GMV minus discounts plus delivery fees. This is a proxy, not actual profit or contribution margin.

8\. \*\*Dashboard Development:\*\* Built an interactive Streamlit dashboard with filters and visualizations.



\## 📈 Key Findings



The following figures are from the dashboard's displayed overall view:



| KPI | Result |

|---|---:|

| Delivered Orders | 316,981 |

| Night Order Share | 19.51% |

| Night Repeat Rate | 60.52% |

| Experiment Lift | Not available |



\### Key Observations



\- Night orders account for 19.51% of total orders in the displayed dataset.

\- The night repeat rate is 60.52%, indicating substantial repeat purchasing among night-order customers.

\- The dashboard compares order activity between App and Legacy POS.

\- Delivery performance is evaluated using promised and actual delivery times.

\- Experiment Lift is unavailable in the current analysis because a usable test group is not available.



\## 📊 Dashboard Features



\- Interactive city and order-source filters.

\- Key Performance Indicator (KPI) cards.

\- Order status distribution.

\- Night orders by hour.

\- Customer repeat behaviour.

\- App vs Legacy POS comparison.

\- Delivery performance analysis.

\- Revenue and GMV analysis.

\- Night contribution proxy by city.

\- Filtered delivered-order data.



\## 🚀 Live Dashboard



\*\*Explore the deployed interactive dashboard:\*\*



\[Open Zippto Night Owl Analytics Dashboard](https://swetha-50-zippto-night-owl-analytics-dashboardapp-2gxoa9.streamlit.app)



\## 📷 Dashboard Screenshots



Screenshots will be available in the `outputs/screenshots/` directory.



\- Dashboard Overview

\- Order Status Distribution

\- Night Orders by Hour

\- Customer Repeat Behaviour

\- Delivery Performance

\- Revenue Analysis



\## 💻 Run the Project Locally



Clone the repository:



```bash

git clone https://github.com/Swetha-50/Zippto-Night-Owl-Analytics.git

```



Navigate to the project directory:



```bash

cd Zippto-Night-Owl-Analytics

```



Install the dependencies:



```bash

pip install -r requirements.txt

```



Run the Streamlit dashboard:



```bash

python -m streamlit run dashboard/app.py

```



\## 📁 Project Structure



```text

Zippto-Night-Owl-Analytics/

│

├── cleaned\_data/

│   └── cleaned\_orders.csv

│

├── dashboard/

│   └── app.py

│

├── notebooks/

│

├── outputs/

│   └── screenshots/

│

├── reports/

│

├── requirements.txt

└── README.md

```



\## 🔮 Future Improvements



\- More detailed city-wise operational analysis.

\- Improved delivery demand forecasting.

\- Additional customer segmentation.

\- More comprehensive cost and profitability analysis, subject to availability of cost data.



\## 👩‍💻 Author



\*\*Swetha Thiruvenkatam\*\*



GitHub: \[Swetha-50](https://github.com/Swetha-50)



\---



\*Built with Python, Pandas, Plotly and Streamlit.\*

