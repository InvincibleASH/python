import subprocess
import logging

logging.basicConfig(
    filename="package_update.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def check_updates():
    print("Checking for available updates...\n")

    subprocess.run(["sudo", "apt", "update"], stdout=subprocess.DEVNULL)

    result = subprocess.run(
        ["apt", "list", "--upgradable"],
        capture_output=True,
        text=True
    )

    lines = result.stdout.split("\n")[1:]
    packages = []

    for line in lines:
        if line.strip():
            pkg = line.split("/")[0]
            packages.append(pkg)

    if not packages:
        print("No updates available.")
        return []

    print("Available Updates:\n")
    for i, pkg in enumerate(packages):
        print(f"{i}. {pkg}")

    return packages

def install_updates(packages):

    choice = input("\nEnter 'all' to update all packages OR package index: ")

    try:

        if choice.lower() == "all":
            print("\nUpdating all packages...\n")
            subprocess.run(["sudo", "apt", "upgrade", "-y"])

        else:
            index = int(choice)

            if index < 0 or index >= len(packages):
                print("Invalid index")
                return

            pkg = packages[index]
            print(f"\nUpdating {pkg}...\n")

            result = subprocess.run(
                ["sudo", "apt", "install", pkg, "-y"],
                capture_output=True,
                text=True
            )

            if result.returncode != 0:
                logging.error(result.stderr)
                print(f"ALERT: Failed to update {pkg}")

            else:
                print(f"{pkg} updated successfully")

    except Exception as e:
        logging.error(str(e))
        print("Error occurred during update")

packages = check_updates()

if packages:
    install_updates(packages)