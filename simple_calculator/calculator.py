def main():
    print("Simple Calculator")
    expr = input("Enter an expression (e.g. 2+3*4): ")
    try:
        result = eval(expr, {"__builtins__": None}, {})
        print(f"Result: {result}")
    except Exception as err:
        print("Error:", err)

if __name__ == "__main__":
    main()
