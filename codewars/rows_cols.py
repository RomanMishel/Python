def seats_in_theater(tot_cols, tot_rows, col, row):
    rows_behind = tot_rows - row
    total_col = tot_cols - col + 1
    return rows_behind * total_col