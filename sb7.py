import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use('fivethirtyeight')

flights=sns.load_dataset('flights')

x=flights.pivot_table(index='year',columns='month',values='passengers',aggfunc='sum')

sns.clustermap(x)

sns.clustermap(x,metric='correlation')

sns.clustermap(x,z_score=0,annot=True,metric='correlation')

sns.clustermap(x,z_score=0,annot=True,row_cluster=False,metric='correlation')

sns.clustermap(x,z_score=0,annot=True,col_cluster=False,metric='correlation')

plt.show()