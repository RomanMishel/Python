def human_years_cat_years_dog_years(human_years):
    total = []
    cat_years = 15
    dog_years = 15
    if human_years == 1:
        total.append(human_years)
        total.append(cat_years)
        total.append(dog_years)
    elif human_years == 2:
        total.append(human_years)
        total.append(cat_years + 9)
        total.append(dog_years + 9)
    elif human_years > 2:
        total.append(human_years)
        total.append(cat_years + 9 + ((human_years - 2) * 4))
        total.append(dog_years + 9 + ((human_years - 2) * 5 ))
    return total