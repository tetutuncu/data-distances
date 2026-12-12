def manhattan(a, b):
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    #return (dx +dy)
    #return abs(dx + dy)
    return abs(dx) + abs(dy)