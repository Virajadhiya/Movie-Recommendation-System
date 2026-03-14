# 🎬 Movie Recommendation System using DAA Concepts

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20App-black?logo=flask)
![DAA](https://img.shields.io/badge/Design%20%26%20Analysis%20of%20Algorithms-Applied-green)
![Status](https://img.shields.io/badge/Project-Working-success)

---

## 📌 Project Overview

This project is a **Movie Recommendation System** built using **Python + Flask**, where users can filter movies based on:

* 🎥 Movie Name
* 🎭 Genre
* 🌐 Language
* ⭐ Rating Range
* 📈 Popularity Range

The system returns:

✅ Matching movies
✅ Suggested similar movies

---

## 🚀 Live Features

✔ Fast movie search
✔ Multi-filter recommendation
✔ Interactive web interface
✔ Smart suggestions
✔ Efficient indexing for quick retrieval

---

## 🧠 DAA Concepts Used

This project applies important **Design and Analysis of Algorithms (DAA)** concepts:

### 1️⃣ Inverted Indexing

Used in `app.py`

An inverted index stores mappings like:

* word → movie IDs
* genre → movie IDs
* language → movie IDs

This reduces searching complexity significantly.

### Example:

```
Sci-Fi → {Inception, Interstellar, The Matrix}
English → {Inception, Joker, Whiplash}
```

✅ **Why used?**
Instead of scanning all movies every time, search directly jumps to matching records.

**Complexity Improvement:**

* Normal Search → O(n)
* Indexed Search → O(k)

---

### 2️⃣ Set Intersection Optimization

Used during multi-filter recommendation.

When multiple filters are selected:

```
Genre ∩ Language ∩ Rating ∩ Popularity
```

Only common matching movies are returned.

✅ Efficient because set operations are very fast.

---

### 3️⃣ Red-Black Tree

Implemented in `main.py`

Used for balanced movie storage.

### Why Red-Black Tree?

It maintains:

✔ Balanced insertion
✔ Sorted retrieval
✔ Fast searching

### Complexity:

* Insert → O(log n)
* Search → O(log n)

---

### 4️⃣ Range Parsing Algorithm

Used for:

* Rating range
* Popularity range

Example:

```
8-9
80-95
```

Converted into min-max bounds for filtering.

---

### 5️⃣ Filtering Logic with Conditional Pruning

Movies failing early conditions are skipped immediately.

This reduces unnecessary checks.

---

## 🏗 Project Structure

```
DAA_Innovative/
│── app.py
│── main.py
│── main2.py
│── main3.py
│── movies_data.py
│
├── templates/
│   ├── index.html
│   └── results.html
```

---

## ⚙️ Tech Stack

* Python
* Flask
* HTML
* Bootstrap
* Jinja2

---

## ▶️ How to Run

### Install dependencies

```bash
pip install flask
```

### Run project

```bash
python app.py
```

### Open browser

```
http://127.0.0.1:5000
```

---

## 📷 System Flow

User Input
⬇
Inverted Index Search
⬇
Filter Matching
⬇
Set Intersection
⬇
Recommendation Output

---

## 📊 Algorithm Efficiency

| Operation             | Complexity   |
| --------------------- | ------------ |
| Name Search           | O(k)         |
| Genre Filter          | O(1) average |
| Language Filter       | O(1) average |
| Red-Black Tree Search | O(log n)     |

---

## 🎯 Educational Value

This project demonstrates how DAA concepts are used in real systems like:

* Netflix
* Prime Video
* Spotify recommendation search

---

## 🔥 Future Improvements

* Collaborative filtering
* ML recommendation engine
* IMDb API integration
* User login + watch history

---

## 👨‍💻 Author

Developed as a **DAA Innovative Project**

---

⭐ If you like this project, give it a star.
