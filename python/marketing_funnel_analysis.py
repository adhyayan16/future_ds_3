import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(
    "Dataset/marketing_campaign_upgraded.xlsx"
)

conversion = df.groupby(
    "Marketing_Channel"
)["Lead_Conversion_%"].mean()

conversion.plot(
    kind="bar",
    figsize=(8,5)
)

plt.title("Average Conversion Rate")

plt.ylabel("%")

plt.savefig("Charts/conversion_rate.png")

plt.show()