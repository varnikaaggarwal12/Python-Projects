def analyze_logs(file_name):
    error_count = 0
    warning_count = 0

    print("Analyzing logs...\n")

    try:
        with open(file_name, 'r') as file:
            for line in file:
                if "ERROR" in line:
                    error_count += 1
                    print("ERROR FOUND:", line.strip())
                elif "WARNING" in line:
                    warning_count += 1
                    print("WARNING FOUND:", line.strip())

        print("\nSummary Report")
        print("----------------")
        print("Total ERROR messages:", error_count)
        print("Total WARNING messages:", warning_count)

    except FileNotFoundError:
        print("Log file not found. Please check the file name.")


if __name__ == "__main__":
    analyze_logs("sample.log")
