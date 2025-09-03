CATEGORICAL_FEATURES = [
  'bySelf',
  'companyID',
  'corporateTariffCode',
  'frequentFlyer',
  'nationality',
  'isAccess3D',
  'isVip',
  'miniRules0_statusInfos',
  'miniRules1_statusInfos',
  'pricingInfo_isAccessTP',
  'profileId',
  'searchRoute',
  'sex',
  'legs0_segments0_cabinClass',
  'legs1_segments0_cabinClass',

  # Leg 0 segments 0-1
  'legs0_segments0_aircraft_code', 'legs0_segments0_arrivalTo_airport_city_iata',
  'legs0_segments0_arrivalTo_airport_iata', 'legs0_segments0_departureFrom_airport_iata',
  'legs0_segments0_marketingCarrier_code', 'legs0_segments0_operatingCarrier_code',
  'legs0_segments0_flightNumber',
  'legs0_segments1_aircraft_code', 'legs0_segments1_arrivalTo_airport_city_iata',
  'legs0_segments1_arrivalTo_airport_iata', 'legs0_segments1_departureFrom_airport_iata',
  'legs0_segments1_marketingCarrier_code', 'legs0_segments1_operatingCarrier_code',
  'legs0_segments1_flightNumber',
  # Leg 1 segments 0-1
  'legs1_segments0_aircraft_code', 'legs1_segments0_arrivalTo_airport_city_iata',
  'legs1_segments0_arrivalTo_airport_iata', 'legs1_segments0_departureFrom_airport_iata',
  'legs1_segments0_marketingCarrier_code', 'legs1_segments0_operatingCarrier_code',
  'legs1_segments0_flightNumber',
  'legs1_segments1_aircraft_code', 'legs1_segments1_arrivalTo_airport_city_iata',
  'legs1_segments1_arrivalTo_airport_iata', 'legs1_segments1_departureFrom_airport_iata',
  'legs1_segments1_marketingCarrier_code', 'legs1_segments1_operatingCarrier_code',
  'legs1_segments1_flightNumber',
]

CONTINUOUS_FEATURES = [
  'legs0_duration',
  'legs1_duration',
  'miniRules0_monetaryAmount',
  'miniRules1_monetaryAmount',
  'miniRules0_percentage',
  'taxes',
  'totalPrice',
]

DATETIME_FEATURES = [
    "legs0_arrivalAt",
    "legs0_departureAt",
    "legs1_arrivalAt",
    "legs1_departureAt",
]

BAGGAGE_FEATURES = [
    "legs0_segments0_baggageAllowance_quantity",
    "legs1_segments0_baggageAllowance_quantity",
]

TARGET = ["selected"]
GROUP_ID = ["ranker_id"]

def get_read_cols():
    features = GROUP_ID + CATEGORICAL_FEATURES + CONTINUOUS_FEATURES + DATETIME_FEATURES + BAGGAGE_FEATURES
    read_cols = features + TARGET
    return read_cols
