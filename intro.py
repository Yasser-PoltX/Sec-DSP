import matplotlib
matplotlib.use('TkAgg') 

import numpy as np
import matplotlib.pyplot as plt

n = np.arange(-5,6,1,dtype=float)
a1 = 0.8
a2 = 5
a3 =-0.8
a4 =-5

s1=a1**n
s2=a2**n
s3=a3**n
s4=a4**n

plt.figure(figsize=(10,10))

plt.subplot(2,2,1)
plt.stem(n,s1)
plt.xlabel('n')
plt.ylabel('s1[n]')
plt.title('Signal 1')
plt.grid(True)

plt.subplot(2,2,2)
plt.stem(n,s2)
plt.xlabel('n')
plt.ylabel('s2[n]')
plt.title('Signal 2')
plt.grid(True)  

plt.subplot(2,2,3)
plt.stem(n,s3)
plt.xlabel('n')
plt.ylabel('s3[n]')
plt.title('Signal 3')
plt.grid(True)

plt.subplot(2,2,4)
plt.stem(n,s4)
plt.xlabel('n')
plt.ylabel('s4[n]')
plt.title('Signal 4')
plt.grid(True)

plt.tight_layout()
plt.show()