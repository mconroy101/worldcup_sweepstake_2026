import pandas as pd
import skunk
import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox

fsize = 14

flag_dict = {
    "United States": "us",
    "Mexico": "mx",
    "Canada": "ca",
    "Spain": "es",
    "Argentina": "ar",
    "France": "fr",
    "England": "gb-eng",
    "Brazil": "br",
    "Portugal": "pt",
    "Netherlands": "nl",
    "Belgium": "be",
    "Germany": "de",
    "Croatia": "hr",
    "Morocco": "ma",
    "Colombia": "co",
    "Uruguay": "uy",
    "Switzerland": "ch",
    "Japan": "jp",
    "Senegal": "sn",
    "Norway": "no",
    "Panama": "pa",
    "Egypt": "eg",
    "Algeria": "dz",
    "Scotland": "gb-sct",
    "Paraguay": "py",
    "Tunisia": "tn",
    "Cote de'Ivoire": "ci",
    "Uzbekistan": "uz",
    "Qatar": "qa",
    "Saudi Arabia": "sa",
    "South Africa": "za",
    "Jordan": "jo",
    "Cabo Verde": "cv",
    "Ghana": "gh",
    "Curacao": "cw",
    "Haiti": "ht",
    "New Zealand": "nz",
    "Bosnia&Herzegovina": "ba",
}


def load_countries(file="countries.txt"):
    all_countries = pd.read_table(
        file,
        sep="\s+",
        header=None,
        index_col=False,
        names=["Pot-1", "Pot-2", "Pot-3", "Pot-4"],
    )

    draw_1_countries = pd.concat(
        (all_countries["Pot-1"], all_countries["Pot-2"]),
        ignore_index=True,
    ).rename("Draw-1")

    draw_2_countries = pd.concat(
        (all_countries["Pot-3"], all_countries["Pot-4"]),
        ignore_index=True,
    ).rename("Draw-2")

    return draw_1_countries, draw_2_countries


def load_people(file="people.txt"):
    people = pd.read_table(file, header=None, index_col=False, names=["Name"])
    # print(people)

    # people = shuffle_people(people)

    return people


def shuffle_people(people):
    res = people.sample(frac=1).reset_index(drop=True)

    return res


def assign_countries(countries, people):
    result = people.join(countries)
    return result


def create_graphic(results):
    border = 0.1  # inch
    fig, ax = plt.subplots(1, 1, figsize=(8.27, 11.69))
    ax.set_xlim(0, 8.27)
    ax.set_ylim(11.69, 0)

    # Create a column of names
    names = results["Name"]
    d1 = results["Draw-1"]
    d2 = results["Draw-2"]

    n_rows = len(names)
    y_spacing = (11.69 - 2 * border) / (n_rows + 1)
    x_spacing = (8.27 - 2 * border) / 3

    flags_svg = {}

    col = 0

    for i, x in enumerate(names):
        ax.plot(
            [border, 8.27 - border],
            [
                border + y_spacing * (i + 1) - (y_spacing / 2),
                border + y_spacing * (i + 1) - (y_spacing / 2),
            ],
            color="k",
            lw=1,
        )

        ax.text(
            border + x_spacing * col,  # - (0.5 * x_spacing),
            border + y_spacing * (i + 1),
            x,
            va="center",
            ha="left",
            fontsize=fsize,
        )

    col = 1
    for i, x in enumerate(d1):
        # ax.plot(
        #     [border, 8.27 - border],
        #     [border + y_spacing * (i + 1), border + y_spacing * (i + 1)],
        #     color="k",
        # )
        x = x.replace("-", " ")
        # print(x)
        ax.text(
            border + x_spacing * col,  # - (0.5 * x_spacing),
            border + y_spacing * (i + 1),
            x,
            va="center",
            ha="left",
            fontsize=fsize,
        )
        # Get the flag svg
        flag_code = flag_dict[x]
        box = skunk.Box(30, 30, flag_code)
        ab = AnnotationBbox(
            box,
            (border + x_spacing * col - 0.4, border + y_spacing * (i + 1)),
            xybox=(
                border + x_spacing * col + x_spacing - 0.8,
                border + y_spacing * (i + 1),
            ),
            xycoords="data",
            boxcoords="data",
            arrowprops=None,
            frameon=False,
        )
        ax.add_artist(ab)

        flags_svg[flag_code] = (
            f"flag-icons-main/flag-icons-main/flags/4x3/{flag_dict[x]}.svg"
        )

    col = 2
    for i, x in enumerate(d2):
        # ax.plot(
        #     [border, 8.27 - border],
        #     [border + y_spacing * (i + 1), border + y_spacing * (i + 1)],
        #     color="g",
        # )
        x = x.replace("-", " ")
        # print(x)
        # Get the flag svg
        flag_code = flag_dict[x]
        box = skunk.Box(30, 30, flag_code)
        ab = AnnotationBbox(
            box,
            (border + x_spacing * col - 0.4, border + y_spacing * (i + 1)),
            xybox=(
                border + x_spacing * col + x_spacing - 0.8,
                border + y_spacing * (i + 1),
            ),
            xycoords="data",
            boxcoords="data",
            arrowprops=None,
            frameon=False,
        )
        ax.add_artist(ab)

        flags_svg[flag_code] = (
            f"flag-icons-main/flag-icons-main/flags/4x3/{flag_dict[x]}.svg"
        )
        x = x.replace("&", " and\n")
        ax.text(
            border + x_spacing * col,  # border + x_spacing * col - (0.5 * x_spacing),
            border + y_spacing * (i + 1),
            x,
            va="center",
            ha="left",
            fontsize=fsize,
        )
    for i, x in enumerate(["Name", "Country 1", "Country 2"]):
        # ax.plot(
        #     [border + x_spacing * (i), border + x_spacing * (i)],
        #     [border, 11.69 - border],
        #     color="g",
        # )
        # ax.plot(
        #     [
        #         border + x_spacing * (i + 1) - (0.5 * x_spacing),
        #         border + x_spacing * (i + 1) - (0.5 * x_spacing),
        #     ],
        #     [border, 11.69 - border],
        #     color="b",
        #     ls="--",
        # )
        ax.text(
            border + x_spacing * (i),
            border,
            x,
            va="center",
            ha="left",
            fontsize=fsize,
            fontweight="bold",
        )

    # ax.plot([border, 8.27 - border], [border, border], color="r")
    # ax.plot([border, 8.27 - border], [11.69 - border, 11.69 - border], color="r")
    # ax.text(border + 0.5, border + 0.5 + y_spacing * i, name)

    ax.axis("off")

    plt.tight_layout()
    # Add all the flags to placeholders
    svg = skunk.insert(flags_svg)
    with open("flagged.svg", "w") as f:
        f.write(svg)

    # plt.show()


def main():
    print("Hello from sweepstake!")
    d1, d2 = load_countries()
    p = load_people()

    # p = shuffle_people(p)
    res1 = assign_countries(d1, p)
    print(res1)

    # p = shuffle_people(p)
    res2 = assign_countries(d2, p)
    print(res2)

    # results = pd.merge(right=(res1, res2), on="Name")
    results = res1.merge(res2, on="Name", how="inner").sort_values("Name")

    print(results)
    results.to_clipboard()

    create_graphic(results)


if __name__ == "__main__":
    main()
