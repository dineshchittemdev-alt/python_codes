import json

SAMPLE = {"city": "Example City", "temp_c": 22, "condition": "Partly cloudy"}

def main():
    print("Weather CLI")
    print(json.dumps(SAMPLE, indent=2))

if __name__ == "__main__":
    main()
