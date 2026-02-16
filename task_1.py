from pathlib import Path


def total_salary(path: str | Path) -> tuple[int, int]:
    """
    Calculates total salary amount and average salary
    
    Parameters:
        path(str | Path): path to the file with salary data

    Returns:
        tuple(int, int): total salary and average salary
        tuple(int, int): if empty file, file does not exist or filr corrupt - returns (0, 0)
    """
    try:
        # Normalize the input to Path type
        path = Path(path)

        # Creating counters
        total = 0
        count = 0

        # Opening the file in read mode and utf-8 encoding
        with open(path, "r", encoding="utf-8") as f:
            # iterating lines
            for line in f:
                # formatting and assigning data to variables
                _, salary = line.strip().split(",")
                # adding salary to total salary counter
                total += int(salary)
                # counting quantity of entries in the file for average salary calculation
                count += 1
            
            # handling empty file
            if not count:
                return 0, 0
            
            # calculating average
            average = total // count
            # returning the result
            return total, average
        
    # handling invalid path
    except FileNotFoundError:
        print("File does not exist")
        return 0, 0

    # handling corrupt file
    except (ValueError, IndexError):
        print("File is corrupted")
        return 0, 0


def main():
    p = Path('salary.txt').absolute()
    total, average = total_salary(p)
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")


if __name__ == "__main__":
    main()