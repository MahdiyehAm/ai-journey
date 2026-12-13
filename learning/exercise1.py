def even_squars(nums: list[int]) -> list[int]:
    return [x * x for x in nums if x % 2 == 0]

def word_conunt(text: str) -> dict[str, int] :
    counts: dict[str: int] = {}
    for char in text:
        if char.isspace():
            continue
        counts[char] = counts.get(char, 0) + 1
    return counts
# print("hello word is: ", word_conunt("hello word"))


def group_by_role(users: list[dict]) -> dict[str, list[str]]: 
    roles: dict[str: list[str]] = {}

    for user in users:
        roles.setdefault(user["role"], []).append(user["name"])
    return roles

users = [{"name": "Ana", "role": "dev"}, {"name": "Raj", "role": "pm"},
         {"name": "Li", "role": "dev"}]
print(group_by_role(users))