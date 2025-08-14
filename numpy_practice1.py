import numpy as np
x=3
y=np.sin(x)
print(f'The sine of 3 is {y}')

import numpy as np 
import matplotlib.pyplot as plt

#

x=[1,2,3,4,5,6,7,8,9,10]
y=[5,2,4,4,8,7,4,8,10,9]
plt.plot(x,y)
plt.xlabel('Time(min)')
plt.ylabel('Temperature(degc)')
plt.title('THE GRAPH OF TEMPERATURE AGAINST TIME')
plt.grid(True)
plt.show()
