import matplotlib.pyplot as plt
import numpy as np
overs=np.arange(1,11)
scores=[9,2,4,7,8,13,16,7,3,5]
plt.bar(overs,scores,color="red")
plt.title("INDIA SCORE OVER WISE")
plt.xlabel("OVER FROM 1 TO 10")
plt.ylabel("RUNS BASED ON OVERS")
plt.xticks(overs)
plt.grid(axis='y',linestyle="--")
plt.show()
