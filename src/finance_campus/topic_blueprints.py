"""Curated topic blueprints across the full Finance Campus education strategy.

Each entry supplies an original learning brief and an authoritative source to check
for reachability and topical relevance. This check is not claim-level fact-checking.
"""
from __future__ import annotations

from typing import Any

TOPIC_BLUEPRINTS: list[dict[str, Any]] = [
    {
        "slug": "build-a-realistic-monthly-budget",
        "title": "How to build a budget that works with your real income",
        "category": "Budgeting and Money Management",
        "source": "cfpb_toolkit",
        "keywords": [
            "budget",
            "spending"
        ],
        "geo": [
            "global",
            "Uganda",
            "East Africa"
        ],
        "problem": "Money arrives and is spent across many needs, but without a clear plan it can be difficult to know what is affordable.",
        "stakes": "Unplanned spending can leave essential bills, savings goals and irregular expenses competing for the same money.",
        "explanation": "A budget is a plan for assigning income to needs, obligations, goals and flexible spending. It should reflect actual income and expenses, not an ideal month.",
        "action": "List your expected income and essential costs, then assign realistic amounts to savings, debt payments and flexible spending."
    },
    {
        "slug": "track-where-your-money-goes",
        "title": "A simple way to find out where your money goes",
        "category": "Budgeting and Money Management",
        "source": "cfpb_toolkit",
        "keywords": [
            "spending",
            "expenses"
        ],
        "geo": [
            "global",
            "Uganda",
            "East Africa"
        ],
        "problem": "Small daily purchases and irregular costs can be easy to forget.",
        "stakes": "Without a clear record, a person may underestimate spending and struggle to plan for important bills.",
        "explanation": "Tracking expenses reveals patterns and makes a budget more realistic. The goal is understanding, not judging every purchase.",
        "action": "Record every expense for seven days, group similar purchases and identify one change that would help your priorities."
    },
    {
        "slug": "emergency-fund-first-steps",
        "title": "How to start an emergency fund when money is tight",
        "category": "Saving and Emergency Funds",
        "source": "cfpb_emergency",
        "keywords": [
            "emergency",
            "fund"
        ],
        "geo": [
            "global",
            "Uganda",
            "East Africa"
        ],
        "problem": "An unexpected repair, medical cost or interruption in income can disrupt a household budget.",
        "stakes": "Without a reserve, an urgent expense may force someone to borrow or miss another essential payment.",
        "explanation": "An emergency fund is money reserved for necessary, unplanned costs. The right starting amount depends on income, obligations and circumstances.",
        "action": "Choose a small amount you can set aside without endangering essentials and build the habit consistently."
    },
    {
        "slug": "save-with-irregular-income",
        "title": "How to save when your income changes from month to month",
        "category": "Saving and Emergency Funds",
        "source": "bou_literacy",
        "keywords": [
            "saving",
            "income"
        ],
        "geo": [
            "Uganda",
            "East Africa",
            "global"
        ],
        "problem": "Casual workers, traders and self-employed people may receive different amounts at different times.",
        "stakes": "A fixed monthly saving target may become unrealistic and can compete with food, rent or business costs during low-income periods.",
        "explanation": "A flexible savings rule can link contributions to actual income while protecting essential spending and working capital.",
        "action": "Set a modest percentage or tiered contribution for higher-income periods, and review it whenever income or essential costs change."
    },
    {
        "slug": "understand-simple-and-compound-interest",
        "title": "Simple interest vs compound interest: what is the difference?",
        "category": "Compound Interest",
        "source": "sec_investor",
        "keywords": [
            "interest",
            "investing"
        ],
        "geo": [
            "global"
        ],
        "problem": "Interest rates can look similar even when the way interest is calculated produces different outcomes.",
        "stakes": "Misunderstanding how interest works can lead to poor comparisons between savings products, loans and investments.",
        "explanation": "Simple interest is calculated on the original principal, while compound interest includes previously added interest in later calculations. Fees, rates and time also matter.",
        "action": "Compare the rate, compounding frequency, fees and time period before evaluating a savings or borrowing product."
    },
    {
        "slug": "understand-the-total-cost-of-a-loan",
        "title": "The loan amount is not the full cost of borrowing",
        "category": "Debt and Loans",
        "source": "bou_literacy",
        "keywords": [
            "loan",
            "credit"
        ],
        "geo": [
            "Uganda",
            "East Africa"
        ],
        "problem": "A borrower may focus on the cash received or the size of each instalment without checking the full repayment obligation.",
        "stakes": "Fees, interest, penalties and repayment timing can make the total cost higher than expected.",
        "explanation": "The cost of borrowing includes interest and applicable fees, not just the principal. The repayment schedule and consequences of missed payments also matter.",
        "action": "Before signing, request the full repayment schedule, total amount payable, all fees and the consequences of late payment."
    },
    {
        "slug": "compare-debt-repayment-options",
        "title": "How to compare different ways of repaying debt",
        "category": "Debt and Loans",
        "source": "cfpb_toolkit",
        "keywords": [
            "debt",
            "credit"
        ],
        "geo": [
            "global"
        ],
        "problem": "When several debts are due, it can be difficult to decide which one to address first.",
        "stakes": "Missing payments or ignoring high-cost obligations may increase charges and financial pressure.",
        "explanation": "A repayment plan should account for minimum payments, interest rates, fees, urgency and the borrower's essential living costs.",
        "action": "List every debt, its balance, rate, fees and due date, keep required payments current where possible, and compare a realistic repayment strategy."
    },
    {
        "slug": "understand-bank-account-fees",
        "title": "Bank account fees: what to check before opening an account",
        "category": "Banking and Financial Services",
        "source": "fdic_money_smart",
        "keywords": [
            "bank",
            "account"
        ],
        "geo": [
            "global",
            "Uganda",
            "East Africa"
        ],
        "problem": "People may choose an account based only on convenience or the name of the bank.",
        "stakes": "Maintenance charges, withdrawal fees, minimum balances and other conditions can affect the value of an account.",
        "explanation": "Account features and fees differ. The right comparison includes access, safety, service availability and all applicable charges.",
        "action": "Ask for the current fee schedule and compare account conditions before opening or switching an account."
    },
    {
        "slug": "mobile-money-safety-basics",
        "title": "Simple checks that help protect your mobile money",
        "category": "Banking and Financial Services",
        "source": "bou_literacy",
        "keywords": [
            "mobile",
            "money"
        ],
        "geo": [
            "Uganda",
            "East Africa"
        ],
        "problem": "Mobile money makes transactions convenient, but users may receive suspicious calls, messages or requests for confidential codes.",
        "stakes": "Sharing a PIN or approving an unfamiliar transaction can expose money to fraud.",
        "explanation": "Legitimate security practices include keeping PINs private, checking transaction details and contacting the provider through verified channels.",
        "action": "Never share your PIN or one-time code, pause before approving unexpected requests and report suspicious activity through official provider channels."
    },
    {
        "slug": "bank-deposits-and-protection",
        "title": "What deposit protection means for bank customers",
        "category": "Banking and Financial Services",
        "source": "fdic_money_smart",
        "keywords": [
            "deposit",
            "bank"
        ],
        "geo": [
            "global"
        ],
        "problem": "Customers may assume every financial product has the same protection if a financial institution fails.",
        "stakes": "Confusing bank deposits with investments or other products can create a false sense of security.",
        "explanation": "Deposit protection schemes apply under specific rules, limits and eligible institution/product conditions that vary by country.",
        "action": "Check the deposit protection rules in your country and confirm that the institution and account type are covered."
    },
    {
        "slug": "investment-risk-and-diversification",
        "title": "Why spreading investment risk matters",
        "category": "Investing Fundamentals",
        "source": "sec_investor",
        "keywords": [
            "risk",
            "diversification"
        ],
        "geo": [
            "global"
        ],
        "problem": "An investor may concentrate savings in one company, sector or type of asset because it feels familiar or has recently performed well.",
        "stakes": "If that investment performs poorly, a large share of the portfolio may be affected.",
        "explanation": "Diversification spreads exposure across different investments, but it cannot eliminate market risk or guarantee a profit.",
        "action": "Learn what each investment holds, how risks overlap and whether your portfolio is overly dependent on one asset or sector."
    },
    {
        "slug": "what-is-a-share-or-stock",
        "title": "What buying a share of a company actually means",
        "category": "Stocks, Bonds and ETFs",
        "source": "sec_investor",
        "keywords": [
            "stocks",
            "company"
        ],
        "geo": [
            "global"
        ],
        "problem": "A stock price can appear as just a changing number on a screen.",
        "stakes": "Buying without understanding ownership, business performance and risk can lead to unrealistic expectations.",
        "explanation": "A share generally represents an ownership interest in a company, with value and risks linked to the business and market conditions.",
        "action": "Before considering a stock, learn how the company earns money, what could harm its business and what rights shareholders have."
    },
    {
        "slug": "bonds-are-not-the-same-as-savings",
        "title": "How bonds work and why their prices can change",
        "category": "Stocks, Bonds and ETFs",
        "source": "sec_investor",
        "keywords": [
            "bonds",
            "interest"
        ],
        "geo": [
            "global"
        ],
        "problem": "Bonds are sometimes described as simple or risk-free alternatives to shares.",
        "stakes": "Ignoring interest-rate, credit and inflation risks can lead to unexpected losses or lower purchasing power.",
        "explanation": "A bond is a debt investment with terms set by its issuer. Its market price can change, and the issuer may fail to make promised payments.",
        "action": "Check the issuer, maturity, yield, credit risk, fees and how the bond fits your overall financial situation."
    },
    {
        "slug": "exchange-traded-funds-basics",
        "title": "What an ETF is and what it can contain",
        "category": "Stocks, Bonds and ETFs",
        "source": "sec_investor",
        "keywords": [
            "fund",
            "investment"
        ],
        "geo": [
            "global"
        ],
        "problem": "Investment products can have unfamiliar names that make them difficult to compare.",
        "stakes": "Buying a fund without understanding its holdings, costs and risks can create exposure the investor did not intend.",
        "explanation": "An exchange-traded fund pools assets and trades on an exchange. ETFs can hold different types of investments and are not automatically diversified or low risk.",
        "action": "Read the fund's official information, holdings, fees, strategy and risks before making any decision."
    },
    {
        "slug": "inflation-and-purchasing-power",
        "title": "Why the same amount of money can buy less over time",
        "category": "Inflation and Purchasing Power",
        "source": "bou_literacy",
        "keywords": [
            "inflation",
            "prices"
        ],
        "geo": [
            "global",
            "Uganda",
            "East Africa"
        ],
        "problem": "A household may notice that familiar groceries, transport or services cost more than they used to.",
        "stakes": "If prices rise faster than income or savings returns, the same amount of money may cover fewer needs.",
        "explanation": "Inflation is a general increase in prices over time. Its effect differs across households because spending patterns and income changes differ.",
        "action": "Review your main expenses periodically and update your budget using current local prices rather than old assumptions."
    },
    {
        "slug": "insurance-what-it-does-and-does-not-do",
        "title": "What insurance protects you against—and what it does not",
        "category": "Insurance",
        "source": "bou_literacy",
        "keywords": [
            "insurance",
            "risk"
        ],
        "geo": [
            "global",
            "Uganda",
            "East Africa"
        ],
        "problem": "People may buy insurance without fully understanding what events or costs are covered.",
        "stakes": "Exclusions, limits, waiting periods and deductibles can leave important gaps when a claim is made.",
        "explanation": "Insurance transfers specified financial risks under a contract. The policy wording determines the cover, exclusions, limits and claim conditions.",
        "action": "Read the policy schedule and exclusions, ask questions about unclear terms and verify that the insurer is authorised in your country."
    },
    {
        "slug": "spot-and-avoid-financial-scams",
        "title": "Warning signs that a money-making offer may be a scam",
        "category": "Financial Scams and Fraud",
        "source": "sec_behavior",
        "keywords": [
            "investor",
            "fraud"
        ],
        "geo": [
            "global"
        ],
        "problem": "Fraudsters may use urgency, social proof or promises of unusually high returns to pressure people into sending money.",
        "stakes": "A rushed decision can lead to loss of savings, identity details or access to financial accounts.",
        "explanation": "Unrealistic guarantees, pressure to act immediately and unclear business models are warning signs that deserve independent checks.",
        "action": "Pause, verify the firm and offer with the relevant regulator, and never send money because someone is pressuring you."
    },
    {
        "slug": "business-cash-flow-basics",
        "title": "Why a profitable small business can still run out of cash",
        "category": "Entrepreneurship and Cash Flow",
        "source": "fdic_money_smart",
        "keywords": [
            "business",
            "cash"
        ],
        "geo": [
            "global",
            "Uganda",
            "East Africa"
        ],
        "problem": "A business can record sales but still struggle to pay suppliers, rent or wages when cash arrives later than bills are due.",
        "stakes": "Poor timing between money coming in and going out can interrupt operations even when the business appears busy.",
        "explanation": "Cash flow tracks the timing of cash receipts and payments. Profit and cash available today are not the same thing.",
        "action": "Record expected receipts and payment dates, then prepare a simple weekly cash-flow forecast."
    },
    {
        "slug": "separate-business-and-personal-money",
        "title": "Why small-business owners should separate business and personal money",
        "category": "Entrepreneurship and Cash Flow",
        "source": "fdic_money_smart",
        "keywords": [
            "business",
            "money"
        ],
        "geo": [
            "global",
            "Uganda",
            "East Africa"
        ],
        "problem": "An owner may use the same cash for household spending, stock purchases and business bills.",
        "stakes": "Mixing funds makes it harder to measure performance, plan for tax obligations and know how much the business can safely spend.",
        "explanation": "Separate records and accounts improve visibility over business income, costs and owner withdrawals.",
        "action": "Keep distinct records for business transactions and household spending, even if you begin with a simple ledger."
    },
    {
        "slug": "set-a-financial-goal-you-can-measure",
        "title": "How to turn a money goal into a practical plan",
        "category": "Financial Literacy",
        "source": "cfpb_wellbeing",
        "keywords": [
            "goals",
            "financial"
        ],
        "geo": [
            "global",
            "Uganda",
            "East Africa"
        ],
        "problem": "A goal such as saving more or reducing debt can feel too broad to act on.",
        "stakes": "Without a clear amount, timeframe and next step, it is difficult to track progress or adjust the plan.",
        "explanation": "A useful financial goal is specific, realistic and linked to a time period and a clear action.",
        "action": "Write down what you want to achieve, the amount involved, a realistic date and the next small step."
    },
    {
        "slug": "plan-for-irregular-expenses",
        "title": "How to prepare for expenses that do not arrive every month",
        "category": "Budgeting and Money Management",
        "source": "cfpb_toolkit",
        "keywords": [
            "expenses",
            "budget"
        ],
        "geo": [
            "global",
            "Uganda",
            "East Africa"
        ],
        "problem": "School costs, annual fees, repairs and seasonal expenses may not appear in a normal monthly budget.",
        "stakes": "When these costs arrive, a household may have to borrow or sacrifice another priority.",
        "explanation": "Setting aside small amounts for predictable non-monthly expenses spreads their impact over time.",
        "action": "List the irregular costs you expect during the year, estimate their timing and divide each amount into manageable contributions."
    },
    {
        "slug": "retirement-saving-starts-with-understanding",
        "title": "What retirement planning is really preparing you for",
        "category": "Retirement Planning",
        "source": "bou_literacy",
        "keywords": [
            "retirement",
            "saving"
        ],
        "geo": [
            "global",
            "Uganda",
            "East Africa"
        ],
        "problem": "Retirement can feel distant, so people may postpone learning about pensions and long-term savings.",
        "stakes": "Waiting without understanding available schemes, contributions or eligibility can limit future choices.",
        "explanation": "Retirement planning considers future living costs, income sources, inflation, contribution rules and the time available to prepare.",
        "action": "Find out which pension or retirement arrangements apply in your country and review their contribution rules and benefits."
    },
    {
        "slug": "read-your-payslip",
        "title": "How to understand the important parts of your payslip",
        "category": "Banking and Financial Services",
        "source": "bou_literacy",
        "keywords": [
            "income",
            "financial"
        ],
        "geo": [
            "Uganda",
            "East Africa"
        ],
        "problem": "Employees may focus on the amount received without checking how gross pay becomes take-home pay.",
        "stakes": "Unnoticed deductions or misunderstandings can make budgeting difficult and delay the correction of payroll errors.",
        "explanation": "A payslip typically shows earnings, deductions and net pay, though the exact fields and legal deductions vary by country and employer.",
        "action": "Compare your payslip with your employment terms, understand each deduction and ask payroll about anything unclear."
    },
    {
        "slug": "protect-your-money-from-account-takeover",
        "title": "How to protect your financial accounts from account takeover",
        "category": "Financial Scams and Fraud",
        "source": "fdic_money_smart",
        "keywords": [
            "account",
            "security"
        ],
        "geo": [
            "global"
        ],
        "problem": "Weak passwords, shared codes and suspicious links can give criminals access to financial accounts.",
        "stakes": "An account takeover can lead to unauthorised transfers, identity misuse and time-consuming recovery.",
        "explanation": "Strong unique passwords, multi-factor authentication and careful verification reduce common account-security risks.",
        "action": "Use unique passwords, enable available multi-factor protection and contact your provider using a verified channel if you notice unusual activity."
    }
]
