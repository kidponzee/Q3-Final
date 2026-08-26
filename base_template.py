import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

df = pd.read_csv("Raw_Data.csv")
df_clean = df.drop_duplicates()
df_clean['Gross_Revenue'] = df_clean['Gross_Revenue'].fillna(0)
df_clean['Category'] = df_clean['Category'].fillna('Misc')

df_clean['VAT_Amount'] = df_clean['Gross_Revenue'] * 0.15
df_clean['Net_Sales'] = df_clean['Gross_Revenue'] - df_clean['VAT_Amount'] 
df_clean.to_csv("Cleaned_Data.csv", index=False)

summary = df_clean.groupby('Category')['Net_Sales'].sum()

pdf = PdfPages("Q3_Summary.pdf")
fig1, ax1 = plt.subplots(figsize=(8, 6))
fig1.suptitle('Q3 Executive Summary', fontsize=14, fontweight='bold')
summary.plot(kind='bar', ax=ax1, color='teal')
ax1.set_title('Volume by Category')
ax1.set_xlabel('Category')
ax1.set_ylabel('Net Sales (USD)')
plt.tight_layout()
pdf.savefig(fig1)
plt.close()
pdf.close()

print("Pipeline execution complete. Assets generated.")

