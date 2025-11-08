# Low-Level Graphics Assignment

## Project Overview

This project is a graphics demonstration that shows how to manipulate 2D objects using transformation matrices. The program, by default, displays 900 triangles on the screen. Each triangle independently rotates, grows and shrinks in size, and cycles through the colors of the rainbow.

## Technologies Used

* **Python:** The core programming language used for the project.
* **Pygame:** A set of Python modules designed for writing video games. It is used here to create the window, handle user input (like closing the window), and draw the shapes on the screen.
* **NumPy:** A library for the Python programming language, adding support for large, multi-dimensional arrays and matrices, along with a large collection of high-level mathematical functions to operate on these arrays. It is used for all matrix creation and multiplication operations.

## What I Learned

### How to work with NumPy & doing some cool stuff with transformation matrices

In all my years that I have been developing scripts and applications in Python, I never really got the chance to use NumPy. I have always leant more towards ideas or projects that never really required any math or complex data handling, so I never really had to touch NumPy. I remember having it in an old project for something, but if I am being honest, I do not think it should have been there (if I am remembering correctly, it was used for some file saving stuff).

Anyways, it was a refresher to use NumPy as it is intended in this project. I had a chance to try out some of the cool matrix logic we learned in class. I had to do a bit of research to get what I wanted as I am not very strong in math. I understand math well, I simply haven't taken anything past statistics.

With this, I learned that I enjoy doing this stuff. Maybe I will venture out on my own amnd learn some more math to continue to mess with this stuff.

## Installation and Running Instructions

1. **Prerequisites:** Ensure you have Python 3 installed on your system.

2. **Setup Virtual Environment:** It is recommended to run this project in a Python virtual environment. To create one, navigate to the project directory and run:

    ```sh
    python3 -m venv .venv
    ```

    Activate the environment. On macOS/Linux:

    ```sh
    source .venv/bin/activate
    ```

3. **Install Dependencies:** Install the necessary libraries using pip:

    ```sh
    python3 -m pip install pygame numpy
    ```

4. **Run the Project:** Execute the main script to run the demo:

    ```sh
    python3 main.py
    ```

## Third-Party Resources

This project does not use any third-party images, audio, or other assets. All graphics are generated programmatically.
