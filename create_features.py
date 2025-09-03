import os
import polars as pl
import features


# create features
# save features for futher training 
def create_features(df: pl.DataFrame) -> pl.DataFrame:
  df = features.fill_missing_values(df)
  df = features.create_is_popular_feature(df)
  df = features.create_cabin_fees_feature(df)
  df = features.create_feature_is_major_carrier(df)
  df = features.create_feature_l0_seg(df)
  df = features.create_feature_is_min_segments(df)
  df = features.create_has_return_flight_feature(df)
  df = features.convert_bool_features_to_Int8(df)
  df = df.with_columns(features.legN_duration_to_seconds(df, n=0))
  df = df.with_columns(features.legN_duration_to_seconds(df, n=1))
  df = features.create_feature_is_frequent_flyer(df)
  df = features.create_tax_ration_feature(df)

  drop_cols = [
    "ranker_id",
    "legs0_duration",
    "legs1_duration",
    "frequentFlyer",
    "legs0_arrivalAt",
    "legs1_arrivalAt",
    "legs0_departureAt",
    "legs1_departureAt",
    "corporateTariffCode",
    "searchRoute",
    "legs0_segments0_cabinClass",
    "legs1_segments0_cabinClass",
  ]
  
  if "data" not in os.listdir():
    os.mkdir("data")
  
  df = df.drop(drop_cols)
  df.write_parquet("./data/features.parquet")

  return df