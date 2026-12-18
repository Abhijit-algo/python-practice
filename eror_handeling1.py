def safe_division():
    try:
        # Code that might cause an error
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        result = num1 / num2

    except ValueError:
        # Runs if the user enters text instead of a number
        print("Error: Please enter valid numeric values.")

    except ZeroDivisionError:
        # Runs if the user tries to divide by zero
        print("Error: Cannot divide by zero.")

    except Exception as e:
        # Catches any other unexpected errors
        print(f"An unexpected error occurred: {e}")

    else:
        # Runs only if no exceptions occurred in the try block
        print(f"Result: {num1} / {num2} = {result}")

    finally:
        # Always runs, whether an error occurred or not
        print("Execution complete.")

# Run the program
safe_division()