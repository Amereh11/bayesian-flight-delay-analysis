# Course Project 3 - Motasem Amereh
# Predicting flight delays using Bayes' rule.

weather = ['Sunny', 'Cloudy', 'Rainy', 'Snowy', 'Hail']
prior = [0.40, 0.25, 0.20, 0.10, 0.05]
delay = [0, 10, 30, 60, 120]  # Minutes for each actual weather

# Rows are actual weather; columns are forecast weather.
likelihood = [
    [0.70, 0.20, 0.05, 0.03, 0.02],
    [0.15, 0.60, 0.20, 0.03, 0.02],
    [0.05, 0.15, 0.65, 0.10, 0.05],
    [0.02, 0.05, 0.13, 0.70, 0.10],
    [0.02, 0.03, 0.15, 0.10, 0.70]
]

# Mission 1: P(F) = sum of P(W) * P(F | W).
forecast_prob = [0.0] * 5
for f in range(5):
    for w in range(5):
        forecast_prob[f] += prior[w] * likelihood[w][f]

# Mission 2: Bayes' rule. Posterior rows represent forecasts.
posterior = []
for f in range(5):
    row = []
    for w in range(5):
        row.append(prior[w] * likelihood[w][f] / forecast_prob[f])
    posterior.append(row)

# Mission 3: Expected delay is the posterior-weighted sum of delays.
expected_delay = [0.0] * 5
for f in range(5):
    for w in range(5):
        expected_delay[f] += posterior[f][w] * delay[w]

# Verify that the probability distributions sum to 1.
assert abs(sum(prior) - 1) < 1e-9
assert abs(sum(forecast_prob) - 1) < 1e-9
for row in likelihood + posterior:
    assert abs(sum(row) - 1) < 1e-9

# Report forecast probabilities, posterior probabilities, and delays.
print('P(F):', [round(p, 4) for p in forecast_prob])
print('Sum of P(F):', round(sum(forecast_prob), 6))
print('\nForecast | Posterior (Sunny, Cloudy, Rainy, Snowy, Hail) | Delay')
for f in range(5):
    values = ' '.join(f'{p:.6f}' for p in posterior[f])
    print(f'{weather[f]:7} | {values} | {expected_delay[f]:.2f}')
    print(f'          Row sum: {sum(posterior[f]):.6f}')

# Mission 4: Five nonstop flights from the previous project dataset.
# Route identifiers replace unavailable airline flight numbers.
# Clock times are modeled in Central Time, not verified schedules.
# Each tuple: origin, destination, takeoff, landing, miles, forecast index.
flights = [
    ('ORD', 'STL', '09:00', '10:19', 258.1, 1),
    ('STL', 'BNA', '09:00', '10:15', 271.8, 4),
    ('BNA', 'ATL', '09:00', '10:05', 214.0, 0),
    ('ATL', 'CLT', '09:00', '10:10', 226.5, 2),
    ('CLT', 'MCO', '09:00', '10:51', 469.3, 3)
]

# Convert clock times to minutes for the duration calculation.
def minutes(clock):
    hour, minute = clock.split(':')
    return int(hour) * 60 + int(minute)

# Business logic: calculate expected time and late risk for each day.
# Only hail causes a departure delay greater than 60 minutes.
trip = []
total_miles = 0.0
total_time = 0.0
cities = [flights[0][0]]
print('\nDay | Flight | Forecast | Miles | Duration | Expected | Late %')
for day, flight in enumerate(flights, start=1):
    origin, dest, takeoff, landing, miles, f = flight
    duration = minutes(landing) - minutes(takeoff)
    expected = duration + expected_delay[f]
    late = posterior[f][4]  # P(actual Hail | forecast)
    total_miles += miles
    total_time += expected
    cities.append(dest)
    trip.append((day, origin + '-' + dest, f, miles, duration,
                 expected, late, total_miles, total_time))
    print(f'{day} | {origin}-{dest} | {weather[f]} | {miles:.1f} | '
          f'{duration} | {expected:.2f} | {late * 100:.2f}%')

# Identify the day with the highest probability of lateness.
risky_day = max(trip, key=lambda row: row[6])
print(f'\nMost risky day: {risky_day[0]} ({risky_day[6]*100:.2f}%)')
print(f'Total distance: {total_miles:.1f} miles')
print(f'Total expected flight time: {total_time:.2f} minutes')

# Day 3 sensitivity analysis: vary the forecast, holding duration fixed.
print('\nDay 3 forecast comparison:')
day3_duration = trip[2][4]
for f in range(5):
    label = ' (baseline)' if f == 0 else ''
    print(f'{weather[f]}{label}: late = {posterior[f][4]*100:.2f}%, '
          f'expected time = {day3_duration + expected_delay[f]:.2f} min')

# Report cumulative cities, distance, and expected flight time.
print('\nCumulative trip:')
print(cities[0], '| 0.0 miles | 0.00 min')
for i, row in enumerate(trip, start=1):
    print(' -> '.join(cities[:i+1]), '|', f'{row[7]:.1f} miles |',
          f'{row[8]:.2f} min')
