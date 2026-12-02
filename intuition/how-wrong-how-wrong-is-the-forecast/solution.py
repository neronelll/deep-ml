def wrongness(forecast, actual):
    return sum([abs(j - i)**2 for j,i in zip(forecast,actual)]) / len([abs(j - i) for j,i in zip(forecast,actual)])

