# checking monthly sales for 4 products using numpy
import numpy as np

sales = np.random.randint(100, 1000, size=(12, 4))
print(sales)

# month with highest total sales
m_total = sales.sum(axis=1)
print(np.argmax(m_total))

# product with lowest total sales
p_total = sales.sum(axis=0)
print(np.argmin(p_total))

# months where all 4 products sold > 500
good = np.all(sales > 500, axis=1)
print(np.where(good)[0])
