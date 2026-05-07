````md
# IPL Data Analytics

## Project Setup

Create virtual environment:

```bash
python3 -m venv .venv
````

Activate virtual environment:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Project

Run all problems:

```bash
python3 main.py
```

Run individual files:

```bash
python3 src/problem1.py
python3 src/problem2.py
python3 src/problem3.py
python3 src/problem4.py
python3 src/problem5.py
python3 src/problem6.py
python3 src/problem7.py
python3 src/problem8.py
```

## Generate Requirements File

```bash
pip freeze > requirements.txt
```

## Check Code Quality

Run flake8:

```bash
flake8 src/
```

Run pylint:

```bash
pylint src/
```

## Output

Generated plots are saved in the `plots/` folder.

```
```
