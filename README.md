# Basics in Applied Mathematics – Practical Exercise (WS 2026/27)

Materials for the practical exercise (Praktische Übung) of *Basics in Applied Mathematics*, University of Freiburg, winter semester 2026/27.

Course page: https://pfaffelh.github.io/hp/2026WS_BAM.html. All dates, the assignment of topics and other announcements are published there.

## How to obtain the Studienleistung

Each lecturer provides a list of projects. You work in groups of two. Each group is assigned one project, writes a joint report and gives a presentation. Passing the practical exercise is part of the Studienleistung for BAM.

The practical exercise takes place after the end of the lecture period (13 February 2027). The report is due on Thursday 18 February 2027, and the presentations take place in the week 22–26 February 2027. The exact days of the presentations will be announced on the course page.

## Projects

| Part | Lecturer | Material |
|---|---|---|
| I – Numerics | JProf. Dr. Diyora Salimova | [Numerics/](Numerics/) – project descriptions, `starter.py`, data |
| II – Probability | Prof. Dr. Peter Pfaffelhuber | [Probability/](Probability/) – project descriptions |
| III – Optimization | Dr. Simon Buchwald | [Optimization/](Optimization/) – project tracks |

Read the general remarks at the start of each project description before you begin.

**Groups, deadlines, report and presentation: see [GUIDELINES.md](GUIDELINES.md).**

**Which projects are still free: see [PROJECTS.md](PROJECTS.md).**

## Getting the files

Either click **Code → Download ZIP** on this page, or

```
git clone https://github.com/samueladeosun/BAM-Practical-Exercise-WS2627.git
```

The Numerics helper `starter.py` expects the `data/` folder next to it. Keep the folder structure as it is.

## Python

The projects use Python with NumPy, SciPy and Matplotlib (Optimization Track I also uses scikit-learn for the data set). If you have not installed Python, you can work in the browser with [Google Colab](https://colab.research.google.com) or [JupyterLite](https://jupyter.org/try-jupyter/lab). Upload the files you need.

If you are new to programming, see the course [Python for Data Analysis](https://pfaffelh.github.io/python_for_data/).

## Report

There are two LaTeX templates in [report_template/](report_template/). Choose one:

- [`report_simple.tex`](report_template/report_simple.tex): a short report with the required sections and examples of an equation, a figure and a table.
- [`report_article.tex`](report_template/report_article.tex): an article layout with abstract, key words, and examples of an algorithm, figures with subfigures, a table and a theorem.

Both compile with `pdflatex` or on Overleaf (upload the template together with `ufr-logo-blue.pdf` and compile). To see what they look like, open the previews [report_simple.pdf](report_template/report_simple.pdf) and [report_article.pdf](report_template/report_article.pdf). You may use another layout as long as your report contains the same information.

## Data sources

See [Numerics/data/README.txt](Numerics/data/README.txt). The airport and route data come from OpenFlights (Open Database License). The CO₂ series comes from the NOAA Global Monitoring Laboratory.

## Contact

Samuel A. Adeosun (samuel.adeosun@stochastik.uni-freiburg.de), Department of Mathematical Stochastics, coordinates the practical exercise. For organisational questions and help with your project, come to the consultation hours or write to him.

For questions about the content of a project, you may also write to the lecturer of that part. Please put Samuel in copy, so that he can follow up in the consultation hours.
