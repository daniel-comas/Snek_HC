# Shork!

A small Pygame arcade game: help the whale shark (the "shork") catch falling fish before they hit the bottom of the screen.

## Description

Shork! is a single-screen catching game made with Python and pygame-ce. You control a whale shark at the bottom of an underwater scene and move it left and right to catch a fish falling from the top. Each catch adds to the "Fish caught" counter, and a new fish drops from a random spot. If a fish gets past you, the game ends with a "You dropped a fish! Shork is hungry :(" screen.

<!-- ### Screenshots

add screenshots -->

## Getting Started

### Dependencies

* Python 3.10 or newer
* [pygame-ce](https://pyga.me/) (the community edition of pygame). The code uses `Surface.width`, which the original `pygame` package doesn't have.
* Should work on Windows, macOS or Linux

### Installing

* Clone the repository:
```
git clone <repo-url>
cd Snek_HC
```
* Install pygame-ce:
```
pip install pygame-ce
```
* Keep the `imgs/` folder next to `main.py`.

### Executing program

* Run the game from the project folder:
```
python main.py
```
* Use the **Left** and **Right** arrow keys to move the shork.
* Catch each falling fish before it reaches the bottom.
* To quit, close the window.

## Help

* **`FileNotFoundError` for an image:** run the game from the project folder, because the image paths are relative to it.
* **`AttributeError: 'pygame.surface.Surface' object has no attribute 'width'`:** you have the original `pygame` installed instead of `pygame-ce`. Fix it with:
```
pip uninstall pygame
pip install pygame-ce
```

## License

This project is licensed under the DanielComas License
