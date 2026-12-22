# Practical 22: Weather prediction using Bayes' theorem
p_rain = 0.3
p_cloud_rain = 0.8
p_cloud_dry = 0.2

cloudy = input("Is it cloudy? (yes/no): ").lower() == "yes"
a = p_cloud_rain if cloudy else 1 - p_cloud_rain
b = p_cloud_dry if cloudy else 1 - p_cloud_dry

result = a * p_rain / (a * p_rain + b * (1 - p_rain))
print("Chance of rain:", round(result * 100, 1), "%")
