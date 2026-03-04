def calc_line_total(item):
    """Atgriež qty - price katram produktam"""
    return item['qty'] * item['price']

def calc_grand_total(items):
    """Summē visus line totals (kopējo summu)"""
    total = 0
    for item in items:
        total += calc_line_total(item)
    return total

def count_units(items):
    """Saskaita kopējo vienību (daudzumu) skaitu sarakstā"""
    units = 0
    for item in items:
        units += item['qty']
    return units