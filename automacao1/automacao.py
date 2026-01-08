
import pyautogui as pa
import time
import pyperclip
pa.PAUSE = 1
pa.press("win")
pa.write("chrome")
pa.press("ENTER")

pa.write("youtube.com")
pa.press("ENTER")
time.sleep(4)
pa.click(x=551, y=105) 
pa.write("andre valadão") 
pyperclip.copy("andre valadão") 
pa.hotkey('ctrl, v') 
pa.press("ENTER")
