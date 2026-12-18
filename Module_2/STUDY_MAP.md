# Module 2 study map (Linear Algebra for ML)

Open the notebooks in `notebooks/` in this order. The number in the file name is the revision order.

## How to revise
1. Read the notes notebook for a class and run every cell. The figures show each idea fastest.
2. Read its cheat sheet, then try the self-check questions before opening the answers.
3. Read the concepts and examples in `02_Linear_Algebra_Concepts.ipynb`, then do the problems in `06_Linear_Algebra_Practice_By_Class.ipynb` on paper first, then compare.

## Notebooks
| # | Notebook | What it covers |
|---|---|---|
| 01 | `01_Linear_Algebra_1_Notes.ipynb` | Class 1: why maths for ML, features and target, regression vs classification, decision boundaries, lines, planes, halfspaces, vectors and norms, manual optimisation |
| 02 | `02_Linear_Algebra_Concepts.ipynb` | Concepts behind the practice problems with new worked examples and code checks, no questions: lines and slopes, `w.x + w0` score and half spaces, distances (point, origin, parallel lines, confidence), vectors (transpose, angle, unit vectors, projection, cosine similarity), perceptron update and accuracy, cheat sheet and common slips |
| 03 | `03_Linear_Algebra_Class2_Notes.ipynb` | Class 2: decision boundary in code, halfspaces, vectors, L1 and L2 norms, matrix multiplication, dot product, cosine similarity, link to coordinate geometry |
| 04 | `04_Linear_Algebra_Class3_Notes.ipynb` | Class 3: trigonometry, unit vector, vector projection, shifting a line (bias), weight vector perpendicular to the line, distance from origin to a line, point to line, between parallel lines, halfspaces and signed distance, circle (center, radius, inside or outside), SVM margin link |
| 05 | `05_Linear_Algebra_Class4_PreRead.ipynb` | Class 4 pre-read and practice: putting it together (loss function), mathematical representation, perceptron learning algorithm, coding it, circle, 16 problems (easy, medium, hard) with hidden answers |
| 06 | `06_Linear_Algebra_Practice_By_Class.ipynb` | All 34 practice problems, grouped by class (1 to 4), the problems of each class at the end of that class. Problem numbers are quoted in the other notebooks |

## Problems in notebook 06 (grouped by class there)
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
23. Perpendicular distance of a point from a line (`|w.p + w0| / |w|`)
24. Projection length of 3D vectors when the dot product is 0 (perpendicular, so the projection is 0)
25. Angle between two 2D vectors as a cos inverse (`cos(theta) = A.B / (|A||B|)`)
26. Perpendicular distance between two parallel lines with the same `w` (`|w0_1 - w0_2| / |w|`)
27. What a projection length of 0 implies (perpendicular, not parallel or collinear)
28. Distance of a line from the origin, second example (`|w0| / |w|`)
29. Distance of a point from a line, second example (`|w.p + w0| / |w|`)
30. New equation after one perceptron update, including the intercept (`w = w + y*x` on the misclassified point, `x = [x1, x2, 1]`)
31. Which points a 3D plane classifies wrongly (compare the sign of the score with the label, wrong points are where the perceptron fires)
32. Parallel plane at a given distance on the positive side (keep `w`, subtract `d * |w|` from the constant)
33. Distance between two hyperplanes with different-sized `w` (scale first, then `|w0_1 - w0_2| / |w|`)
34. Values that make two vectors perpendicular (dot product 0, one equation with two unknowns)

## Progress
- Done: classes 1, 2 and 3 notes, class 4 pre-read (05), problems 1 to 34 (concepts in 02, problems in 06).
- Next class: expect the perceptron (finding misclassified points and nudging `w` and `w0`), then derivatives and optimisation.
- Class board PDFs and the class notebook live in `data/` (not committed).
