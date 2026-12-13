# Builds the history chart on the home page: how the patient felt vs. the forecast.
# The lines are an SVG that stretches to the card's width; the axis labels are HTML,
# so the text keeps its size on phones. templates/_history_chart.html draws it.

import math

WIDTH, HEIGHT = 1000, 300  # SVG coordinates (the SVG stretches to fit the card)
Y_TICKS = (0, 50, 100)  # few lines, so the chart stays easy to read
SERIES = ("felt", "predicted")


def _x(index, count):
    return index / (count - 1) * WIDTH if count > 1 else WIDTH / 2


def _y(score):
    return (1 - score / 100) * HEIGHT


def history_chart(history):
    """Returns everything the template needs to draw the chart, or None if there's no data."""
    count = len(history)
    if not any(day[key] is not None for day in history for key in SERIES):
        return None

    # One continuous line per series: days without data are skipped, joining the days around them
    lines = {}
    dots = []
    for key in SERIES:
        known = [i for i, day in enumerate(history) if day[key] is not None]
        lines[key] = " ".join(f"{_x(i, count):.1f},{_y(history[i][key]):.1f}" for i in known)
        if known:  # a dot on the latest value (and on a day all on its own, there's no line yet)
            i = known[-1]
            dots.append({
                "series": key,
                "left": _x(i, count) / WIDTH * 100,
                "top": _y(history[i][key]) / HEIGHT * 100,
            })

    # Date labels counting back from today, so today is always labelled: every day for the first
    # week, then every 7 days, and wider steps for long histories so there are never more than ~5.
    # (Every other one is "minor" and hidden on phones, where they wouldn't fit.)
    step = 1 if count <= 7 else 7 * math.ceil(count / 35)
    x_labels = []
    for n, i in enumerate(range(count - 1, -1, -step)):
        left = _x(i, count) / WIDTH * 100
        x_labels.append({
            "text": history[i]["date"].strftime("%d/%m"),
            "left": left,
            "align": "end" if left > 92 else "start" if left < 8 else "middle",
            "minor": n % 2 == 1,
        })

    return {
        "width": WIDTH,
        "height": HEIGHT,
        "grid": [_y(tick) for tick in Y_TICKS],
        "y_labels": [{"text": tick, "top": _y(tick) / HEIGHT * 100} for tick in Y_TICKS],
        "x_labels": x_labels,
        "lines": lines,
        "dots": dots,
        # For the hover readout: whole numbers out of 100, like everywhere else
        "days": [
            {
                "date": day["date"].strftime("%d/%m/%Y"),
                "felt": None if day["felt"] is None else f"{round(day['felt'])}/100",
                "predicted": None if day["predicted"] is None else f"{round(day['predicted'])}/100",
                "felt_top": None if day["felt"] is None else _y(day["felt"]) / HEIGHT * 100,
                "predicted_top": None if day["predicted"] is None else _y(day["predicted"]) / HEIGHT * 100,
            }
            for day in history
        ],
    }
