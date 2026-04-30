import pandas as pd
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "sales": [200, 350, 300, 500, 450]
})

# style
plt.style.use("ggplot")

# sort data 
sorted_data = data.sort_values(by="sales", ascending=True)

# figure size
plt.figure(figsize=(10,5))

# title
plt.title("Sales Analysis by Month", fontweight="bold")

# plot data
plt.plot(sorted_data["month"], sorted_data["sales"],
         color="blue", linestyle="--", marker="^", linewidth=1.7)

# labels
plt.xlabel("Months")
plt.ylabel("Sales")

# grid
plt.grid(axis="y", alpha=0.7)

# show values
for i, value in enumerate(sorted_data["sales"]):
    plt.text(i, value, str(value), ha='center', va='bottom')

plt.tight_layout()
plt.show()