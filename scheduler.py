def generate_schedule(subjects, days_left, difficulty, hours_per_day):
    schedule = []

    priorities = []
    for i in range(len(subjects)):
        score = (1 / (days_left[i] + 1)) * 0.7 + difficulty[i] * 0.3
        priorities.append((subjects[i], score))

    priorities.sort(key=lambda x: x[1], reverse=True)

    for subject, _ in priorities:
        allocated_time = round(hours_per_day / len(subjects), 2)
        schedule.append({
            "subject": subject,
            "hours": allocated_time
        })

    return schedule
