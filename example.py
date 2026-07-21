def hello_faasr(name="world"):
    faasr_log(f"Hello, {name}! This ran via FaaSr.")  # noqa: F821
    print(f"Hello, {name}! This ran via FaaSr.")
    return True
