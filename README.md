# Manimations

A small Python project built with **Manim** to visualize mathematical ideas and sorting algorithms.

This repository currently contains:
- a **quadratic equation solver and graph visualizer**
- a **bubble sort visualizer**
- a **selection sort visualizer**

The goal of this project is to combine programming with visual explanations, especially for math and algorithmic thinking.

---

## Features

### Quadratic Solver Visualization
The quadratic visualization:
- computes the discriminant
- determines whether the equation has two real roots, one repeated root, or no real roots
- shows the algebraic steps used in solving the equation
- plots the quadratic function on axes
- highlights the roots when they exist
- labels the vertex of the parabola

### Bubble Sort Visualization
The bubble sort animation:
- displays the array as visual elements
- highlights comparisons in red
- swaps elements visually
- counts comparisons
- marks elements green as they become sorted

### Selection Sort Visualization
The selection sort animation:
- highlights the unsorted part of the array
- tracks the current index `i`
- identifies the minimum value in the unsorted section
- swaps elements visually
- marks the sorted portion in green

---

## Technologies Used

- **Python**
- **Manim**

---

## How To Run

Make sure to install Manim via: **pip install manim**
Then, within quadratic.py feel free to change the values
qd = QuadraticSolver(3, -14, 7) -> (#,#,#) Note: High Values may cause bugs to occur

To create the videos use the following commands:
manim -pqh filename.py SceneName
Example: manim -pqh quadratic.py QuadraticView

Recommendation: 
Create a virtual environment then within it install quadratic.py and bubbleSort.py
To make the environment on Windows simply open your terminal and type: 
- python3 -m venv .venv
- .\\.venv\Scripts\Activate.ps1

---

## Project Structure

```text
manimations/
├── quadratic_visualizer.py
├── sorting_visualizers.py
└── README.md