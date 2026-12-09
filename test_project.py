
import project

def test_compare_scores():
    financial_ratios = {
        "Profitability": {
            "Return on Equity": 0.30,
            "Return on Assets": 0.15,
            "Profit Margin": 0.10,
            "Operating Margin": 0.22
        },
        "Liquidity": {
            "Current Ratio": 2.20,
            "Quick Ratio": 1.80
        },
        "Solvency": {
            "Debt to Equity": 10.00
        }
    }

    result = project.compare_scores(financial_ratios)

    assert result["Profitability"]["Return on Equity"] == 3
    assert result["Profitability"]["Return on Assets"] == 2
    assert result["Profitability"]["Profit Margin"] == 1
    assert result["Solvency"]["Debt to Equity"] == 3


def test_accumulate_scores():
    individual_scores = {
        "Profitability": {
            "Return on Equity": 3,
            "Return on Assets": 2,
            "Profit Margin": 1
        },
        "Liquidity": {
            "Current Ratio": 3,
            "Quick Ratio": 2
        }
    }

    result = project.accumulate_scores(individual_scores)

    assert result["Profitability"] == 2
    assert result["Liquidity"] == 2.5


def test_overall_score():
    category_averages = {
        "Profitability": 2,
        "Liquidity": 2.5,
        "Solvency": 3
    }

    result = project.overall_score(category_averages)

    assert result == 2.5


def test_convert_to_text():
    assert project.convert_to_text(2.8) == "The company has a Strong Financial Health"
    assert project.convert_to_text(2.0) == "The company has a Moderate Financial Health"
    assert project.convert_to_text(1.0) == "The company has a Bad Financial Health"
    assert project.convert_to_text(None) == "Try Different Company"
