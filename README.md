# About
This tool is used to get around the DRM of Amazon Kindle. The intention is for people who purchased e-books legally to be able to use them in different formats. For example, if you bought a language book and wanted to read it in a language learning software like LingQ.

# Installation
It is left to the user to determine how best to install python and pip. `pyautogui` will need to be installed. One option is as follows:
```sh
pip install pyautogui
```

# Usage
1. Configure the user variables in `main.py` appropriately.
2. Open the book in the Kindle program and make the Kindle program maximized on your **primary monitor**. (this is a limitation of pyautogui)
3. Start this program with the command `py ./main.py` and then quickly Alt + Tab to your Kindle program.
4. Wait until the program is done and collect the images from the output directory. If some of the pages are duplicated and others are missing, you will need to increase `PAGING_WAIT_SECONDS`.
5. Use the output images with an OCR tool, many options can be found online.

## Determine the region
1. Configure your Kindle program to have the largest page size that will fit all pages. Note that this does not work well in fullscreen mode.
2. Take a manual screenshot (or set PAGES to 1 and run this program from a second monitor, or located somewhere where all four corners of the page are visible) and open in an image editor.
3. Determine the pixel coordinates of the boundaries of the page.
4. Do some simple math to convert to the values needed below:
```py
REGION = [<left>, <top>, <width>, <height>]
```