#! /usr/bin/python3

s = """
Usage:
  make <command> [options]

Global options:
  [target=dev|prod]     Project environment (default: dev)

Commands:
  build   [target=dev|prod]
  log     [target=dev|prod] [service=] [tail=]
  watch   [target=dev|prod]
  down    [target=dev|prod]
  clean   [target=dev|prod]
  test    [target=dev|prod]

  enter         <service=name> [command=cmd] [target=dev|prod]
  enter-backend [target=dev|prod]
  enter-db      [target=dev|prod]
  enter-redis   [target=dev|prod]
"""
lines = s.strip().split('\n')
for line in lines:
    print(f'\t@echo "{line.rstrip()}"')

with open("Makefile", "r+") as file:
    lines = file.readlines()
    print(len(lines))