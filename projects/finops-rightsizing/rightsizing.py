def savings(rows):
    return sum(max(0,r['cost']-r['needed_cost']) for r in rows)
