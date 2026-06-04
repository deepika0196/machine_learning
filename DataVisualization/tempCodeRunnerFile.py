tips = sns.load_dataset('tips')
# tips[['total_bill']].iplot()
# tips.groupby('day')['tip'].mean().iplot(kind = 'bar')
# tips.iplot(kind='scatter',x ='total_bill',y = 'tip',mode = 'markers')

# tips[['total_bill','day']].iplot(kind = 'box',x = 'total_bill',y = 'day')
