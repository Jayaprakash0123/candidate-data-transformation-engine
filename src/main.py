import argparse
import json

from csv_parser import read_csv
from resume_parser import parse_resume
from merger import merge_data
from projection import project


def main():
    parser = argparse.ArgumentParser(
        description="Candidate Data Transformer"
    )

    parser.add_argument(
        "--csv",
        required=True,
        help="Path to CSV file"
    )

    parser.add_argument(
        "--resume",
        required=True,
        help="Path to Resume file"
    )

    parser.add_argument(
        "--config",
        required=True,
        help="Path to Config file"
    )

    args = parser.parse_args()

    csv_records = read_csv(args.csv)
    csv_data = csv_records[0]

    resume_data = parse_resume(args.resume)

    candidate = merge_data(csv_data, resume_data)

    final_output = project(candidate, args.config)

    with open("output/profile.json", "w", encoding="utf-8") as file:
        json.dump(final_output, file, indent=4)

    print("Profile generated successfully!")
    print(json.dumps(final_output, indent=4))


if __name__ == "__main__":
    main()