# Известны две скорости: одна в километрах в час, другая — в метрах в секунду. Какая из скоростей больше?
def compare_speeds(speed_kmh, speed_ms):

    speed_kmh_in_ms = speed_kmh * (5 / 18)

    if speed_kmh_in_ms > speed_ms:
        return "Скорость в км/ч больше"
    elif speed_kmh_in_ms < speed_ms:
        return "Скорость в м/с больше"
    else:
        return "Скорости равны"


speed_kmh = 72
speed_ms = 20

result = compare_speeds(speed_kmh, speed_ms)
print(result)
