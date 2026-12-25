def visit_cost(visit_fee, vaccines=0,vaccine_price=25):
    total = visit_fee+(vaccines*vaccine_price)
    return total