def divisible_by(numbers, divisor):
    even_list = []
    for i in numbers:
        if i % divisor == 0:
            even_list.append(i)
        else:
            continue
    return even_list