# Financial Analysis RAG for Investment Firms

This project implements a comprehensive Retrieval-Augmented Generation (RAG) system for real-time financial analysis, risk assessment, and automated report generation tailored for investment firms.

## Directory Structure
- `data_ingestion/`: Data connectors and ETL pipelines for financial sources (SEC EDGAR, Yahoo Finance, FRED, Bloomberg, Refinitiv, etc.)
- `models/`: Pre-trained and custom models (FinBERT, FinGPT, BloombergGPT, RAG pipeline)
- `risk_assessment/`: Volatility prediction, VaR, and uncertainty quantification modules
- `report_generation/`: Automated investment and compliance report generation
- `sentiment_analysis/`: Multi-source sentiment analysis and temporal pattern recognition
- `backtesting/`: Historical validation and benchmarking
- `utils/`: Configuration, logging, and helper utilities
- `tests/`: Unit and integration tests

## Setup Instructions
1. **Install Python 3.8+**
2. **Install dependencies:**
	```powershell
	pip install -r requirements.txt
	```
3. **Configure API keys:**
	- Edit `utils/config.py` and add your API keys for SEC EDGAR, FRED, Bloomberg, Refinitiv, and OpenAI.
4. **Run modules:**
	- Example: Fetch SEC filings
	  ```python
	  from data_ingestion.sec_edgar import fetch_sec_filings
	  filings = fetch_sec_filings('AAPL')
	  ```
	- Example: Run FinBERT sentiment analysis
	  ```python
	  from models.finbert import finbert_infer
	  result = finbert_infer("Apple stock is expected to rise.")
	  ```
	- Example: Predict volatility
	  ```python
	  from risk_assessment.volatility import predict_volatility
	  vol = predict_volatility('AAPL', horizon=30)
	  ```
	- Example: Generate investment report
	  ```python
	  from report_generation.nlg import generate_report
	  report = generate_report("Apple Q2 earnings beat expectations.")
	  ```

## How to Run End-to-End
1. **Data Ingestion:**
	- Use scripts in `data_ingestion/` to fetch and preprocess financial data.
2. **Model Inference:**
	- Use modules in `models/` for sentiment analysis, text generation, and RAG-based QA.
3. **Risk Assessment:**
	- Use `risk_assessment/` for volatility, VaR, and uncertainty quantification.
4. **Report Generation:**
	- Use `report_generation/` for automated investment and compliance reports.
5. **Sentiment Analysis:**
	- Use `sentiment_analysis/` for news, earnings call, and temporal sentiment analysis.
6. **Backtesting:**
	- Use `backtesting/` to validate strategies and benchmark performance.

## Notes
- Make sure all required packages are installed (see `requirements.txt`).
- Some modules require API keys (SEC, FRED, Bloomberg, Refinitiv, OpenAI).
- For large models (FinGPT, BloombergGPT), ensure you have sufficient hardware resources.
- For RAG pipeline, set up a document store and retriever for production use.

## References
See the project documentation for foundational papers, datasets, and APIs used.
