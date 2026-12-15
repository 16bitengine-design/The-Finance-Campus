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
    },
    {
        "slug": "emergency-fund-size-is-personal",
        "title": "How much should you keep in an emergency fund?",
        "category": "Saving and Emergency Funds",
        "source": "cfpb_emergency",
        "keywords": [
            "emergency",
            "fund"
        ],
        "geo": [
            "global"
        ],
        "problem": "People often hear a fixed emergency-fund target without considering their own income and responsibilities.",
        "stakes": "A target that is too ambitious may compete with essentials, while too little preparation can leave a household exposed.",
        "explanation": "An appropriate reserve depends on income stability, essential costs, dependants, available support and likely risks.",
        "action": "Estimate essential monthly costs and choose a first milestone that is realistic for your circumstances."
    },
    {
        "slug": "keep-savings-separate-from-spending",
        "title": "Why keeping savings separate can make a plan easier to follow",
        "category": "Saving and Emergency Funds",
        "source": "fdic_money_smart",
        "keywords": [
            "savings",
            "account"
        ],
        "geo": [
            "global"
        ],
        "problem": "Money kept in the same place as everyday spending can be easy to use for unplanned purchases.",
        "stakes": "Repeatedly using savings for routine spending can make it harder to prepare for larger or less frequent costs.",
        "explanation": "Separating money by purpose can improve visibility and make it easier to track progress toward a goal.",
        "action": "Choose a safe, suitable place for a specific savings goal and keep a simple record of deposits and withdrawals."
    },
    {
        "slug": "compare-savings-account-conditions",
        "title": "What to compare before choosing a savings account",
        "category": "Banking and Financial Services",
        "source": "fdic_money_smart",
        "keywords": [
            "savings",
            "account"
        ],
        "geo": [
            "global"
        ],
        "problem": "Savings accounts can differ in access, interest, fees and minimum-balance conditions.",
        "stakes": "A product that looks attractive at first may be less suitable once its charges and restrictions are considered.",
        "explanation": "Account comparisons should include interest, fees, access, provider safety and any conditions attached to the product.",
        "action": "Request the current terms and fee schedule, then compare the account with your savings goal and access needs."
    },
    {
        "slug": "understand-bank-transfer-costs",
        "title": "How to check the real cost of sending and receiving money",
        "category": "Banking and Financial Services",
        "source": "bou_literacy",
        "keywords": [
            "money",
            "fees"
        ],
        "geo": [
            "Uganda",
            "East Africa"
        ],
        "problem": "Transfers may involve charges that are not obvious when a customer focuses only on the amount sent.",
        "stakes": "Frequent small fees can add up, and exchange-rate margins or receiving charges may change the amount delivered.",
        "explanation": "The total cost of a transfer includes all sender and recipient charges and any currency conversion cost.",
        "action": "Check the total amount deducted and received, compare providers and confirm the fee before authorising a transfer."
    },
    {
        "slug": "read-a-loan-repayment-schedule",
        "title": "How to read a loan repayment schedule",
        "category": "Debt and Loans",
        "source": "bou_literacy",
        "keywords": [
            "loan",
            "repayment"
        ],
        "geo": [
            "Uganda",
            "East Africa"
        ],
        "problem": "A borrower may know the monthly instalment but not how the balance changes over time.",
        "stakes": "Missing the timing or amount of payments can lead to late charges and make it harder to plan household cash flow.",
        "explanation": "A repayment schedule shows due dates, instalments and how payments are applied under the loan terms.",
        "action": "Ask the lender for the full schedule and mark every due date before accepting the loan."
    },
    {
        "slug": "avoid-borrowing-to-cover-routine-shortfalls",
        "title": "When borrowing repeatedly to cover everyday costs becomes a warning sign",
        "category": "Debt and Loans",
        "source": "cfpb_toolkit",
        "keywords": [
            "debt",
            "spending"
        ],
        "geo": [
            "global"
        ],
        "problem": "A household may use short-term borrowing when regular income does not cover recurring expenses.",
        "stakes": "Repeated borrowing can add repayment costs without fixing the gap between income and essential spending.",
        "explanation": "A recurring shortfall needs a full review of income, essential expenses, obligations and available support.",
        "action": "List the regular shortfall and all repayment costs, then seek qualified or regulated support before taking another loan."
    },
    {
        "slug": "compare-flat-and-reducing-interest",
        "title": "Why the way loan interest is calculated matters",
        "category": "Debt and Loans",
        "source": "bou_literacy",
        "keywords": [
            "loan",
            "interest"
        ],
        "geo": [
            "Uganda",
            "East Africa"
        ],
        "problem": "Loan offers may quote rates using different calculation methods, making direct comparisons difficult.",
        "stakes": "A lower-looking rate may not mean a lower total repayment once fees and the calculation method are included.",
        "explanation": "Borrowers should compare the effective cost, total amount payable and repayment schedule rather than one headline rate.",
        "action": "Ask each lender to show the total repayment amount and all charges using the same loan amount and term."
    },
    {
        "slug": "understand-credit-and-borrowing-history",
        "title": "Why your borrowing history can matter when applying for credit",
        "category": "Debt and Loans",
        "source": "cfpb_toolkit",
        "keywords": [
            "credit",
            "loan"
        ],
        "geo": [
            "global"
        ],
        "problem": "People may not know what information lenders consider when assessing a credit application.",
        "stakes": "Errors or missed payments in a credit record can affect access to some forms of borrowing, depending on local rules.",
        "explanation": "Credit reporting systems collect information under country-specific rules; consumers should understand their rights to access and dispute records.",
        "action": "Check the credit-reporting rules in your country and use authorised channels to review or correct information."
    },
    {
        "slug": "compare-fixed-and-variable-rates",
        "title": "Fixed and variable interest rates: what borrowers should understand",
        "category": "Debt and Loans",
        "source": "cfpb_toolkit",
        "keywords": [
            "interest",
            "loan"
        ],
        "geo": [
            "global"
        ],
        "problem": "A borrower may compare only the starting payment when choosing between interest-rate structures.",
        "stakes": "A variable rate may change over time, which can increase future payments and strain a budget.",
        "explanation": "Fixed and variable rates behave differently; the contract explains when and how a rate can change.",
        "action": "Read the rate-change terms and test whether your budget could handle a higher payment."
    },
    {
        "slug": "what-is-an-investment-time-horizon",
        "title": "Why the time you can leave money invested matters",
        "category": "Investing Fundamentals",
        "source": "sec_investor",
        "keywords": [
            "investing",
            "risk"
        ],
        "geo": [
            "global"
        ],
        "problem": "People may choose an investment without considering when they will need the money.",
        "stakes": "An investment that can fluctuate may be unsuitable for money needed soon, especially if a loss forces a sale.",
        "explanation": "Time horizon affects the ability to tolerate volatility and recover from market declines, but it does not remove risk.",
        "action": "Identify when you may need the money before comparing investment types and their risks."
    },
    {
        "slug": "risk-and-return-are-connected",
        "title": "Why higher potential returns usually come with higher risk",
        "category": "Investing Fundamentals",
        "source": "sec_investor",
        "keywords": [
            "risk",
            "investment"
        ],
        "geo": [
            "global"
        ],
        "problem": "An offer may emphasise potential gains while giving little attention to what could go wrong.",
        "stakes": "Focusing only on possible returns can lead people to underestimate losses, volatility or the chance of fraud.",
        "explanation": "Investment risk includes the possibility of losing money or receiving less than expected; higher potential return is not guaranteed.",
        "action": "Ask what could cause a loss, how much you could lose and whether the risk is understandable before proceeding."
    },
    {
        "slug": "investment-fees-reduce-returns",
        "title": "How investment fees affect the money you keep",
        "category": "Investing Fundamentals",
        "source": "sec_investor",
        "keywords": [
            "fees",
            "investment"
        ],
        "geo": [
            "global"
        ],
        "problem": "Investors may compare products by recent performance while overlooking ongoing costs.",
        "stakes": "Fees reduce the amount remaining in an investment and can compound over long periods.",
        "explanation": "Fund and account costs can include management charges, transaction costs and other expenses described in official documents.",
        "action": "Read the fee disclosures and compare total costs, not just a headline return."
    },
    {
        "slug": "what-dividends-mean",
        "title": "What a company dividend is—and why it can change",
        "category": "Stocks, Bonds and ETFs",
        "source": "sec_investor",
        "keywords": [
            "company",
            "stock"
        ],
        "geo": [
            "global"
        ],
        "problem": "Some investors treat a dividend as a guaranteed payment from a company.",
        "stakes": "A company may reduce, suspend or stop a dividend, and the share price can still fall.",
        "explanation": "Dividends are distributions a company may choose to make under its policies and financial position; they are not guaranteed.",
        "action": "Review the company's dividend policy, financial condition and risks rather than relying on past payments."
    },
    {
        "slug": "index-funds-explained",
        "title": "What an index fund tries to track",
        "category": "Stocks, Bonds and ETFs",
        "source": "sec_investor",
        "keywords": [
            "fund",
            "investment"
        ],
        "geo": [
            "global"
        ],
        "problem": "The term index fund can sound like a guarantee that an investment will match the market exactly.",
        "stakes": "Tracking differences, fees and the index itself can affect results, and the fund can still lose value.",
        "explanation": "An index fund aims to follow a selected market index before or after costs, depending on its design.",
        "action": "Check which index it tracks, what it holds, its fees and how closely it has followed the index."
    },
    {
        "slug": "currency-risk-for-investors",
        "title": "How exchange-rate changes can affect an investment",
        "category": "Investing Fundamentals",
        "source": "sec_investor",
        "keywords": [
            "investment",
            "risk"
        ],
        "geo": [
            "global"
        ],
        "problem": "An investment denominated in another currency may appear attractive based on its local-currency price.",
        "stakes": "Exchange-rate movements can increase or reduce the value received when money is converted back.",
        "explanation": "Currency risk is an additional source of uncertainty for investments and cross-border transactions.",
        "action": "Check the currency of the asset and consider how a change in exchange rates could affect your result."
    },
    {
        "slug": "inflation-and-cash-savings",
        "title": "How inflation can affect money kept in cash",
        "category": "Inflation and Purchasing Power",
        "source": "bou_literacy",
        "keywords": [
            "inflation",
            "saving"
        ],
        "geo": [
            "Uganda",
            "East Africa"
        ],
        "problem": "Money held in cash may keep the same face value while prices around it change.",
        "stakes": "If prices rise, the amount may buy fewer goods and services than before.",
        "explanation": "Inflation reduces purchasing power over time; different saving options have different access, safety and return characteristics.",
        "action": "Review your savings purpose and time horizon, and compare suitable options without ignoring risk or access needs."
    },
    {
        "slug": "real-return-after-inflation",
        "title": "What a real return means after inflation",
        "category": "Investing Fundamentals",
        "source": "sec_investor",
        "keywords": [
            "investment",
            "inflation"
        ],
        "geo": [
            "global"
        ],
        "problem": "A savings or investment return may look positive before considering the change in prices.",
        "stakes": "The purchasing power of the money may grow more slowly than the nominal balance suggests.",
        "explanation": "A real return adjusts a nominal return for inflation and may also need to account for fees and taxes.",
        "action": "When comparing long-term outcomes, consider inflation and applicable costs as well as the stated rate."
    },
    {
        "slug": "insurance-excess-and-deductibles",
        "title": "What an insurance excess or deductible means",
        "category": "Insurance",
        "source": "bou_literacy",
        "keywords": [
            "insurance",
            "risk"
        ],
        "geo": [
            "Uganda",
            "East Africa"
        ],
        "problem": "A policyholder may focus on the premium without understanding the amount they must pay when making a claim.",
        "stakes": "An unexpected out-of-pocket cost can make a policy less useful than the customer expected.",
        "explanation": "An excess or deductible is the portion of a covered loss the policyholder must bear under the contract.",
        "action": "Check the excess, exclusions, limits and claim conditions before buying or renewing cover."
    },
    {
        "slug": "life-insurance-needs-change",
        "title": "Why insurance needs can change as family responsibilities change",
        "category": "Insurance",
        "source": "bou_literacy",
        "keywords": [
            "insurance",
            "family"
        ],
        "geo": [
            "Uganda",
            "East Africa"
        ],
        "problem": "A person's financial responsibilities can change after marriage, children, a home purchase or a new loan.",
        "stakes": "Cover that no longer matches a household's responsibilities may leave important financial risks unaddressed.",
        "explanation": "Insurance needs depend on dependants, debts, assets, income and existing protection; there is no universal policy amount.",
        "action": "Review your existing cover when major life circumstances change and compare the policy terms with your current obligations."
    },
    {
        "slug": "verify-a-financial-provider",
        "title": "How to check whether a financial provider is authorised",
        "category": "Financial Scams and Fraud",
        "source": "sec_behavior",
        "keywords": [
            "investor",
            "information"
        ],
        "geo": [
            "global"
        ],
        "problem": "A professional-looking website or social-media account can make an unverified provider appear trustworthy.",
        "stakes": "Sending money to an unauthorised provider can make it difficult to recover funds or seek protection.",
        "explanation": "Authorisation and registration checks should be made with the relevant regulator using its official records and contact details.",
        "action": "Find the regulator for your country, search its official register and verify the provider's exact legal name before sending money."
    },
    {
        "slug": "ponzi-scheme-warning-signs",
        "title": "Why unusually steady high returns deserve careful checking",
        "category": "Financial Scams and Fraud",
        "source": "sec_behavior",
        "keywords": [
            "investor",
            "risk"
        ],
        "geo": [
            "global"
        ],
        "problem": "An investment offer may promise high returns with little explanation of how the money is generated.",
        "stakes": "Investors may lose money when returns depend on funds from new participants rather than genuine business activity.",
        "explanation": "Ponzi schemes use money from newer participants to pay earlier participants and can collapse when inflows slow.",
        "action": "Do not rely on testimonials; verify the business model, provider authorisation and independent financial information."
    },
    {
        "slug": "protect-one-time-passwords",
        "title": "Why you should never share a one-time password",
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
        "problem": "A caller or message may ask for a one-time code while pretending to help with a transaction or account problem.",
        "stakes": "Sharing the code can allow someone else to approve access or a payment.",
        "explanation": "One-time passwords and verification codes are security credentials; legitimate support should not ask a customer to disclose them to an unknown caller.",
        "action": "Keep codes private, end suspicious calls and contact the provider through its official app, branch or published number."
    },
    {
        "slug": "check-a-mobile-money-recipient",
        "title": "A quick check before confirming a mobile-money transfer",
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
        "problem": "A transfer can be sent to the wrong number if details are entered quickly or copied incorrectly.",
        "stakes": "A mistaken transfer may be difficult to reverse and can delay access to money needed for essentials.",
        "explanation": "Checking the recipient name, number and amount before confirmation reduces avoidable transaction errors.",
        "action": "Pause at the confirmation screen and verify every detail before entering your PIN."
    },
    {
        "slug": "keep-business-records",
        "title": "Why small businesses need simple, regular records",
        "category": "Entrepreneurship and Cash Flow",
        "source": "fdic_money_smart",
        "keywords": [
            "business",
            "record"
        ],
        "geo": [
            "global"
        ],
        "problem": "A small business owner may remember sales and costs without writing them down consistently.",
        "stakes": "Missing records make it harder to understand profitability, manage cash and meet reporting obligations.",
        "explanation": "Basic records of sales, expenses, stock and payments help owners make informed operating decisions.",
        "action": "Start a daily record of money received and paid, keep receipts and review the totals regularly."
    },
    {
        "slug": "price-products-using-full-costs",
        "title": "How to set a selling price using more than the purchase cost",
        "category": "Entrepreneurship and Cash Flow",
        "source": "fdic_money_smart",
        "keywords": [
            "business",
            "expenses"
        ],
        "geo": [
            "global"
        ],
        "problem": "A trader may set a price by adding a small amount to the purchase cost of stock.",
        "stakes": "Ignoring transport, rent, labour, spoilage and other costs can leave the business without enough cash to operate.",
        "explanation": "A sustainable price considers direct costs, operating expenses, market conditions and customer value.",
        "action": "List the full costs of supplying the product, then check whether the selling price covers them and is realistic for customers."
    },
    {
        "slug": "manage-stock-with-cash-flow",
        "title": "Why too much stock can tie up a small business's cash",
        "category": "Entrepreneurship and Cash Flow",
        "source": "fdic_money_smart",
        "keywords": [
            "business",
            "cash"
        ],
        "geo": [
            "global"
        ],
        "problem": "A business owner may use most available cash to buy stock that takes time to sell.",
        "stakes": "Money tied up in slow-moving inventory may not be available for rent, wages or fast-selling products.",
        "explanation": "Inventory decisions affect cash flow because money leaves before some stock is sold and collected as cash.",
        "action": "Track which items sell quickly and slowly, and plan purchases around demand and upcoming payments."
    },
    {
        "slug": "prepare-for-seasonal-business-income",
        "title": "How a seasonal business can plan for quieter months",
        "category": "Entrepreneurship and Cash Flow",
        "source": "fdic_money_smart",
        "keywords": [
            "business",
            "income"
        ],
        "geo": [
            "global"
        ],
        "problem": "Some businesses earn most of their income during particular seasons or events.",
        "stakes": "If all strong-season income is spent immediately, the business may struggle to cover costs during slower months.",
        "explanation": "A cash-flow plan accounts for uneven sales, recurring expenses and the timing of supplier and customer payments.",
        "action": "Estimate busy and quiet periods, set aside money for predictable costs and review the forecast as sales change."
    },
    {
        "slug": "financial-goals-for-young-adults",
        "title": "How young adults can set a first financial goal",
        "category": "Financial Literacy",
        "source": "cfpb_habits",
        "keywords": [
            "goals",
            "saving"
        ],
        "geo": [
            "global"
        ],
        "problem": "A young adult may want to save or reduce spending but feel unsure where to begin.",
        "stakes": "Without a clear goal, it can be difficult to choose a realistic amount or track progress.",
        "explanation": "A useful first goal is specific, affordable and connected to a time frame and a practical action.",
        "action": "Choose one goal, write down the amount and date, and decide what small action you can repeat."
    },
    {
        "slug": "talk-about-money-as-a-household",
        "title": "How households can plan shared expenses together",
        "category": "Budgeting and Money Management",
        "source": "cfpb_toolkit",
        "keywords": [
            "budget",
            "expenses"
        ],
        "geo": [
            "global"
        ],
        "problem": "Household members may have different expectations about bills, savings and shared responsibilities.",
        "stakes": "Misunderstandings can cause missed payments, duplicated spending or conflict over priorities.",
        "explanation": "A household plan makes income, shared costs, responsibilities and financial goals visible to everyone involved.",
        "action": "Agree on a regular time to review shared expenses, due dates and who is responsible for each payment."
    },
    {
        "slug": "plan-for-school-costs",
        "title": "How to plan ahead for school expenses",
        "category": "Budgeting and Money Management",
        "source": "cfpb_toolkit",
        "keywords": [
            "expenses",
            "budget"
        ],
        "geo": [
            "Uganda",
            "East Africa"
        ],
        "problem": "School fees, uniforms, supplies and transport may arrive in large or seasonal amounts.",
        "stakes": "Waiting until the payment date can force a household to borrow or disrupt other essential spending.",
        "explanation": "Predictable education costs can be planned for by estimating dates and setting aside manageable amounts over time.",
        "action": "List the expected school costs and payment dates, then create a realistic savings plan around your household income."
    },
    {
        "slug": "compare-financial-products-carefully",
        "title": "How to compare financial products without focusing on one feature",
        "category": "Financial Literacy",
        "source": "fdic_money_smart",
        "keywords": [
            "financial",
            "products"
        ],
        "geo": [
            "global"
        ],
        "problem": "A product may advertise a low fee or high rate while important conditions appear elsewhere in the terms.",
        "stakes": "A narrow comparison can hide restrictions, risks or costs that matter more to the customer's needs.",
        "explanation": "A fair comparison considers purpose, cost, access, risk, provider authorisation and the full contract terms.",
        "action": "Write down the features that matter to you and compare the official product documents side by side."
    },
    {
        "slug": "understand-pension-contributions",
        "title": "What to check when reviewing pension contributions",
        "category": "Retirement Planning",
        "source": "bou_literacy",
        "keywords": [
            "retirement",
            "saving"
        ],
        "geo": [
            "Uganda",
            "East Africa"
        ],
        "problem": "Workers may not know how contributions are calculated or where to check their pension information.",
        "stakes": "Errors or gaps may go unnoticed, affecting the information available when planning for retirement.",
        "explanation": "Pension rules, contribution rates and benefit conditions vary by country and scheme, so official scheme information matters.",
        "action": "Review your contribution statement and confirm the applicable rules with the authorised pension provider or regulator."
    },
    {
        "slug": "avoid-investing-money-needed-soon",
        "title": "Why money needed soon may not belong in a volatile investment",
        "category": "Investing Fundamentals",
        "source": "sec_investor",
        "keywords": [
            "investment",
            "risk"
        ],
        "geo": [
            "global"
        ],
        "problem": "A person may invest money intended for a near-term bill because an asset has recently risen in value.",
        "stakes": "A market decline at the wrong time could force a sale at a loss or leave the bill unpaid.",
        "explanation": "Short time horizons reduce the ability to wait through market volatility; investment suitability depends on timing and risk.",
        "action": "Separate near-term essential money from long-term investment goals before evaluating market-based products."
    },
    {
        "slug": "understand-investment-liquidity",
        "title": "What liquidity means when choosing an investment",
        "category": "Investing Fundamentals",
        "source": "sec_investor",
        "keywords": [
            "investment",
            "risk"
        ],
        "geo": [
            "global"
        ],
        "problem": "An investment may look valuable on paper but be difficult or costly to sell quickly.",
        "stakes": "A lack of access when money is needed can create financial pressure or force a sale on unfavourable terms.",
        "explanation": "Liquidity describes how readily an asset can be converted to cash without a substantial loss in value.",
        "action": "Check how and when you can sell, what restrictions apply and what costs may arise."
    },
    {
        "slug": "avoid-concentrating-all-savings",
        "title": "Why putting all your savings in one place can create risk",
        "category": "Investing Fundamentals",
        "source": "sec_investor",
        "keywords": [
            "risk",
            "diversification"
        ],
        "geo": [
            "global"
        ],
        "problem": "A familiar company or product may seem safer simply because it is well known.",
        "stakes": "If one provider, asset or business fails, a large share of a person's money may be affected.",
        "explanation": "Diversification can reduce some concentration risks, but it does not remove market risk or guarantee a positive return.",
        "action": "Review how much of your money depends on one institution, asset or source of income and understand the protections that apply."
    },
    {
        "slug": "make-a-plan-for-windfalls",
        "title": "How to plan before spending a bonus or unexpected payment",
        "category": "Budgeting and Money Management",
        "source": "cfpb_toolkit",
        "keywords": [
            "income",
            "goals"
        ],
        "geo": [
            "global"
        ],
        "problem": "A bonus, gift or one-off payment can feel like money without an existing purpose.",
        "stakes": "Spending it quickly may leave debts, upcoming costs or savings goals unchanged.",
        "explanation": "A one-off payment can be allocated across urgent obligations, future goals and discretionary spending according to current priorities.",
        "action": "Before spending a windfall, list urgent obligations and choose how the remaining amount will be used."
    },
    {
        "slug": "review-recurring-subscriptions",
        "title": "How recurring subscriptions can affect a monthly budget",
        "category": "Budgeting and Money Management",
        "source": "cfpb_toolkit",
        "keywords": [
            "spending",
            "budget"
        ],
        "geo": [
            "global"
        ],
        "problem": "Small recurring payments may continue long after a person stops using a service.",
        "stakes": "Several forgotten subscriptions can reduce the money available for essentials or savings.",
        "explanation": "Recurring expenses should be reviewed like any other budget commitment, including renewal dates and cancellation conditions.",
        "action": "Check recent statements for recurring charges and cancel services you no longer need through the provider's official process."
    },
    {
        "slug": "understand-financial-wellbeing",
        "title": "What financial wellbeing means beyond your account balance",
        "category": "Financial Literacy",
        "source": "cfpb_wellbeing",
        "keywords": [
            "financial",
            "wellbeing"
        ],
        "geo": [
            "global"
        ],
        "problem": "People may judge their financial situation using only the balance in one account.",
        "stakes": "A single number does not show whether someone can meet obligations, manage shocks or make choices toward goals.",
        "explanation": "Financial wellbeing includes day-to-day control, capacity to absorb shocks, progress toward goals and freedom to make choices.",
        "action": "Review your ability to meet regular costs, handle unexpected expenses and make progress on goals rather than focusing on one balance."
    }
]
