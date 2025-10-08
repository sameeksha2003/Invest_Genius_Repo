def get_response(message: str) -> str:
    message = message.lower().strip()

    if any(word in message for word in ["hello", "hi", "hey"]):
        return "Hello! I'm FinGenie, your smart assistant 😊 How can I help you today?"

    elif "etf" in message:
        return "An ETF (Exchange Traded Fund) is an investment fund traded on stock exchanges, tracking an index, sector, or asset."

    elif "mutual fund" in message:
        return "A Mutual Fund pools money from many investors to invest in stocks, bonds, or other assets, managed by professionals."

    elif "bond" in message:
        return "A bond is a fixed-income instrument representing a loan from an investor to a borrower like a government or corporation."

    elif "stock" in message or "share" in message:
        return "Stocks are shares of ownership in a company, giving shareholders a claim on part of the company’s assets and profits."

    elif "dividend" in message:
        return "A dividend is a portion of a company’s profits paid to shareholders, typically in cash or additional stock."

    elif "index fund" in message:
        return "An Index Fund is a type of mutual fund or ETF that aims to replicate the performance of a specific index like the S&P 500."

    elif "sip" in message:
        return "SIP (Systematic Investment Plan) allows you to invest a fixed amount regularly in mutual funds. It's a disciplined way to invest."

    elif "inflation" in message:
        return "Inflation is the rate at which prices increase over time, reducing purchasing power."

    elif "credit score" in message:
        return "A credit score is a number that reflects your creditworthiness. Higher scores make it easier to get loans and better interest rates."

    elif "budget" in message or "expense" in message:
        return "Budgeting is the process of planning your income and expenses. It helps you manage money better and save effectively."

    elif "return" in message or "returns" in message:
        if "good" in message:
            return (
                "A 'good' return depends on the type of investment and your risk tolerance:\n"
                "- Savings Account: ~3–4% annually\n"
                "- Mutual Funds: ~8–12% historically\n"
                "- Stock Market: ~10–15% average annual over the long term\n"
                "- High returns usually come with higher risk."
            )
        else:
            return "Returns refer to the gain or loss made on an investment over a period of time, usually expressed as a percentage."

    elif "is" in message and ("a good return" in message or "good return ratio" in message):
        import re
        numbers = re.findall(r"\d+\.\d+", message)
        if numbers:
            value = float(numbers[0])
            if value < 0:
                return f"{value} indicates a loss. That's generally not good unless it's a short-term dip in a long-term plan."
            elif value < 0.05:
                return f"{value} or {value*100:.2f}% is quite low — may not beat inflation."
            elif value < 0.15:
                return f"{value} or {value*100:.2f}% is modest. It can be decent for low-risk investments."
            else:
                return f"{value} or {value*100:.2f}% is a strong return, especially if consistent."
        else:
            return "A good return depends on the context — for example, 7–10% annually is often considered solid in the stock market."

    elif "sharpe ratio" in message or "sharpe" in message:
        import re
        numbers = re.findall(r"\d+\.\d+", message)
        if numbers:
            value = float(numbers[0])
            if value < 1:
                return f"A Sharpe ratio of {value:.2f} is considered sub-optimal."
            elif value < 2:
                return f"A Sharpe ratio of {value:.2f} is acceptable and shows a decent risk-adjusted return."
            elif value < 3:
                return f"A Sharpe ratio of {value:.2f} is very good — your portfolio is well-compensated for the risk."
            else:
                return f"A Sharpe ratio of {value:.2f} is excellent! 📈"
        else:
            return (
                "The Sharpe Ratio measures the return of an investment compared to its risk. "
                "Higher values indicate better risk-adjusted performance."
            )


    elif "asset" in message:
        return "An asset is anything valuable owned by an individual or company — like cash, real estate, or stocks."

    elif "liability" in message:
        return "Liabilities are financial obligations or debts — like loans, credit card debt, or mortgages."

    elif "net worth" in message:
        return "Net worth is your total assets minus your total liabilities. It shows your financial health."

    elif "capital gain" in message:
        return "A capital gain is the profit made from selling an asset at a higher price than you paid for it."

    elif "risk" in message:
        return "Risk refers to the possibility of losing some or all of your investment. Higher risk can mean higher potential return — or loss."

    elif "diversification" in message:
        return "Diversification means spreading your investments across different assets to reduce risk."

    elif "liquidity" in message:
        return "Liquidity is how quickly an asset can be converted to cash without losing value. Cash is the most liquid asset."

    elif "expense ratio" in message:
        return "An expense ratio is the annual fee that funds or ETFs charge their shareholders. Lower is generally better."

    elif "nav" in message:
        return "NAV (Net Asset Value) is the per-unit price of a mutual fund or ETF. It’s calculated daily."

    elif "reits" in message or "reit" in message:
        return "A REIT (Real Estate Investment Trust) is a company that owns or finances income-generating real estate. You can invest in it like a stock."

    elif "p/e ratio" in message or "pe ratio" in message:
        return "The P/E (Price-to-Earnings) ratio shows how much investors are willing to pay per dollar of earnings. It's used to value stocks."

    elif "portfolio" in message:
        return "You can optimize your investments with our portfolio-optimizer tool for better returns 💼."

    elif "sentiment" in message:
        return "Try our sentiment analysis tool to see how news might be affecting markets 📊."

    elif any(word in message for word in ["bye", "goodbye", "see you"]):
        return "Goodbye! 👋 Stay financially wise with FinGenie."

    else:
        return "I'm still learning! 🤖 Try asking about ETFs, SIPs, bonds, or other finance terms. I'm here to help!"
