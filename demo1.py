MENU = {
    "鲜肉馄饨大碗": 13,
    "鲜肉馄饨小碗": 10,
    "虾仁馄饨大碗": 15,
    }
def price_of(name):
    if name not in MENU:
        return None
    return MENU[name]

print(price_of("鲜肉馄饨大碗"))
print(price_of("虾仁馄饨小碗"))
print(price_of("大碗鲜肉馄饨"))