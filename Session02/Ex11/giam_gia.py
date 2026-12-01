def validate_percent(percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

def discounted_price(price, percent):
    validate_percent(percent)

    new_price = price * (100 - percent) // 100
    rounded_price = new_price // 1000 * 1000

    if rounded_price < 1000:
        rounded_price = 1000

    return rounded_price

def apply_discount_in_place(prices, percent):
    validate_percent(percent)

    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)

    return None

def discounted_copy(prices, percent):
    validate_percent(percent)

    result = []

    for price in prices:
        result.append(discounted_price(price, percent))

    return result

def total_after_discount(prices, percent):
    validate_percent(percent)

    total = 0

    for price in prices:
        total += discounted_price(price, percent)

    return total

if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]

    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))

    print("Xem trước:", discounted_copy(prices, 15), "| giá gốc:", prices)

    print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))

    print("Áp dụng tại chỗ trả về:", apply_discount_in_place(prices, 15))

    print("Giá sau khi áp dụng:", prices)

    print("Gian hàng trống:", discounted_copy([], 15), total_after_discount([], 15))

    try:
        discounted_price(259000, 95)
    except ValueError as e:
        print("Giảm 95%:", e)