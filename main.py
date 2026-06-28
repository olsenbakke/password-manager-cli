import argparse
import json
from pathlib import Path

DATA_FILE = Path('passwords.json')


def load_data():
    if not DATA_FILE.exists():
        return {}
    return json.loads(DATA_FILE.read_text(encoding='utf-8'))


def save_data(data):
    DATA_FILE.write_text(json.dumps(data, indent=2), encoding='utf-8')


def add_account(account, password):
    data = load_data()
    data[account] = password
    save_data(data)
    print(f'Account saved: {account}')


def list_accounts():
    data = load_data()
    if not data:
        print('No accounts saved.')
        return
    for account in data:
        print(account)


def main():
    parser = argparse.ArgumentParser(description='Simple password manager CLI')
    subparsers = parser.add_subparsers(dest='command')

    add_parser = subparsers.add_parser('add')
    add_parser.add_argument('account')
    add_parser.add_argument('password')

    subparsers.add_parser('list')

    args = parser.parse_args()

    if args.command == 'add':
        add_account(args.account, args.password)
    elif args.command == 'list':
        list_accounts()
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
