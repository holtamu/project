
import numpy as np
import matplotlib.pyplot as plt

def plotSinWave(**kwargs):
    """
    plot sine wave
    y = a sin(2 pi f t + t_0) + b
    """
    amp = kwargs.get("amp", 1)
    freq = kwargs.get("freq", 1)
    endTime = kwargs.get("endTime", 1)
    sampleTime = kwargs.get("smapleTime", 0.01)
    startTime = kwargs.get("startTime", 0)
    bias = kwargs.get("bias", 0)
    figsize = kwargs.get("figsize", (12, 6))
    
    time = np.arange(startTime, endTime, sampleTime)
    result = amp * np.sin(2 * np.pi * freq * time + startTime) + bias

    plt.figure(figsize=(12, 6))
    plt.plot(time, result)
    plt.grid(True)
    plt.xlabel("time")
    plt.ylabel("sin")
    plt.title('한글테스트' + str(amp) + "*sin(2*pi" + str(freq) + " *t+" + str(startTime) + ")+" + str(bias))
    plt.show()

if __name__ =="__main__":
    print("hello world~!!")
    print("this is test graph!!")
    plotSinWave(amp=1, entTime=2)
