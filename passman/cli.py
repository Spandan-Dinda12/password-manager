import argparse


def run():
    parser = argparse.ArgumentParser(prog="passman", description="Local password manager")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("add", help="Add a new entry")
    sub.add_parser("list", help="List saved sites")

    get_p = sub.add_parser("get", help="Get a password")
    get_p.add_argument("site")

    args = parser.parse_args()
    print(f"Command received: {args.command}")