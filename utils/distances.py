def manhattan(a, b):
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    #return (dx +dy)
    #return abs(dx + dy)
    return abs(dx) + abs(dy)


def euclidean(a, b):
    d_x = b[0] - a[0]
    d_y = b[1] - a[1]

    #distance = d_x**2 + d_y**2
    distance = (d_x**2 + d_y**2)**0.5
    return distance