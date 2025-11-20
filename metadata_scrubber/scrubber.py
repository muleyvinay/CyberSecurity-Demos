#!/usr/bin/env python33
import argparse
import os
import sys
from datetime import datetime

try:
    from PIL import Image
    from PIL.ExifTags import TAGS, GPSTAGS
except ImportError:
    print("Error: 'Pillow' library is required. Please install it using: pip install Pillow")
    sys.exit(1)

def get_exif_data(image_path):
    """Extract EXIF data from an image"""
    try:
        image = Image.open(image_path)
        exif_data = image.getexif()
        
        if not exif_data:
            return None
        
        decoded_exif = {}
        for tag_id, value in exif_data.items():
            tag = TAGS.get(tag_id, tag_id)
            decoded_exif[tag] = value
        
        # Get GPS data if available
        if 'GPSInfo' in decoded_exif:
            gps_data = {}
            for key in decoded_exif['GPSInfo'].keys():
                tag = GPSTAGS.get(key, key)
                gps_data[tag] = decoded_exif['GPSInfo'][key]
            decoded_exif['GPSInfo'] = gps_data
        
        return decoded_exif
    except Exception as e:
        print(f"❌ Error reading EXIF data: {e}")
        return None

def display_metadata(image_path):
    """Display all metadata from an image"""
    print(f"\n📷 Analyzing: {image_path}")
    print("="*60)
    
    exif_data = get_exif_data(image_path)
    
    if not exif_data:
        print("ℹ️  No EXIF data found in this image")
        return
    
    # Display important fields
    important_fields = ['Make', 'Model', 'DateTime', 'DateTimeOriginal', 'Artist', 
                       'Copyright', 'Software', 'GPSInfo']
    
    print("\n🔍 Metadata Found:")
    print("-"*60)
    
    privacy_concerns = []
    
    for field in important_fields:
        if field in exif_data:
            value = exif_data[field]
            print(f"  {field}: {value}")
            
            # Flag privacy concerns
            if field == 'GPSInfo':
                privacy_concerns.append("⚠️  GPS Location Data Found!")
            elif field == 'Artist':
                privacy_concerns.append(f"⚠️  Author Information: {value}")
    
    # Display all other fields
    print("\n📋 Additional Metadata:")
    print("-"*60)
    for tag, value in exif_data.items():
        if tag not in important_fields and tag != 'MakerNote':
            try:
                print(f"  {tag}: {str(value)[:100]}")
            except:
                pass
    
    # Display privacy warnings
    if privacy_concerns:
        print("\n" + "="*60)
        print("🚨 PRIVACY WARNINGS:")
        print("="*60)
        for concern in privacy_concerns:
            print(f"  {concern}")
        print("\n💡 Consider removing this metadata before sharing!")

def remove_metadata(image_path, output_path):
    """Remove all EXIF metadata from an image"""
    try:
        image = Image.open(image_path)
        
        # Create a copy without EXIF data
        data = list(image.getdata())
        image_without_exif = Image.new(image.mode, image.size)
        image_without_exif.putdata(data)
        
        # Save the cleaned image
        image_without_exif.save(output_path)
        
        print(f"✅ Metadata removed successfully!")
        print(f"📁 Cleaned image saved to: {output_path}")
        
        # Show size comparison
        original_size = os.path.getsize(image_path)
        cleaned_size = os.path.getsize(output_path)
        saved_bytes = original_size - cleaned_size
        
        print(f"\n📊 Size Comparison:")
        print(f"  Original: {original_size:,} bytes")
        print(f"  Cleaned:  {cleaned_size:,} bytes")
        if saved_bytes > 0:
            print(f"  Saved:    {saved_bytes:,} bytes ({saved_bytes/original_size*100:.1f}%)")
        
    except Exception as e:
        print(f"❌ Error removing metadata: {e}")

def batch_process(directory, output_dir):
    """Process all images in a directory"""
    supported_formats = ('.jpg', '.jpeg', '.png', '.tiff', '.bmp')
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    files_processed = 0
    
    for filename in os.listdir(directory):
        if filename.lower().endswith(supported_formats):
            input_path = os.path.join(directory, filename)
            output_path = os.path.join(output_dir, f"cleaned_{filename}")
            
            print(f"\n🔄 Processing: {filename}")
            remove_metadata(input_path, output_path)
            files_processed += 1
    
    print(f"\n✅ Batch processing complete! {files_processed} files processed.")

def main():
    parser = argparse.ArgumentParser(description="Metadata Scrubber - Analyze and remove metadata from images")
    parser.add_argument("-i", "--input", help="Input image file or directory")
    parser.add_argument("-o", "--output", help="Output file or directory")
    parser.add_argument("-m", "--mode", choices=['view', 'remove', 'batch'], default='view', 
                       help="Mode: view metadata, remove metadata, or batch process")
    
    args = parser.parse_args()
    
    print("="*60)
    print("🧹 Metadata Scrubber Tool")
    print("="*60)
    
    if not args.input:
        print("❌ Error: --input is required")
        return
    
    if args.mode == 'view':
        if os.path.isfile(args.input):
            display_metadata(args.input)
        else:
            print("❌ Error: Input must be a file for view mode")
    
    elif args.mode == 'remove':
        if not args.output:
            print("❌ Error: --output is required for remove mode")
            return
        remove_metadata(args.input, args.output)
    
    elif args.mode == 'batch':
        if not args.output:
            print("❌ Error: --output directory is required for batch mode")
            return
        if not os.path.isdir(args.input):
            print("❌ Error: Input must be a directory for batch mode")
            return
        batch_process(args.input, args.output)

if __name__ == "__main__":
    main()
