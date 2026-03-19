# Simple DevOps Simulation App

def show_menu():
    print("\n=== DevOps App Menu ===")
    print("1. Show App Version")
    print("2. Simulate Deployment")
    print("3. Exit")

def show_version():
    print("Current Version: 1.0.0")

def deploy_app():
    print("Deploying application to staging...")
    print("Deployment completed successfully!")
def log_activity():
    print("Logging user activity...")

def deploy_app():
    print("Deploying with debug logs...")
    print("Deployment success!")

def log_activity():
    print("Logging user activity...")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            show_version()
        elif choice == "2":
            deploy_app()
            log_activity()
        elif choice == "3":
            print("Exiting application...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
