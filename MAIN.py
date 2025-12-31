def single_filers(income):
    p10, p15, p25, p28, p33, p35 = 0.10, 0.15, 0.25, 0.28, 0.33, 0.35

    if income <= 8350:
        tax = income * p10
    elif income <= 33950:
        tax = 8350 * p10 + (income - 8350) * p15
    elif income <= 82250:
        tax = (
            8350 * p10
            + (33950 - 8350) * p15
            + (income - 33950) * p25
        )
    elif income <= 171550:
        tax = (
            8350 * p10
            + (33950 - 8350) * p15
            + (82250 - 33950) * p25
            + (income - 82250) * p28
        )
    elif income <= 372950:
        tax = (
            8350 * p10
            + (33950 - 8350) * p15
            + (82250 - 33950) * p25
            + (171550 - 82250) * p28
            + (income - 171550) * p33
        )
    else:
        tax = (
            8350 * p10
            + (33950 - 8350) * p15
            + (82250 - 33950) * p25
            + (171550 - 82250) * p28
            + (372950 - 171550) * p33
            + (income - 372950) * p35
        )

    print("Tax:", tax)


def married_filing_jointly(income):
    p10, p15, p25, p28, p33, p35 = 0.10, 0.15, 0.25, 0.28, 0.33, 0.35

    if income <= 16700:
        tax = income * p10
    elif income <= 67900:
        tax = 16700 * p10 + (income - 16700) * p15
    elif income <= 137050:
        tax = (
            16700 * p10
            + (67900 - 16700) * p15
            + (income - 67900) * p25
        )
    elif income <= 208850:
        tax = (
            16700 * p10
            + (67900 - 16700) * p15
            + (137050 - 67900) * p25
            + (income - 137050) * p28
        )
    elif income <= 372950:
        tax = (
            16700 * p10
            + (67900 - 16700) * p15
            + (137050 - 67900) * p25
            + (208850 - 137050) * p28
            + (income - 208850) * p33
        )
    else:
        tax = (
            16700 * p10
            + (67900 - 16700) * p15
            + (137050 - 67900) * p25
            + (208850 - 137050) * p28
            + (372950 - 208850) * p33
            + (income - 372950) * p35
        )

    print("Tax:", tax)


def married_filing_separately(income):
    p10, p15, p25, p28, p33, p35 = 0.10, 0.15, 0.25, 0.28, 0.33, 0.35

    if income <= 8350:
        tax = income * p10
    elif income <= 33950:
        tax = 8350 * p10 + (income - 8350) * p15
    elif income <= 68525:
        tax = (
            8350 * p10
            + (33950 - 8350) * p15
            + (income - 33950) * p25
        )
    elif income <= 104425:
        tax = (
            8350 * p10
            + (33950 - 8350) * p15
            + (68525 - 33950) * p25
            + (income - 68525) * p28
        )
    elif income <= 186475:
        tax = (
            8350 * p10
            + (33950 - 8350) * p15
            + (68525 - 33950) * p25
            + (104425 - 68525) * p28
            + (income - 104425) * p33
        )
    else:
        tax = (
            8350 * p10
            + (33950 - 8350) * p15
            + (68525 - 33950) * p25
            + (104425 - 68525) * p28
            + (186475 - 104425) * p33
            + (income - 186475) * p35
        )

    print("Tax:", tax)


def head_of_house(income):
    p10, p15, p25, p28, p33, p35 = 0.10, 0.15, 0.25, 0.28, 0.33, 0.35

    if income <= 11950:
        tax = income * p10
    elif income <= 45500:
        tax = 11950 * p10 + (income - 11950) * p15
    elif income <= 117450:
        tax = (
            11950 * p10
            + (45500 - 11950) * p15
            + (income - 45500) * p25
        )
    elif income <= 190200:
        tax = (
            11950 * p10
            + (45500 - 11950) * p15
            + (117450 - 45500) * p25
            + (income - 117450) * p28
        )
    elif income <= 372950:
        tax = (
            11950 * p10
            + (45500 - 11950) * p15
            + (117450 - 45500) * p25
            + (190200 - 117450) * p28
            + (income - 190200) * p33
        )
    else:
        tax = (
            11950 * p10
            + (45500 - 11950) * p15
            + (117450 - 45500) * p25
            + (190200 - 117450) * p28
            + (372950 - 190200) * p33
            + (income - 372950) * p35
        )

    print("Tax:", tax)


# ===== MAIN PROGRAM =====
print("Income Tax")
print("Filing statuses")
print("[0 for single filers, 1 for married filing jointly or qualified widow(er),")
print(" 2 for married filing separately, and 3 for head of household]")

status = int(input("Enter filing status: "))
income = float(input("Enter taxable income: "))

if status == 0:
    single_filers(income)
elif status == 1:
    married_filing_jointly(income)
elif status == 2:
    married_filing_separately(income)
elif status == 3:
    head_of_house(income)
else:
    print("Invalid input")
