"""The alarm clock's one-line text after the fifth snooze."""

SNOOZES = 5


def alarm_clock_text():
    return (
        "That's five snoozes. I hereby resign as your alarm "
        "and accept my new role: witness."
    )


if __name__ == "__main__":
    print(alarm_clock_text())
