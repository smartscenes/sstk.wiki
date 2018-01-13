#!/usr/bin/env python

import os

skip_dirs = ['images', 'scripts']
skip_files = ['_Sidebar.md', 'Home.md']
def createIndexFile(startpath, indexFile):
    indexFile.write('- [Home](Home)\n')
    for root, dirs, files in os.walk(startpath):
        files = [f for f in files if not f[0] == '.' and f not in skip_files]
        dirs[:] = [d for d in dirs if not d[0] == '.']
        dirs.sort()
        level = root.replace(startpath, '').count(os.sep) - 1
        indent = ' ' * 2 * (level)
        directory = os.path.basename(root)
        dir_parts = root.split(os.sep)
        skip = any(x in skip_dirs for x in dir_parts)
        if not skip:
            pages = [f[:-3] for f in files]
            pages = sorted(pages, key=lambda file: file.lower())
            skip_pages = []
            if directory == '.':
                indexFile.write('{}- {}\n'.format(indent, 'Main'))
                subindent = ' ' * 2 * (level + 2)
            else:
                dirname = os.path.basename(root)
                skip_pages.append(dirname)
                title = dirname.replace('-', ' ')
                if dirname in pages:
                    indexFile.write('{}- [{}]({})\n'.format(indent, title, dirname))
                else:
                    indexFile.write('{}- {}\n'.format(indent, title))
                subindent = ' ' * 2 * (level + 1)

            for f in pages:
                if f not in skip_pages:
                    indexFile.write('{}- [{}]({})\n'.format(subindent, f.replace('-', ' '), f))

indexFile = open('_Sidebar.md', 'w')
createIndexFile(".", indexFile)
indexFile.close();