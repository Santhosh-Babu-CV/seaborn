import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use('fivethirtyeight')

data=sns.load_dataset('tips')

sns.relplot(x='total_bill',y='tip',kind='scatter',data=data)

sns.relplot(x='total_bill',y='tip',hue='smoker',data=data)

sns.relplot(x='total_bill',y='tip',hue='smoker',style='sex',data=data)

#sns.relplot(x='total_bill',y='tip',hue='smoker',style='sex',size='size',data=data)

sns.scatterplot(x='total_bill',y='tip',hue='smoker',data=data)

plt.show()