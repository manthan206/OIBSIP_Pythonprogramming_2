
import matplotlib.pyplot as plt
from matplotlib.dates import DateFormatter
from datetime import datetime


def show_graph(records, username):
    """
    Display historical BMI calculations for one user.

    Each record contains:
    id, weight, height, bmi, category, recorded_at
    """

    if not records:
        raise ValueError("No historical records available.")

    try:
        dates = [
            datetime.strptime(record[5], "%Y-%m-%d %H:%M:%S")
            for record in records
        ]

        bmi_values = [
            float(record[3])
            for record in records
        ]

        fig, ax = plt.subplots(figsize=(10, 5))

        ax.plot(
            dates,
            bmi_values,
            marker="o",
            markersize=7,
            linewidth=2,
            label="Recorded BMI"
        )

        ax.set_title(
            f"BMI Calculation History - {username}",
            fontsize=15,
            fontweight="bold"
        )

        ax.set_xlabel("Recorded Date")
        ax.set_ylabel("Calculated BMI")

        ax.xaxis.set_major_formatter(
            DateFormatter("%d-%m-%Y\n%H:%M")
        )

        ax.grid(True, linestyle="--", alpha=0.4)
        ax.legend()

        fig.autofmt_xdate()
        fig.tight_layout()

        plt.show()

    except (ValueError, TypeError, IndexError) as error:
        raise ValueError(
            f"Unable to generate graph: {error}"
        )
