import matplotlib.pyplot as plt
slices=[50,20,15,10,5]
dept=['cse','CSBS','mech','civil','IT']
cols=['magenta','cyan','green','red','blue']
exp=[0,0.1,0,0,0.3]
plt.pie(slices,labels=dept,colors=cols,startangle=90,explode=exp,shadow=True,autopct='%.1ff%%')
plt.title('KRamakrishna college')
plt.legend()
plt.show()