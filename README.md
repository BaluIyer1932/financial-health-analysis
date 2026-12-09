# Financial Health Analysis of Indian IT Companies
    #### Video Demo:  <https://youtu.be/yAJ93MkfZeY>
    #### Description:
    This project is a Python-based program designed to analyse the financial health of listed Indian IT companies. It fetches financial data using company ticker symbols and evaluates their performance by comparing key financial ratios against predefined industry averages.

    The program focuses on three major areas of financial performance: Profitability, Liquidity and Solvency. It uses these categories to assess how well a company is performing relative to the selected industry benchmarks.

    Functions -

    1. get_value(tck)

    This function takes a company's Yahoo Finance ticker symbol as input and retrieves its financial information using the yfinance library. It extracts seven financial ratios:

    Profitability: Return on Equity (ROE), Return on Assets (ROA), Profit Margin and Operating Margin.

    Liquidity: Current Ratio and Quick Ratio.

    Solvency: Debt-to-Equity Ratio.

    The retrieved ratios are organised into a nested dictionary based on their respective categories and returned for further analysis.

    2. compare_scores(financial_ratios)

    This function compares the company's financial ratios with predefined industry averages. It calculates the ratio of each company's metric to its corresponding industry benchmark and assigns a score based on relative performance.

    For profitability and liquidity ratios, a higher value generally receives a better score. For the Debt-to-Equity Ratio, the scoring is reversed because a lower debt-to-equity ratio is considered more favourable in this simplified model.

    The scoring system is:

    3: Performance is at least 10% better than the benchmark.

    2: Performance is within 10% of the benchmark.

    1: Performance is more than 10% below the benchmark.

    Ratios with unavailable values are excluded from the scoring process.

    3. accumulate_scores(individual_score)

    This function calculates the average score for each financial category by adding the individual ratio scores and dividing the total by the number of available ratios in that category. This gives separate scores for Profitability, Liquidity and Solvency.

    4. overall_score(category_averages)

    This function calculates the company's overall financial health score by taking the average of the available category scores. Each category is given equal weight, ensuring that the overall assessment considers all three aspects of financial performance.

    If no category has an available score, the function returns None.

    5. convert_to_text(score)

    This function converts the final numerical score into an understandable financial health assessment:

    Strong Financial Health: Score of 2.5 or above.

    Moderate Financial Health: Score between 1.75 and 2.5.

    Bad Financial Health: Score greater than 0 but below 1.75.

    Try Different Company: If no usable overall score is available.

    Program Execution

    The main() function brings all the above functions together and executes them in sequence. The user is prompted to enter a company's ticker symbol, after which the program retrieves its financial ratios, compares them against industry benchmarks, calculates individual category scores and generates the final financial health assessment.

    The project uses Python, the yfinance library for retrieving financial information and dictionaries to organise and process the data.

    The objective of this project is to provide a simple way to evaluate and compare the financial health of listed Indian IT companies using key financial indicators.
