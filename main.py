# main_parser.py
import re
import time
import functools
from functools import wraps


# --- PART 1: THE DECORATOR ---
def execution_timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        value = func(*args, **kwargs)
        end_time = time.perf_counter()
        run_time = end_time - start_time
        print(f"Finished {func.__name__}() in {run_time:.4f} seconds")
        return value

    return wrapper


# --- PART 2: THE GENERATOR ---
def log_reader(filepath):
    try:
        with open(filepath, 'r') as file:
            for line in file:
                yield line.strip()
    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found.")


# --- PART 3: THE PARSER CLASS ---
class LogAnalyzer:
    def __init__(self, filepath):
        self.filepath = filepath
        # Regex Explanation:
        # \[     -> Match literal '['
        # (.*?)  -> Group 1: Capture any character non-greedily (Timestamp)
        # \]     -> Match literal ']'
        #  -     -> Match ' - '
        # (\w+)  -> Group 2: Capture word characters (The Level: INFO, ERROR)
        #  -     -> Match ' - '
        # (.*)   -> Group 3: Capture the rest of the line (The Message)
        self.pattern = re.compile(r"\[(.*?)\] - (\w+) - (.*)")

    @execution_timer
    def analyze_errors(self):
        error_count = 0

        # Iterating through the generator
        for line in log_reader(self.filepath):
            match = self.pattern.search(line)

            if match:
                # Group 2 corresponds to the log level (INFO, ERROR, etc.)
                log_level = match.group(2)

                if log_level == "ERROR":
                    error_count += 1

        return error_count


if __name__ == "__main__":
    # Ensure you have run your 'setup_data.py' script first to create this file!
    analyzer = LogAnalyzer("server.log")
    print("Starting analysis...")
    count = analyzer.analyze_errors()
    print(f"Total Errors found: {count}")

