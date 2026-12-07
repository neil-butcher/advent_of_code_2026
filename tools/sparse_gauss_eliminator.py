

def _normalise_row(row, pivot):
    value = row[pivot]
    for x in row: row[x] /= value

def _eliminate_pivot_from_row(row, pivot, seed):
    if row == seed: return
    if pivot not in row: return
    factor = row[pivot]/seed[pivot]

    for x in seed:
        if x not in row:
            row[x] = 0
        row[x] -= seed[x]*factor
    assert row[pivot] == 0
    row.pop(pivot)

def _pick_pivot(row, result_row=0):
    return next(i for i in row if i is not result_row and row[i]!=0)

def gauss_eliminate_sparse_rows(rows, result_row=0):
    pivots = {}
    for row in rows:
        pivot = _pick_pivot(row, result_row)
        pivots[pivot] = row
        _normalise_row(row, pivot)
        for r in rows:
            _eliminate_pivot_from_row(r, pivot, seed=row)

    results ={p: r.get(result_row, 0)  for p,r in pivots.items()}
    return results

        