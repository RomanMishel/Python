def warn_the_sheep(queue):
    wolf = queue.index("wolf")
    length = len(queue)
    if queue[-1] == "wolf":
        return "Pls go away and stop eating my sheep"
    else:
        sheep = length - wolf - 1
        return f"Oi! Sheep number {sheep}! You are about to be eaten by a wolf!"