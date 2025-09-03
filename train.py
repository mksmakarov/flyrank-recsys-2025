from catboost import CatBoostRanker

def get_model() -> CatBoostRanker:
    params1 = {
        "iterations": 1000,
        "learning_rate": 0.02,
        "depth": 8,
        "l2_leaf_reg": 0.2,
        "eval_metric": 'PrecisionAt:top=3',
        "early_stopping_rounds": 100,
        "loss_function": 'YetiRankPairwise',
        "random_seed": 42,
        "verbose": True,
        "metric_period": 100,
    }

    model = CatBoostRanker(**params)
    return model

def fit(model: CatBoostRanker, groups_id):
    cat_features = [ 'bySelf', 'companyID', 'nationality', 'isAccess3D', 'isVip', 'miniRules0_statusInfos', 'miniRules1_statusInfos', 'pricingInfo_isAccessTP', 'profileId', 'sex', 'has_return_flight', 'is_frequent_flyer', 'is_corporate_tariff_code', 'is_popular_route', 'avg_cabin_class', 'is_major_carrier' ]
    model.fit(X, y, group_id=groups_id, cat_features=cat_features)
    return model

def main():
    model = get_model()
    model = fit(model)
    return model