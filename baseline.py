from file_scan import scan_folder


def create_baseline():
    # scans the monitored directory
    baseline_hashes = scan_folder()

    #saves the original hashes
    with open("baseline_hashes.txt", "w") as f:
        for file_path, file_hash in baseline_hashes.items():
            f.write(f"{file_path}: {file_hash}\n")

    print(f"Baseline created successfully! {len(baseline_hashes)} files recorded.")

if __name__ == "__main__":
    create_baseline()



