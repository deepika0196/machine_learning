import pandas as pd
import plotly.express as px

# 1. LOAD THE DATA (This fixes the NameError)
tips = px.data.tips()

# 2. Tell Pandas to use Plotly as the plotting engine
pd.options.plotting.backend = "plotly"

# 3. Create the plot
fig = tips.plot(kind='scatter', x='total_bill', y='tip')

# 4. Display the plot (Required in standard scripts)
fig.show()