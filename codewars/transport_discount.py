def rental_car_cost(d):
    cost = 40
    if d >= 7:
        discount = 50
        total = d * cost - discount
        return total
    elif d <= 6 and d >= 3:
        discount = 20
        total = d * cost - discount
        return total
    else:
        total = d * cost
        return total