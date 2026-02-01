import pandas as pd

# قراءة البيانات من ملف Excel
data = pd.read_excel("data/raw/sales_data.xlsx")

# التأكد من الأعمدة والبيانات
print("Columns:", data.columns.tolist())
print("First 5 rows:")
print(data.head())

# إنشاء عمود إجمالي المبيعات لكل صف
data['total'] = data['quantity'] * data['price']

# إجمالي المبيعات الكلي
total_sales = data['total'].sum()
print("\nTotal Sales:", total_sales)

# أفضل منتج من حيث إجمالي المبيعات
best_product = data.groupby('product')['total'].sum().idxmax()
print("Best Product:", best_product)

# حفظ النتائج في ملف Excel جديد
summary = pd.DataFrame({
    'Total Sales': [total_sales],
    'Best Product': [best_product]
})
summary.to_excel("data/sales_summary.xlsx", index=False)
print("\nSummary saved to data/sales_summary.xlsx")
