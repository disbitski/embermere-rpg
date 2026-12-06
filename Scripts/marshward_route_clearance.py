"""Conservative visible-bounds protection for axis-aligned walking corridors."""


def require_ordered_route(layout):
    """Tie the nine probe/corridor legs to the authored greybox roles."""
    route = [tuple(point) for point in layout['route']]
    blocks = {label: (pos, size) for label, pos, size, _ in layout['blocks']}
    kit = {label: (kind, pos, yaw) for label, kind, pos, yaw in layout['kit']}

    def top(label):
        (x, y, z), size = blocks[label]
        return x, y, z + size[2] / 2

    def ramp_pivot(label, expected_yaw):
        kind, pos, yaw = kit[label]
        if kind != 'Ramp' or yaw % 360 != expected_yaw:
            raise ValueError(f'{label} does not match its authored ramp orientation')
        return pos

    arrival = top('ArrivalIsland')
    if not route or route[0] != arrival or route[-1] != arrival:
        raise ValueError('Causeway route must open and close at arrival')

    ax, ay, az = ramp_pivot('ArrivalRamp', 90)
    rx, ry, rz = ramp_pivot('ReturnRamp', 180)
    ruin = top('RuinIsland')
    east_x, _, east_z = top('EastReturn')
    _, south_y, south_z = top('SouthReturn')
    # The 600 cm wedge rises 120 cm along local +X from its base-center pivot.
    expected = [arrival, (ax, ay - 300, az), (ax, ay + 300, az + 120),
                tuple(kit['Span07'][1]), ruin, (rx - 300, ry, rz + 120),
                (rx + 300, ry, rz), (east_x, ry, east_z),
                (east_x, south_y, south_z), arrival]
    if len(route) != len(expected):
        raise ValueError(f'Expected {len(expected)} ordered route waypoints, got {len(route)}')
    for index, (actual, required) in enumerate(zip(route, expected)):
        if actual != required:
            raise ValueError(f'Waypoint {index} must match its greybox anchor {required}, got {actual}')
    return route


def overlaps_corridor(center, extent, start, end, half_width, margin):
    if start[0] == end[0] and start[1] != end[1]:
        lo = (start[0]-half_width-margin, min(start[1],end[1])-margin)
        hi = (start[0]+half_width+margin, max(start[1],end[1])+margin)
    elif start[1] == end[1] and start[0] != end[0]:
        lo = (min(start[0],end[0])-margin, start[1]-half_width-margin)
        hi = (max(start[0],end[0])+margin, start[1]+half_width+margin)
    else:
        raise ValueError('Expected a nonzero axis-aligned route segment')
    return all(center[i]+extent[i] >= lo[i] and center[i]-extent[i] <= hi[i] for i in range(2))
