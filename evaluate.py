from metrics import hitrate_at_3

def evaluate(y_pred, y_true, groups):
    return hitrate_at_3(y_true, y_pred, groups)