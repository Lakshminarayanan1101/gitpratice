def get_batch_info():
    return {
        "batch_name": "UST Trainee Batch",
        "trainee_count": 30,
        "start_date": "2026-11-01"
    }

def main():
    print("Welcome to UST Trainee Project")

    batch_info = get_batch_info()

    print("\nBatch Information:")
    print(batch_info)


if __name__ == "__main__":
    main()