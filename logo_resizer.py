#!/usr/bin/env python3

import os
import sys
from PIL import Image
import argparse

def resize_logo(input_path, output_path, size=(256, 256)):
    try:
        with Image.open(input_path) as img:
            if img.mode != 'RGBA':
                img = img.convert('RGBA')
            
            img.thumbnail(size, Image.Resampling.LANCZOS)
            
            final_img = Image.new('RGBA', size, (0, 0, 0, 0))
            
            x = (size[0] - img.width) // 2
            y = (size[1] - img.height) // 2
            final_img.paste(img, (x, y), img)
            
            final_img.save(output_path, 'PNG', optimize=True)
            print(f"Logo resized successfully: {output_path}")
            
    except Exception as e:
        print(f"Error processing {input_path}: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('input', help='Input logo file path')
    parser.add_argument('-o', '--output', help='Output file path (default: resized_logo.png)')
    parser.add_argument('-s', '--size', nargs=2, type=int, default=[256, 256], 
                       metavar=('WIDTH', 'HEIGHT'), help='Output size (default: 256 256)')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' not found")
        sys.exit(1)
    
    output_path = args.output or 'resized_logo.png'
    size = tuple(args.size)
    
    resize_logo(args.input, output_path, size)

if __name__ == '__main__':
    main()
