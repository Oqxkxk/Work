from converter import celsius_to_fahrenheit

celsius = float(input("Введіть температуру в °C: "))
fahrenheit = celsius_to_fahrenheit(celsius)

print(f"Температура у °F: {fahrenheit}")
