import psutil #for cup metrics and thresholds
#print(psutil.cpu_times())
#print(dir(psutil)) do see what this particular module can do
#print(psutil.subprocess.__doc__) to explore what this particular type can do

for i in range(5):
   print(psutil.cpu_percent(interval=1, percpu=True)) #cpu usage percentage for each cpu core

