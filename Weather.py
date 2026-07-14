weather = {
    1: {
        "city": "Toronto",
        "temperature": "24°C",
        "condition": "Sunny",
        "humidity": "55%",
        "wind": "14 km/h"
    },

    2: {
        "city": "Vancouver",
        "temperature": "19°C",
        "condition": "Cloudy",
        "humidity": "70%",
        "wind": "10 km/h"
    },

    3: {
        "city": "Montreal",
        "temperature": "22°C",
        "condition": "Partly Cloudy",
        "humidity": "60%",
        "wind": "12 km/h"
    },

    4: {
        "city": "Brampton",
        "temperature": "25°C",
        "condition": "Sunny",
        "humidity": "52%",
        "wind": "15 km/h"
    },

    5: {
        "city": "Calgary",
        "temperature": "17°C",
        "condition": "Clear",
        "humidity": "45%",
        "wind": "20 km/h"
    }
}


print("==============================")
print("   🇨🇦 Canada Weather App")
print("==============================")


while True:

    print("\nChoose a city:")

    for number in weather:
        print(number, "-", weather[number]["city"])


    choice = int(input("\nEnter city number: "))


    if choice in weather:

        print("\n------------------------------")
        print("Weather Report")
        print("------------------------------")

        print("City:", weather[choice]["city"])
        print("Temperature:", weather[choice]["temperature"])
        print("Condition:", weather[choice]["condition"])
        print("Humidity:", weather[choice]["humidity"])
        print("Wind:", weather[choice]["wind"])

        print("------------------------------")

    else:
        print("Invalid option")


    again = input("\nCheck another city? (yes/no): ")

    if again.lower() != "yes":

        print("\nThank you for using Canada Weather App 🇨🇦")
        break