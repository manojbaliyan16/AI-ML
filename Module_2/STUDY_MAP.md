# Module 2 study map (Linear Algebra for ML)

Open the notebooks in `notebooks/` in this order. The number in the file name is the revision order.

## How to revise
1. Read the notes notebook for a class and run every cell. The figures show each idea fastest.
2. Read its cheat sheet, then try the self-check questions before opening the answers.
3. Do the problems in `02_Linear_Algebra_1_Problems.ipynb` on paper first, then compare.

## Notebooks
| # | Notebook | What it covers |
|---|---|---|
| 01 | `01_Linear_Algebra_1_Notes.ipynb` | Class 1: why maths for ML, features and target, regression vs classification, decision boundaries, lines, planes, halfspaces, vectors and norms, manual optimisation |
| 02 | `02_Linear_Algebra_1_Problems.ipynb` | Practice problems, one section each (see list below) |
| 03 | `03_Linear_Algebra_Class2_Notes.ipynb` | Class 2: decision boundary in code, halfspaces, vectors, L1 and L2 norms, matrix multiplication, dot product, cosine similarity, link to coordinate geometry |
| 04 | `04_Linear_Algebra_Class3_Notes.ipynb` | Class 3: trigonometry, unit vector, vector projection, shifting a line (bias), weight vector perpendicular to the line, distance from origin to a line, point to line, between parallel lines, halfspaces and signed distance, circle (center, radius, inside or outside), SVM margin link |
| 05 | `05_Linear_Algebra_Class4_PreRead.ipynb` | Class 4 pre-read and practice: putting it together (loss function), mathematical representation, perceptron learning algorithm, coding it, circle, 16 problems (easy, medium, hard) with hidden answers |

## Problems in notebook 02
1. Two lines: parallel, perpendicular or crossing (compare slopes)
2. Three lines (pair by pair, concurrent test)
3. Distance of a point from a plane (`abs(w.p + w0) / norm(w)`) and the ML link
4. Do points lie on a straight line (slope and intercept)
5. Confidence of prediction (distance from the boundary)
6. Transpose
7. Angle between two vectors (fill the blanks)
8. Length of the projection of one vector on another (`a.b / |b|`)
9. Common points of two planes (compare the ratios a, b, c)
10. Classify a point by the side of the plane (sign of `w.x + w0`)
11. Distance of a line from the origin (`|w0| / ||w||`)
12. Distance of a point from a line
13. Distance between two parallel planes (formula, and the via-origin method with its side catch)
14. Sign of cos(theta) for a point opposite to the weight vector
15. Distance between two parallel lines given as weight vectors (scale to the same w first)
16. Which half space is the origin in (sign of the bias w0)
17. Perceptron update rule (change w only on a misclassified point)
18. Projection length of 3D vectors and how the formula is built (`a.b / |b|`)
19. What a positive score says about a point (towards the normal, reading the wording)
20. Accuracy of a separating plane on a dataset (count the sign matches)
21. Angle between two unit vectors from a perpendicularity condition (expand the dot product, then `arccos`)
22. Which perceptron update equation is correct (`w = w + yi.xi`, score `w.xi + w0`)

## Progress
- Done: classes 1, 2 and 3 notes, class 4 pre-read (05), problems 1 to 22.
- Next class: expect the perceptron (finding misclassified points and nudging `w` and `w0`), then derivatives and optimisation.
- Class board PDFs and the class notebook live in `data/` (not committed).
