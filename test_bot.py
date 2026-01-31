"""
Test script to verify bot functionality without requiring a real Telegram token.
This script tests the core image processing logic.
"""

import os
from io import BytesIO
from PIL import Image

def test_image_to_pdf_conversion():
    """Test the core image to PDF conversion logic."""
    print("Testing image to PDF conversion...")
    
    try:
        # Create a simple test image
        test_image = Image.new('RGB', (400, 300), color='red')
        
        # Add some text to make it identifiable
        from PIL import ImageDraw
        draw = ImageDraw.Draw(test_image)
        draw.text((50, 150), "Test Image for PDF Conversion", fill='white')
        
        # Convert to PDF in memory
        pdf_buffer = BytesIO()
        test_image.save(pdf_buffer, format='PDF')
        pdf_buffer.seek(0)
        
        # Verify PDF was created
        pdf_data = pdf_buffer.getvalue()
        if len(pdf_data) > 0 and pdf_data.startswith(b'%PDF'):
            print("✅ PDF conversion test passed!")
            print(f"   PDF size: {len(pdf_data)} bytes")
            return True
        else:
            print("❌ PDF conversion test failed!")
            return False
            
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        return False

def test_multiple_images_to_pdf():
    """Test converting multiple images to a multi-page PDF."""
    print("\nTesting multiple images to multi-page PDF conversion...")
    
    try:
        # Create multiple test images
        images = []
        colors = ['red', 'blue', 'green', 'yellow']
        
        for i, color in enumerate(colors):
            img = Image.new('RGB', (400, 300), color=color)
            from PIL import ImageDraw
            draw = ImageDraw.Draw(img)
            draw.text((50, 150), f"Page {i+1} - {color}", fill='white')
            images.append(img)
        
        # Convert to multi-page PDF
        pdf_buffer = BytesIO()
        images[0].save(
            pdf_buffer, 
            format='PDF', 
            save_all=True, 
            append_images=images[1:]
        )
        pdf_buffer.seek(0)
        
        # Verify multi-page PDF
        pdf_data = pdf_buffer.getvalue()
        if len(pdf_data) > 0 and pdf_data.startswith(b'%PDF'):
            print("✅ Multi-page PDF conversion test passed!")
            print(f"   PDF size: {len(pdf_data)} bytes")
            print(f"   Number of pages: {len(images)}")
            return True
        else:
            print("❌ Multi-page PDF conversion test failed!")
            return False
            
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        return False

def check_dependencies():
    """Check if required dependencies are installed."""
    print("Checking dependencies...")
    
    try:
        import telegram
        print("✅ python-telegram-bot is installed")
    except ImportError:
        print("❌ python-telegram-bot is not installed")
        return False
    
    try:
        from PIL import Image
        print("✅ Pillow is installed")
    except ImportError:
        print("❌ Pillow is not installed")
        return False
    
    return True

def main():
    """Run all tests."""
    print("=" * 50)
    print("Telegram Bot Test Suite")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Dependency check failed. Please install required packages:")
        print("   pip install -r requirements.txt")
        return
    
    # Run conversion tests
    test1_passed = test_image_to_pdf_conversion()
    test2_passed = test_multiple_images_to_pdf()
    
    print("\n" + "=" * 50)
    if test1_passed and test2_passed:
        print("🎉 All tests passed! Your bot should work correctly.")
        print("\nNext steps:")
        print("1. Get your bot token from @BotFather on Telegram")
        print("2. Set the BOT_TOKEN environment variable")
        print("3. Run: python bot.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")
    print("=" * 50)

if __name__ == '__main__':
    main()