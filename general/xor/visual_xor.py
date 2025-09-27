#!/usr/bin/env python3

from PIL import Image
import numpy as np

def xor_images(image1_path, image2_path, output_path):
    """
    XOR two images together pixel by pixel
    If both images were XORed with the same key, this will recover the original
    """

    # Open the images
    img1 = Image.open(image1_path)
    img2 = Image.open(image2_path)

    # Convert to RGB if not already
    img1 = img1.convert('RGB')
    img2 = img2.convert('RGB')

    # Convert to numpy arrays
    arr1 = np.array(img1)
    arr2 = np.array(img2)

    print(f"Image 1 shape: {arr1.shape}")
    print(f"Image 2 shape: {arr2.shape}")

    # Make sure images have the same dimensions
    if arr1.shape != arr2.shape:
        print("Error: Images have different dimensions!")
        return False

    # XOR the images pixel by pixel
    # Using XOR property: if A = P ⊕ K and B = Q ⊕ K, then A ⊕ B = P ⊕ Q
    xor_result = np.bitwise_xor(arr1, arr2)

    # Convert back to image
    result_img = Image.fromarray(xor_result.astype('uint8'), 'RGB')

    # Save the result
    result_img.save(output_path)
    print(f"Result saved to: {output_path}")

    return True

def analyze_image(image_path):
    """Analyze an image to see if it contains readable text or patterns"""
    try:
        img = Image.open(image_path)
        print(f"\nImage: {image_path}")
        print(f"Size: {img.size}")
        print(f"Mode: {img.mode}")

        # Convert to array for analysis
        arr = np.array(img)
        print(f"Shape: {arr.shape}")
        print(f"Data type: {arr.dtype}")
        print(f"Min value: {arr.min()}")
        print(f"Max value: {arr.max()}")

    except Exception as e:
        print(f"Error analyzing {image_path}: {e}")

if __name__ == "__main__":
    # File paths
    lemur_path = "/home/thaily/code/mhtt/general/encoding/xor/lemur.png"
    flag_path = "/home/thaily/code/mhtt/general/encoding/xor/flag.png"
    result_path = "xor_result.png"

    print("Visual XOR Challenge Solver")
    print("=" * 40)

    # Check if files exist
    import os

    if not os.path.exists(lemur_path):
        print(f"Error: {lemur_path} not found!")
        print("Please place the challenge files in the same directory as this script.")
        exit(1)

    if not os.path.exists(flag_path):
        print(f"Error: {flag_path} not found!")
        print("Please place the challenge files in the same directory as this script.")
        exit(1)

    # Analyze the input images
    print("Analyzing input images:")
    analyze_image(lemur_path)
    analyze_image(flag_path)

    # XOR the images
    print(f"\nXORing {lemur_path} and {flag_path}...")

    if xor_images(lemur_path, flag_path, result_path):
        print("\nXOR operation completed successfully!")
        print(f"Check the result image: {result_path}")
        print("\nTheory:")
        print("If lemur.png = original_lemur ⊕ key")
        print("And flag.png = original_flag ⊕ key")
        print("Then lemur.png ⊕ flag.png = original_lemur ⊕ original_flag")
        print("The key cancels out due to XOR self-inverse property!")

        # Analyze the result
        analyze_image(result_path)
    else:
        print("XOR operation failed!")

print("\nInstructions:")
print("1. Place lemur.png and flag.png in the same directory as this script")
print("2. Run this script to XOR the images together")
print("3. Open xor_result.png to see the recovered content")
print("4. Look for readable text or patterns that reveal the flag")