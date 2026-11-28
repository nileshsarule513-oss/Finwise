def future_value(monthly, rate, months, initial=0):
    r = rate / 1200
    return initial*(1+r)**months + (monthly*months if r == 0 else monthly*((1+r)**months-1)/r)

def emi(principal, rate, months):
    r = rate / 1200
    return principal/months if r == 0 else principal*r/(1-(1+r)**(-months))

def goal_payment(target, initial, rate, months):
    r = rate / 1200
    gap = max(0, target-initial*(1+r)**months)
    return gap/months if r == 0 else gap*r/((1+r)**months-1)
