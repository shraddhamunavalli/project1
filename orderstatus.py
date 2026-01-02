import sys

def get_order_status(days):
    if days < 0:
        return "Invalid number of days"
    elif 0 <= days <= 2:
        return "Order Processing"
    elif 3 <= days <= 5:
        return "Shipped"
    else:
        return "Delivered"

if __name__ == "__main__":
    # Command-line input support (Jenkins/GitHub friendly)
    if len(sys.argv) == 2:
        days = int(sys.argv[1])
        print("Days since order placed:", days)
    else:
        # Default value for CI/CD runs
        days = 4
        print("No input provided. Using default days:", days)

    status = get_order_status(days)
    print("Order Status:", status)
