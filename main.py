from renaissance import painting_r, building_r, sculpture_r


if __name__ == "__main__":
    print("Festmény:")
    print(painting_r)
    print(painting_r.name)
    print(painting_r.date)
    print(painting_r.artist)
    print(painting_r.medium)
    print()

    print("Épület:")
    print(building_r)
    print(building_r.name)
    print(building_r.date)
    print(building_r.architect)
    print(building_r.city)
    print()

    print("Szobor:")
    print(sculpture_r)
    print(sculpture_r.name)
    print(sculpture_r.date)
    print(sculpture_r.material)
    print(sculpture_r.size)