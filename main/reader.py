import pytesseract
import pyautogui

from PIL import ImageFilter, Image

class Reader:
    @staticmethod
    def read_subtitle() -> str:
        image = pyautogui.screenshot(region=(900, 1080-100, 500, 100))

        image = image.resize((image.width*4, image.height*4), Image.Resampling.LANCZOS) # upscale
        image = image.convert('L') # greyscale
        image = image.point(lambda x: 255 if x < 128 else 0) # point invert
        image.save("./ss.png")
        text = pytesseract.image_to_string(image, config='--psm 7 -c tessedit_char_whitelist=_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
        return text
    
    @staticmethod
    def read_from_ss() -> str:
        text = pytesseract.image_to_string("./ss.png")
        return text