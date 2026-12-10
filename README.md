# Calculator App

A simple calculator written in Python. Supports `+`, `-`, `*`, `/`.
Available as a web UI or a command-line app.

## Web UI

```bash
python3 app.py
```

Then open http://127.0.0.1:8000 in your browser. Click the buttons or use
your keyboard (`0-9`, `+ - * /`, `Enter` for `=`, `Backspace`, `Esc` to clear).

## Command line

```bash
python3 calculator.py
```

Enter expressions in the form `<number> <operator> <number>`:

```
> 3 + 4
7
> 10 / 4
2.5
```

Type `q` to quit. The `calculate()` function can also be imported and used directly.

## Tests

```bash
python3 -m unittest test_calculator -v
```
