def find_merchant(text):
    """The store's name is usually the first line of the receipt."""
    lines = text.splitlines()
    if len(lines) == 0:
        return "not found"
    return lines[0]


def find_date(text):
    """Looks for a word with two slashes in it, such as 12/18/2026."""
    for word in text.split():
        if word.count("/") == 2:
            return word
    return "not found"


def find_total(text):
    """The total is usually the biggest amount on the receipt."""
    amounts = []
    for word in text.split():
        word = word.strip("$₹€£").replace(",", "")
        parts = word.split(".")
        # An amount has one dot with 2 digits after it, such as 4.50
        if len(parts) == 2 and len(parts[1]) == 2:
            try:
                amounts.append(float(word))
            except ValueError:
                pass  # It looked like an amount but wasn't, such as "ab.cd"
    if len(amounts) == 0:
        return "not found"
    return f"{max(amounts):.2f}"


if __name__ == "__main__":
    with open("receipt.txt") as f:
        text = f.read()
    print("Merchant:", find_merchant(text))
    print("Date:", find_date(text))
    print("Total:", find_total(text))