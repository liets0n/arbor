import os
import sys
import argparse
from pathlib import Path

depth_control = 0

def list_folder_content(path, indent=0, depth=0):
  global depth_control

  folder_content = os.listdir(path)

  for item in folder_content:
    for _ in range(indent):
      print('│', end='')
      print('   ', end='')

    if item != folder_content[-1]:
      print(f'├── {item}')
    else:
      print(f'└── {item}')

    if depth == depth_control:
      continue

    p = Path(os.path.join(path, item))

    if p.info.is_dir():
      list_folder_content(p, indent + 1, depth + 1)


def main():
  parser = argparse.ArgumentParser(prog='Arbor',description='A CLI tool for visualizing directory structures in a tree-like format.')
  parser.add_argument('path', nargs='?', type=Path, default='.', help='Folder name or the path to the folder')
  parser.add_argument('-d', '--depth', type=int, default=-1, help='Limit the depth of the tree')
  args = parser.parse_args()

  p = Path(args.path)

  if not p.exists():
    return 'Folder not found or not exists'

  print(args.path)

  global depth_control
  depth_control = args.depth

  list_folder_content(args.path)


if __name__ == '__main__':
  sys.exit(main())
