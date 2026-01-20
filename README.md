# Circle Drawer

This repository contains a small Tkinter application that draws perfect circles on a GUI canvas.

## Prerequisites

* Python 3.8 or newer.
* (Optional) Create a virtual environment named `testing` to isolate dependencies:

  ```bash
  python -m venv testing
  source testing/bin/activate  # On Windows use `testing\\Scripts\\activate`
  ```

Tkinter is included with most Python distributions. On Linux you may need to install the `python3-tk` package.

## Usage

Run the script and enter the desired radius in pixels. The application will draw the circle centered on the canvas. If the requested circle is larger than the canvas, the radius will be clamped to fit.

```bash
python circle_gui.py
```

Press **Enter** or click **Draw Circle** after changing the radius to update the drawing.
