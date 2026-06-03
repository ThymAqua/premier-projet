def celsius_vers_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def fahrenheit_vers_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

def celsius_vers_kelvin(celsius):
    return celsius + 273.15

if __name__ == "__main__":
    temp = float(input("Entrez une température en Celsius : "))
    print(f"{temp}°C = {celsius_vers_fahrenheit(temp)}°F = {celsius_vers_kelvin(temp)}K")
