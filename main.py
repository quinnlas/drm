import pyautogui
import time

REGION = [614, 94, 870, 1305]
ALT_TAB_SECONDS = 3
# if you are not starting on the first page or not ending on the last, the number of pages you need is (END - START) + 1
PAGES = (241 - 2) + 1
# PAGES = 1
PAGING_WAIT_SECONDS = 0

def main():
  switchToKindle()

  for i in range(PAGES):
    screenshot(i + 1)

    if i < PAGES - 1:
      advancePage()
      time.sleep(PAGING_WAIT_SECONDS)

def switchToKindle():
  print("Alt + Tab to Kindle now.")
  time.sleep(ALT_TAB_SECONDS)

def screenshot(page):
  pyautogui.screenshot(f'output/{page}.png', REGION)

def advancePage():
  pyautogui.press('right')
  pass

if __name__ == '__main__':
  main()