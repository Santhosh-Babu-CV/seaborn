import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use('fivethirtyeight')

tips=sns.load_dataset('tips')

sns.catplot(x='day',y='tip',kind='strip',data=tips)

sns.catplot(x='day',y='tip',kind='swarm',hue='sex',data=tips)

#sns.swarmplot(x='day',y='tip',data=tips)

plt.show()