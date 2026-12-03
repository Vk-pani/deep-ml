def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    n = len(forecast)
    error = 0
    for i in range(n):
        e = (forecast[i]-actual[i])**2
        error += e
    error /= n
    return error
