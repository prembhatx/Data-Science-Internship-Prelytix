# styling plots and making side-by-side subplots
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [10, 20, 15], label="Sales")
plt.title("Q1 Sales Report", fontsize=16, fontweight="bold")
plt.xlabel("Month", fontsize=12)
plt.ylabel("Revenue ($)", fontsize=12)

plt.xlim(0, 4)
plt.ylim(0, 25)
plt.xticks([1, 2, 3], ["Jan", "Feb", "Mar"])
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.show()

# 1x2 subplot grid
fig, ax = plt.subplots(nrows=1, ncols=2, figsize=(10, 4))

ax[0].plot([1, 2, 3], [3, 2, 1], color="blue")
ax[0].set_title("Descending")

ax[1].plot([1, 2, 3], [1, 2, 3], color="red")
ax[1].set_title("Ascending")

plt.tight_layout()
plt.savefig("my_subplots.png", dpi=300)
plt.show()
