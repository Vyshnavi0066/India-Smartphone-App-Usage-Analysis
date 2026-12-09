import pandas as pd
import numpy as np
import sqlite3
import matplotlib.pyplot as plt

# 1. 10,000 Indian Smartphone Users Dataset (10 Popular Brands)
np.random.seed(42)
n = 10000

brand_list = [
    'Samsung', 'Xiaomi/Redmi', 'Vivo', 'Oppo', 'Realme', 
    'Motorola', 'Poco', 'OnePlus', 'Apple', 'Nothing'
]

brand_probs = [0.20, 0.19, 0.16, 0.12, 0.10, 0.06, 0.06, 0.05, 0.04, 0.02]

brands = np.random.choice(brand_list, n, p=brand_probs)
genders = np.random.choice(['Male', 'Female'], n, p=[0.58, 0.42])

price_segment = []
top_app = []
daily_hrs = []

for b in brands:
    if b in ['Xiaomi/Redmi', 'Realme', 'Poco', 'Motorola']:
        price_segment.append(np.random.choice(['Budget (<15K)', 'Mid-Range (15K-30K)'], p=[0.72, 0.28]))
        top_app.append(np.random.choice(['YouTube & Reels', 'UPI & Payments', 'Gaming (BGMI/FreeFire)', 'Shopping (Meesho/Flipkart)'], p=[0.38, 0.25, 0.22, 0.15]))
        daily_hrs.append(round(np.random.uniform(4.5, 7.5), 1))
    elif b in ['Samsung', 'Vivo', 'Oppo']:
        price_segment.append(np.random.choice(['Budget (<15K)', 'Mid-Range (15K-30K)', 'Premium (>30K)'], p=[0.35, 0.50, 0.15]))
        top_app.append(np.random.choice(['UPI & Payments', 'YouTube & Reels', 'Shopping (Amazon/Myntra)', 'OTT (Hotstar/JioCinema)'], p=[0.35, 0.30, 0.20, 0.15]))
        daily_hrs.append(round(np.random.uniform(4.0, 6.8), 1))
    else:  # OnePlus, Apple, Nothing
        price_segment.append(np.random.choice(['Mid-Range (15K-30K)', 'Premium (>30K)'], p=[0.25, 0.75]))
        top_app.append(np.random.choice(['UPI & Payments', 'OTT (Netflix/Prime)', 'Shopping (Amazon/Myntra)', 'Social (Instagram/LinkedIn)'], p=[0.35, 0.25, 0.20, 0.20]))
        daily_hrs.append(round(np.random.uniform(3.5, 6.0), 1))

df = pd.DataFrame({
    'User_ID': range(1001, 1001 + n),
    'Gender': genders,
    'Mobile_Brand': brands,
    'Price_Segment': price_segment,
    'Primary_App': top_app,
    'Daily_Screen_Hours': daily_hrs
})

df.to_csv('india_mobile_data.csv', index=False)

# 2. SQL Queries Run 
conn = sqlite3.connect(':memory:')
df.to_sql('users', conn, index=False, if_exists='replace')

print("--- 1. MALE VS FEMALE RATIO ---")
df_gender = pd.read_sql_query("SELECT Gender, COUNT(*) AS Users, ROUND(100.0*COUNT(*)/10000, 2) AS Pct FROM users GROUP BY Gender;", conn)
print(df_gender.to_string(index=False))

print("\n--- 2. TOP 10 MOBILE BRANDS IN INDIA ---")
df_brand = pd.read_sql_query("SELECT Mobile_Brand, COUNT(*) AS Users, ROUND(100.0*COUNT(*)/10000, 2) AS Share_Pct FROM users GROUP BY Mobile_Brand ORDER BY Users DESC;", conn)
print(df_brand.to_string(index=False))

print("\n--- 3. MOST USED APPS ---")
df_apps = pd.read_sql_query("SELECT Primary_App, COUNT(*) AS Users, ROUND(AVG(Daily_Screen_Hours), 2) AS Avg_Hrs FROM users GROUP BY Primary_App ORDER BY Users DESC;", conn)
print(df_apps.to_string(index=False))

# 3. 3-Chart Dashboard Image Save Cheyadam
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle('India Smartphone Market (10 Brands), Gender & App Usage Analysis', fontsize=13, fontweight='bold')

ax1.barh(df_brand['Mobile_Brand'], df_brand['Share_Pct'], color='#3498db')
ax1.invert_yaxis()
ax1.set_title('Top 10 Mobile Brands Share (%)')
ax1.set_xlabel('Market Share (%)')

ax2.pie(df_gender['Users'], labels=[f"Male ({df_gender['Pct'][0]}%)", f"Female ({df_gender['Pct'][1]}%)"], colors=['#2980b9', '#e84393'], autopct='%1.1f%%')
ax2.set_title('Buyer Gender Split')

ax3.barh(df_apps['Primary_App'], df_apps['Users'], color='#2ecc71')
ax3.invert_yaxis()
ax3.set_title('Most Used App Categories')
ax3.set_xlabel('Users')

plt.tight_layout()
plt.savefig('mobile_dashboard.png', dpi=300)
print("\nDONE! Saved india_mobile_data.csv and mobile_dashboard.png!")