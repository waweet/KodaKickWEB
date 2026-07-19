import shutil

try:
    shutil.copy("/home/waweet/.gemini/antigravity/brain/tempmediaStorage/media__1780050588955.jpg", "hero_image_new.jpg")
    print("Hero image copied successfully.")
except Exception as e:
    print(f"Error copying hero image: {e}")

try:
    shutil.copy("/home/waweet/.gemini/antigravity/brain/tempmediaStorage/media__1780050588967.png", "logo_new.png")
    print("Logo copied successfully.")
except Exception as e:
    print(f"Error copying logo: {e}")
