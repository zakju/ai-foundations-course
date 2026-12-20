# Exercises

One Python exercise per unit, in [exercises/](../exercises/). Each file has functions to fill in (marked `TODO`) and a `check()` that tests them:

```sh
python exercises/01_counting_and_probability.py    # "All checks passed" when done
```

- Work in the exercise file. Look at [exercises/solutions/](../exercises/solutions/) only after the checks pass, or after a real attempt.
- Many checks compare a from-scratch answer with a simulation or a NumPy built-in, so a passing check means the math and the code agree.
- The blank files are generated from the solutions by `build/make_exercises.py`. To restart an exercise, run it again (it overwrites the work in `exercises/`).

| Unit | Exercise | Builds |
|---|---|---|
| 1 | [01_counting_and_probability.py](../exercises/01_counting_and_probability.py) | Counting, password keyspace, birthday problem (exact and simulated) |
| 2 | [02_conditional_probability_and_bayes.py](../exercises/02_conditional_probability_and_bayes.py) | Alert posterior, two detectors, simulation check |
| 3 | [03_random_variables.py](../exercises/03_random_variables.py) | Expected value and variance from a PMF, a continuous mean by integration |
| 4 | [04_distributions_and_correlation.py](../exercises/04_distributions_and_correlation.py) | Binomial, Poisson and normal CDF; covariance and correlation |
| 5 | [05_law_of_large_numbers_and_clt.py](../exercises/05_law_of_large_numbers_and_clt.py) | Sample means, standard error, a CLT probability |
| 6 | [06_maximum_likelihood.py](../exercises/06_maximum_likelihood.py) | Grid and closed-form MLE for Bernoulli, exponential and normal |
| 7 | [07_hypothesis_tests_and_confidence_intervals.py](../exercises/07_hypothesis_tests_and_confidence_intervals.py) | z-test, z interval, bootstrap interval, coverage simulation |
| 8 | [08_bayesian_inference.py](../exercises/08_bayesian_inference.py) | Bayes table, beta-binomial update, grid check |
| 9 | [09_vectors_and_matrices.py](../exercises/09_vectors_and_matrices.py) | Dot product, norm, cosine similarity, matrix product by hand |
| 10 | [10_solving_linear_systems.py](../exercises/10_solving_linear_systems.py) | Gaussian elimination with partial pivoting, 2 × 2 inverse |
| 11 | [11_vector_spaces_basis_and_rank.py](../exercises/11_vector_spaces_basis_and_rank.py) | Rank by row reduction, independence, span, nullity |
| 12 | [12_projections_and_least_squares.py](../exercises/12_projections_and_least_squares.py) | **Build 1:** projections, normal equations, linear regression, R² |
| 13 | [13_eigenvalues_and_eigenvectors.py](../exercises/13_eigenvalues_and_eigenvectors.py) | 2 × 2 eigenvalues, power iteration, a Markov chain's stationary distribution |
| 14 | [14_svd_and_pca.py](../exercises/14_svd_and_pca.py) | **Build 2:** PCA via the SVD, low-rank approximation |
| 15 | [15_derivatives_and_gradients.py](../exercises/15_derivatives_and_gradients.py) | Numerical gradient check, MSE and log-loss gradients |
| 16 | [16_gradient_descent.py](../exercises/16_gradient_descent.py) | **Build 3:** gradient descent, logistic regression on toy login data |

## Setup

**Required:** Python 3.10 or newer, plus the packages in [requirements.txt](../requirements.txt): NumPy, Matplotlib and Jupyter.

```sh
python -m venv .venv
.venv\Scripts\activate          # Windows; on macOS or Linux: source .venv/bin/activate
pip install -r requirements.txt
```

**Recommended editor:** [VS Code](https://code.visualstudio.com/) with the Python and Jupyter extensions. Run an exercise with the Run button, or load it into a notebook with `%run exercises/01_counting_and_probability.py` to experiment and plot next to it. Any editor that runs Python works.

**No-install alternative:** [Google Colab](https://colab.research.google.com/) runs notebooks in the browser with NumPy and Matplotlib preinstalled. Upload an exercise file and `%run` it. Check that `numpy.__version__` is 2.0 or newer, or run `!pip install -U numpy`.

**Anki deck:** build `dist/ai-foundations.apkg` as described in [Build](build.md) and import it into [Anki](https://apps.ankiweb.net/). Re-importing an updated build keeps review history.
