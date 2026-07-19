# 🧠 Intelligent Graph Search Algorithms

A Python implementation of classical Artificial Intelligence search algorithms on a weighted graph. This project demonstrates how different search strategies explore a graph and compares the generated path and total traversal cost.

---

## 📌 Overview

This project implements several fundamental search algorithms commonly taught in Artificial Intelligence courses.

The graph represents a road network where:

- Nodes represent locations.
- Edges represent roads.
- Edge weights represent distances between locations.

The goal is to find a path from **Ferdowsi Square** to **Razi University** using different search techniques and compare their performance.

---

## ✨ Implemented Algorithms

- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Uniform Cost Search (UCS)
- A* Search
- Hill Climbing

---

## 🛠 Technologies

- Python 3
- heapq (Priority Queue)

No external libraries are required.

---

## 📂 Project Structure

```
.
├── AIp_MahdiHashemi.py
└── README.md
```

---

## ▶️ How to Run

Clone the repository:

```bash
git clone https://github.com/YourUsername/RepositoryName.git
```

Move into the project folder:

```bash
cd RepositoryName
```

Run the program:

```bash
python AIp_MahdiHashemi.py
```

---

## 📊 Program Output

For each algorithm, the program displays:

- Path found
- Total path cost
- Search result (for Hill Climbing)

Example:

```
BFS
Path:
Ferdowsi Square -> ...

Cost:
18.6
```

---

## 📖 Algorithms Included

### 🔹 Breadth-First Search (BFS)

Explores nodes level by level and guarantees the shortest path only when all edge costs are equal.

---

### 🔹 Depth-First Search (DFS)

Explores one branch as deeply as possible before backtracking.

---

### 🔹 Uniform Cost Search (UCS)

Always expands the node with the lowest accumulated path cost and guarantees the optimal solution.

---

### 🔹 A* Search

Uses both:

- Path cost (g)
- Heuristic estimate (h)

to efficiently find the optimal path.

Evaluation function:

```
f(n) = g(n) + h(n)
```

---

### 🔹 Hill Climbing

A heuristic local search algorithm that always moves toward the neighboring node with the best heuristic value.

This implementation also reports when the algorithm gets trapped in a local optimum.

---

## 🎯 Learning Objectives

- Understand graph search algorithms
- Compare uninformed and informed search methods
- Observe the effect of heuristic functions
- Compare path quality and traversal cost

---

## 👨‍💻 Author

**Mahdi Hashemi**

Computer Science Student

Artificial Intelligence Course Project

---

## ⭐ Repository Purpose

This repository is intended for educational purposes and demonstrates the implementation of classical AI search algorithms in Python.
