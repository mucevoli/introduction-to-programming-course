import argparse

def parse_args():
    parser = argparse.ArgumentParser(
        description="this is a description"
    )
    parser.add_argument(
        "--echo", type=str,
        help="this is help"
    )
    return parser.parse_args()

def main():
    args = parse_args()
    echo_string = args.echo

    print(f"Hello world! {echo_string}")

if __name__ == "__main__":
    main()