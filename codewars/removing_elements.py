def remove_every_other(my_list):
    new_list = []
    first_elem = my_list[0]
    for index, i in enumerate(my_list):
        if index % 2 == 1:
            continue
        else:
            new_list.append(i)
    return new_list