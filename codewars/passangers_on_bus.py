def enough(cap, on ,wait):
    passangers = on + wait
    if cap >= passangers:
        return 0
    else:
        return abs(cap - passangers)