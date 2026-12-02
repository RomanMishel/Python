def count_squares(cuts):
    cube_cuts = cuts + 1
    cube_count = cube_cuts * cube_cuts * cube_cuts
    inner_side = max(cube_cuts - 2, 0)
    inner_count = inner_side * inner_side * inner_side
    final = cube_count - inner_count
    return final