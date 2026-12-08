import os
import sys
import argparse
from pathlib import Path


def list_folder_content(path, depth):
  folder_content = os.listdir(path)

  for item in folder_content:
    for _ in range(depth):
      print('│', end='')
      print('   ', end='')

    if item != folder_content[-1]:
      print(f'├── {item}')
    else:
      print(f'└── {item}')

    p = Path(os.path.join(path, item))

    if p.info.is_dir():
      list_folder_content(p, depth + 1)


def main():
  parser = argparse.ArgumentParser(prog='Arbor',description='A CLI tool for visualizing directory structures in a tree-like format.')
  parser.add_argument('path', nargs='?', default='.', help='Folder name or the path to the folder', type=Path)
  args = parser.parse_args()

  p = Path(args.path)

  if not p.exists():
    return 'Folder not found or not exists'

  print(f'{args.path}')

  list_folder_content(args.path, 0)


if __name__ == '__main__':
  sys.exit(main())
