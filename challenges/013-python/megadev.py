import requests


def validate_record(record, expected_keys, record_number):
    """Check whether one API record contains all expected keys."""

    if not isinstance(record, dict):
        print(f"Record {record_number}: Invalid record format.")
        return False

    missing_keys = []

    for key in expected_keys:
        if key not in record:
            missing_keys.append(key)

    if missing_keys:
        print(f"Record {record_number}: INVALID")
        print(f"Missing keys: {missing_keys}")
        return False

    print(f"Record {record_number}: VALID")
    return True


def main():
    url = input("Enter API URL: ").strip()

    expected_keys = ["id", "name", "username", "email"]

    print("\nStarting API validation...\n")

    try:
        response = requests.get(url, timeout=10)

        print(f"HTTP Status: {response.status_code}")

        response.raise_for_status()

        try:
            response_data = response.json()
        except ValueError:
            print("Error: API returned invalid JSON.")
            return

        if not isinstance(response_data, list):
            print("Error: Expected a list of records.")
            return

        valid_count = 0
        invalid_count = 0

        print("\nVALIDATION REPORT")
        print("--------------------")

        for number, record in enumerate(response_data, start=1):
            if validate_record(record, expected_keys, number):
                valid_count += 1
            else:
                invalid_count += 1

        print("\nFINAL SUMMARY")
        print("--------------------")
        print(f"Total records: {len(response_data)}")
        print(f"Valid records: {valid_count}")
        print(f"Invalid records: {invalid_count}")

    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")


if __name__ == "__main__":
    main()
