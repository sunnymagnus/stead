from labs.messy_refactor import SAMPLE_RECORDS, run_pipeline
import json

def main():
    result = run_pipeline(SAMPLE_RECORDS)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()