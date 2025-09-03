import polars as pl

def create_has_return_flight_feature(df: pl.DataFrame) -> pl.DataFrame:
    return df.with_columns(
            df["searchRoute"].str.count_matches("/").cast(pl.Int8).alias("has_return_flight")
            )

def convert_bool_features_to_Int8(df):
    cols_to_cast = ["isAccess3D", "isVip", "sex", 'bySelf']
    df = df.with_columns(
        pl.col(cols_to_cast).cast(pl.Int8)
        )
    return df

def legN_duration_to_seconds(df: pl.DataFrame, n: int = 0) -> pl.Series:
    legN_duration_seconds = df.with_columns([
        # Split by '.' into [day, hh:mm:ss] OR only hh:mm:ss
        pl.when(
            pl.col(f"legs{n}_duration").str.contains(r"\."))
            .then(pl.col(f"legs{n}_duration").str.split("."))
        .otherwise(
            pl.concat_list([
                pl.lit(["0"]).cast(pl.List(pl.Utf8)),  # Ensure it's list[str]
                pl.col(f"legs{n}_duration").str.split(".")
            ])
        )
        .alias("parts")
    ]).with_columns([
        pl.col("parts").list.get(0).cast(pl.Int32).alias("days"),
        pl.col("parts").list.get(1).alias("time_str"),
    ]).with_columns([
        pl.col("time_str").str.split(":").alias("hms")
    ]).with_columns([
        pl.col("hms").list.get(0).cast(pl.Int32).alias("hours"),
        pl.col("hms").list.get(1).cast(pl.Int32).alias("minutes"),
        pl.col("hms").list.get(2).cast(pl.Int32).alias("seconds"),
    ]).with_columns([
        (pl.col("days")*86400 +
        pl.col("hours")*3600 +
        pl.col("minutes")*60 +
        pl.col("seconds")).alias(f"legs{n}_duration_seconds")
    ]).select([f"legs{n}_duration_seconds"])
    
    return legN_duration_seconds


def fill_missing_values(df):
    return df.with_columns(
        pl.col("corporateTariffCode").is_not_null().cast(pl.Int8).alias("is_corporate_tariff_code"),
        pl.col("miniRules0_statusInfos").cast(pl.Int8).fill_null(0),
        pl.col("miniRules1_statusInfos").cast(pl.Int8).fill_null(0),
        (pl.col("pricingInfo_isAccessTP") == 1).cast(pl.Int8).fill_null(0),
        (pl.col("miniRules0_monetaryAmount").fill_null(0) +
            pl.col("miniRules1_monetaryAmount").fill_null(0)).alias("total_fees"),
        pl.col("miniRules0_percentage").fill_null(0),
    )

def create_is_popular_feature(df):
    return df.with_columns(
        pl.col("searchRoute").is_in(["MOWLED/LEDMOW", "LEDMOW/MOWLED", "MOWLED", "LEDMOW", "MOWAER/AERMOW"])
            .cast(pl.Int32).alias("is_popular_route")
    )

def create_cabin_fees_feature(df):
    return df.with_columns(
        pl.mean_horizontal(["legs0_segments0_cabinClass", "legs1_segments0_cabinClass"])
        .cast(pl.Utf8)
        .cast(pl.Categorical)
        .alias("avg_cabin_class"),
        (pl.col("legs0_segments0_cabinClass").fill_null(0) -
            pl.col("legs1_segments0_cabinClass").fill_null(0)).alias("cabin_class_diff"),
  )

def create_tax_ration_feature(df: pl.DataFrame) -> pl.DataFrame:
    return df.with_columns(
            (pl.col("taxes") / pl.col("totalPrice")).round(2).alias("tax_ratio"),
        )

def create_feature_is_frequent_flyer(df):
    return df.with_columns(
        pl.when(pl.col('frequentFlyer').is_null())
            .then(0)
            .otherwise(1)
            .alias("is_frequent_flyer")
    )

def convert_search_route_feature(df):
    return df.with_columns(
        pl.col('searchRoute').str.split("/").list.get(0)
    )

def create_feature_is_major_carrier(df):
    if "legs0_segments0_marketingCarrier_code" in df.columns:
        return df.with_columns(
            pl.col("legs0_segments0_marketingCarrier_code").is_in(["SU", "S7", "U6"])
                .cast(pl.Int32).alias("is_major_carrier")
        )
    else:
        return df.with_columns(pl.lit(0).alias("is_major_carrier"))

def create_feature_l0_seg(df):
    # Precompute marketing carrier columns check
    mc_cols = [f'legs{l}_segments{s}_marketingCarrier_code' for l in (0, 1) for s in range(4)]
    mc_exists = [col for col in mc_cols if col in df.columns]

    return df.with_columns(
        (pl.sum_horizontal(pl.col(col).is_not_null().cast(pl.UInt8) for col in mc_exists)
            if mc_exists else pl.lit(0)).alias("l0_seg")
    )

def create_feature_baggage_allowance_quantity(df):
    return df.with_columns(
        (pl.col("legs0_segments0_baggageAllowance_quantity").fill_null(0) +
            pl.col("legs1_segments0_baggageAllowance_quantity").fill_null(0)).alias("baggage_total")
    )

def create_feature_is_min_segments(df):
    return df.with_columns(
        (pl.col("l0_seg") == pl.col("l0_seg").min().over("ranker_id")).cast(pl.Int32).alias("is_min_segments")
    )