import seaborn as sns
import pandas as pd 
import cufflinks as cf 
import numpy as np
from plotly.offline import iplot

cf.go_offline()

df = pd.DataFrame(np.random.randn(50, 3), columns=['A', 'B', 'C'])
df.iplot(kind='line', title='Simple Interactive Line Plot', xTitle='Index', yTitle='Values')



