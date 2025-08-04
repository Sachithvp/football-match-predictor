import requests

# The data for a hypothetical match
# Note: These are the features our model expects, before get_dummies
match_data = {
    'HomeTeam': 'Arsenal',
    'AwayTeam': 'Man City',
    'Home_Points_Form_5': 2.2,
    'Home_Points_Form_50': 1.9,
    'Home_ShotsFor_Form_5': 15.0,
    'Home_ShotsFor_Form_50': 14.5,
    'Home_ShotsOnTargetFor_Form_5': 6.0,
    'Home_ShotsOnTargetFor_Form_50': 5.5,
    'Home_Points_Trend_5': 0.1,
    'Away_Points_Form_5': 2.5,
    'Away_Points_Form_50': 2.2,
    'Away_ShotsFor_Form_5': 18.0,
    'Away_ShotsFor_Form_50': 17.0,
    'Away_ShotsOnTargetFor_Form_5': 8.0,
    'Away_ShotsOnTargetFor_Form_50': 7.5,
    'Away_Points_Trend_5': 0.3
}

# Send the request to your local API
response = requests.post('http://127.0.0.1:5000/predict', json=match_data)

# Print the result
print("API Response:")
print(response.json())