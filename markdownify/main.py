#!/usr/bin/env python

import argparse
import sys

from markdownify import markdownify, ATX, ATX_CLOSED, UNDERLINED, \
    SPACES, BACKSLASH, ASTERISK, UNDERSCORE


def main(argv=sys.argv[1:]):
    """TODO: Implement this function"""
    parser = argparse.ArgumentParser(description='Convert HTML to Markdown')
    parser.add_argument('input', nargs='?', type=argparse.FileType('r'),
                       default=sys.stdin, help='Input HTML file (default: stdin)')
    parser.add_argument('--heading-style', choices=['atx', 'atx_closed', 'underlined'],
                       default='atx', help='Heading style (default: atx)')
    parser.add_argument('--escape', choices=['backslash', 'asterisk', 'underscore'],
                       default='backslash', help='Escape style (default: backslash)')
    
    args = parser.parse_args(argv)
    
    heading_style = {
        'atx': ATX,
        'atx_closed': ATX_CLOSED,
        'underlined': UNDERLINED
    }[args.heading_style]
    
    escape = {
        'backslash': BACKSLASH,
        'asterisk': ASTERISK,
        'underscore': UNDERSCORE
    }[args.escape]
    
    html = args.input.read()
    markdown = markdownify(
        html,
        heading_style=heading_style,
        escape=escape
    )
    
    print(markdown)


if __name__ == '__main__':
    main()
