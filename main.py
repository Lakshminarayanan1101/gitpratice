def get_batch_info():
    return {
        "batch_name": "UST POD 17",
        "trainee_count": 30,
        "start_date": "November 2026"
    }


def main():
    batch_info = get_batch_info()

    print("Batch Information")
    print("-----------------")
    print(f"Batch Name: {batch_info['batch_name']}")
    print(f"Trainee Count: {batch_info['trainee_count']}")
    print(f"Start Date: {batch_info['start_date']}")


if __name__ == "__main__":
    main()