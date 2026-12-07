import os
import sys
import argparse


def list_folder_content(folder_content, depth='0'):
  for item in folder_content:
    if item != folder_content[-1]:
      print(f'├── {item}')
    else:
      print(f'└── {item}')


def main():
  parser = argparse.ArgumentParser(prog='Arbor',description='A CLI tool for visualizing directory structures in a tree-like format.')
  parser.add_argument('path', nargs='?', default='.', help='Folder name or the path to the folder')
  args = parser.parse_args()

  try:
    folder_content = os.listdir(args.path)
  except:
    return 'Folder not founded'

  print(f'{args.path}')

  list_folder_content(folder_content)


if __name__ == '__main__':
  sys.exit(main())
