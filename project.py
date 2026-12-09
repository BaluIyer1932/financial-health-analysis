import yfinance as yf

categories = {
    "Profitability": {
        "Return on Equity": "returnOnEquity",
        "Return on Assets": "returnOnAssets",
        "Profit Margin": "profitMargins",
        "Operating Margin": "operatingMargins",
    },
    "Liquidity": {"Current Ratio": "currentRatio", "Quick Ratio": "quickRatio"},
    "Solvency": {"Debt to Equity": "debtToEquity"},
}

def get_value(tck):
    company = yf.Ticker(tck)
    data = company.info

    financial_ratios = {}
    for category, ratio_type in categories.items():
        financial_ratios[category] = {}
        for ratio_name, ratio_code in ratio_type.items():
            financial_ratios[category][ratio_name] = data.get(ratio_code)
    return financial_ratios

industry_average = {
    "Profitability": {
        "Return on Equity": 0.25,
        "Return on Assets": 0.15,
        "Profit Margin": 0.20,
        "Operating Margin": 0.22,
    },
    "Liquidity": {
        "Current Ratio": 2.00,
        "Quick Ratio": 1.80,
    },
    "Solvency": {"Debt to Equity": 20.00},
}

def compare_scores(financial_ratios):
    compared_score ={}
    for category, ratio in financial_ratios.items():
        compared_score[category] = {}
        for ratio_name in ratio:
            if ratio_name != "Debt to Equity":
                if financial_ratios[category][ratio_name] is not None:
                    if (financial_ratios[category][ratio_name]/ industry_average[category][ratio_name]) >= 1.1:
                        compared_score[category][ratio_name] = 3
                    elif 0.9 <= (financial_ratios[category][ratio_name]/ industry_average[category][ratio_name]) < 1.1:
                        compared_score[category][ratio_name] = 2
                    else:
                        compared_score[category][ratio_name] = 1
            else:
                if financial_ratios[category][ratio_name] is not None:
                    if (financial_ratios[category][ratio_name]/ industry_average[category][ratio_name]) >= 1.1:
                        compared_score[category][ratio_name] = 1
                    elif 0.9 <= (financial_ratios[category][ratio_name]/ industry_average[category][ratio_name]) < 1.1:
                        compared_score[category][ratio_name] = 2
                    else:
                        compared_score[category][ratio_name] = 3
    return compared_score

def accumulate_scores(individual_score):
    accumulated_score ={}
    for category, ratio in individual_score.items():
        if ratio:
            accumulated_score[category] = 0
            for ratio_name in ratio:
                accumulated_score[category] += ratio[ratio_name]
            accumulated_score[category] /= len(individual_score[category])
    return accumulated_score


def overall_score(category_averages):
    final_score = 0
    counter = 0
    for category in category_averages:
        final_score += category_averages[category]
        counter += 1
    if counter != 0:
        final_score = final_score/counter
        return final_score
    return None

def convert_to_text(score):
    if score is not None:
        if score >= 2.5:
            return "The company has a Strong Financial Health"
        elif 2.5 > score >= 1.75:
            return "The company has a Moderate Financial Health"
        elif 0 < score:
            return "The company has a Bad Financial Health"
    return "Try Different Company"



def main():
    print(convert_to_text(overall_score(accumulate_scores(compare_scores(get_value(input("Ticker: ")))))))

if __name__ == "__main__":
    main()
