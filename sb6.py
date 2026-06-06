import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use('fivethirtyeight')

flights=sns.load_dataset('flights')

x=flights.pivot_table(index='year',columns='month',values='passengers',aggfunc='sum')

#sns.heatmap(x)

#sns.heatmap(x,cbar=False,linewidth=0.5)

#sns.heatmap(x,cbar=False,linewidth=0.5,annot=True,fmt='d')

sns.heatmap(x,cbar=False,linewidth=0.5,annot=True,fmt='d',cmap='viridis')

plt.show()