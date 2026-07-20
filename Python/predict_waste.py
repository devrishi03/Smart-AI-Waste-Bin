def predict(level):
    if level >= 80:
        return "Bin Full"
    elif level >= 50:
        return "Bin Half Full"
    else:
        return "Bin Empty"

print(predict(75))
