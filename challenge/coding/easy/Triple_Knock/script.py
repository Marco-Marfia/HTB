# keys by which to sort the list
def parse_key(entry):
    parts = entry.split()
    user = parts[0]
    day, month = parts[1].split("/")
    hour, minute = parts[2].split(":")
    return (int(month), int(day), user, int(hour), int(minute))

# convert month, day, hour and minutes into minutes
def to_minutes(entry):
    parts = entry.split()
    day, month = parts[1].split("/")
    hour, minute = parts[2].split(":")
    return int(month) * 30 * 24 * 60 + int(day) * 24 * 60 + int(hour) * 60 + int(minute)

# number of lines
raws = int(input().split()[0]) + 1
# list of the lines
total_entries = []
for n in range(1, raws):
    total_entries.append(input())

# list with only the failed attempts
failed_attempts = [attempt for attempt in total_entries if "[failure]" in attempt]
# list sorted by date, user and time
attempts_sorted = sorted(failed_attempts, key=parse_key)

# list of the users who were attacked
targeted = []
for i in range(len(attempts_sorted) - 2):
    # 3 consecutive attempts
    attempt_a, attempt_b, attempt_c = attempts_sorted[i], attempts_sorted[i + 1], attempts_sorted[i + 2]
    # attempt_a.split()[0] is the username
    if (attempt_a.split()[0] == attempt_b.split()[0] == attempt_c.split()[0] and to_minutes(attempt_c) - to_minutes(attempt_a) < 10):
        targeted.append(attempt_a.split()[0])

# from the list we build a string with the names sorted and separated by a space
print(" ".join(sorted(targeted)))
