pattern = "roygbv"
pattern_map = {char: idx for idx, char in enumerate(pattern)}
idx_to_char = {idx: char for char, idx in pattern_map.items()}


def robot_travel(s: str) -> int:
    current = 0
    total = 0
    for char in s:
        target = pattern_map[char]
        dist = (target - current - 1) % 6 + 1
        total += dist
        current = target
    print(total)
    return total


def max_travel(s: str) -> str:
    from collections import Counter
    counts = Counter(s)
    current = 0
    result = []
    for _ in range(len(s)):
        best_dist = -1
        best_char = None
        for char, cnt in counts.items():
            if cnt == 0:
                continue
            target = pattern_map[char]
            dist = (target - current - 1) % 6 + 1
            if dist > best_dist:
                best_dist = dist
                best_char = char
        result.append(best_char)
        counts[best_char] -= 1
        current = pattern_map[best_char]
    return "".join(result)

robot_travel('bvobbvbvbrrvvoorrrvbvvbvvgvvogbgvgobrooorbvobbvvrvvrorgorbvovvgorvbbvbrbvovvrorbgvvvbvoboggovogrgvovbvgovrrbgbrborovvbgbobbovvrbgggbvorvvvvbbooovrbbvovvvgvboovbvovvvbrbovrvrbvvgogobvobbbvovovobovgrbrrvbovogvrbggbrvgrbobgvoovvbovbvvvvobbooorbbrovrbgvvrvrorgovgbvvoroorbvrgoggrrgobvvvbogbvvorovvrroooorgovgrvvovbvbvborrvobvbvbgvovrorbrggvbgvvogovovrbrvbovbvvbbbvvggvobvbvgrbbbgvbgbgvgvvbrbgvvrvorvooobboggrvgoovvvobgvvbvrvvbbbobovbobbovbovvovvrogoovvobborrbborbrobbbbggrorrrgvbvooogvvvvovvvvgbobrrvbbbgbbgbgbovbvvvobvovorbooobrbvbbovvbbbovbrvrgvbovrobgbroovrrogrrbgrbobovbvogoogvvvogorvvvgovovbrbvbrvvrrrogbovooogbgvvovvvvbogorgvovvvogoobobvvogbroobvovobobbvvbobrbovgogovrrbrgvrbggbvbbovooobovrvvvbgbvovvoobbgbvgbororvobbrobgovobvbbvvvvvogbvvvorbvrggovvovbbgvrvbrbbbboorooobbbgrvobvbvbrbgvvgbrrvbovoovvrrobrvggbborvbvbvoobgvvvborbvvrvorogbovoroorobrvvoogovobogvoogvbvbvvbbvgogvgrorgovbobbgoobbobbgrvgoorvbgvbrrvovovgvbvrrrgbovoobvvbbgobbrogoorrrbovggvvrvrbbbbrrvbvoovbvrvrrvogvrvbrrvovbobrvbvvrvvrggvbvogovvbrbvbobvvobrbogorgobbovoboorbrvogobrooobo')

