# trying bar chart and pie chart in matplotlib
import matplotlib.pyplot as plt

items = ["Apples", "Bananas", "Cherries"]
cnt = [40, 25, 15]

plt.bar(items, cnt, color=["red", "yellow", "darkred"])
plt.title("Fruit Inventory")
plt.xlabel("Fruit")
plt.ylabel("Count")
plt.show()

plt.pie(cnt, labels=items, autopct="%1.1f%%", explode=[0.1, 0, 0])
plt.title("Fruit Share")
plt.show()
