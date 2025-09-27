import pandas as pd
df = pd.read_csv(r"C:\Users\STUDENT.hp\Desktop\products.csv")
product_columns = ['facecream', 'facewash', 'toothpaste', 'bathing_soap', 'shampoo', 'moisturizer']
total_sales= df[product_columns].sum()
max_sales_product = total_sales.idxmax()
min_sales_product = total_sales.idxmin()
print(f"Product with Maximum Sales: {max_sales_product}")
print(f"Product with Minimum Sales: {min_sales_product}")
#2. Month with maximum sale for moisturizer
max_moisturizer_month = df.loc[df['moisturizer'].idxmax(), 'month_number']
print(f"Month with Maximum Sales for 'moisturizer': {max_moisturizer_month}")
#3. Month with minimum sale for toothpaste
min_toothpaste_month = df.loc[df['toothpaste'].idxmin(), 'month_number']
print(f"Month with Minimum Sales for 'toothpaste': (min_toothpaste_month}")
#4. Count shampoo sales above 2000
shampoo_sales_above_2000 = (df['shampoo'] >2000).sum()
print(f"Number of months shampoo sales were above 2000: {shampoo_sales_above_2000}")