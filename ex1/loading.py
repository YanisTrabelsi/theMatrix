import importlib


def check_lib(modules: list[str]) -> bool:
    result: bool = True
    for module in modules:
        try:
            mod = importlib.import_module(module)
            print(f"\033[32m[OK]\033[0m {module} ", end="")
            print(f"({mod.__version__})")
        except ModuleNotFoundError:
            print(f"\033[31m[KO]\033[0m - run: pip install {module}")
            print("       or")
            print(f"       run: poetry add {module}")
            if (module != "requests"):
                result = False
    if (not result):
        print("\nIf modules are already added in pyproject.toml:")
        print("\tuse: poetry install")
    return (result)


if (__name__ == "__main__"):
    print("Checking dependencies:")
    if (check_lib(["numpy", "pandas", "matplotlib", "requests"])):
        import pandas
        import numpy as np
        import matplotlib.pyplot as plt

        tab: np.ndarray = np.random.randint(1, 10, (20, 2))
        df: pandas.DataFrame = pandas.DataFrame(tab, columns=["a", "b"])
        average: pandas.Series = (df["a"] + df["b"]) / 2
        fig, ax = plt.subplots(1, 1, figsize=(15, 7))
        ax.plot(df["a"], marker="o", label="col1")
        ax.plot(df["b"], marker="o", label="col2")
        ax.plot(average, marker="o", label="avg")
        ax.set_title("TABLEAU TROP STYLE")
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.set_xticks(np.arange(0, 21))
        print("Generating visualization in './graph.png...'")
        plt.savefig("./graph.png")
        print("Analysis completed !")
