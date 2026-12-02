# mortgage rate bot

MortgageRateBot is an AI‑powered assistant that fetches the latest mortgage rates, compares them instantly, and creates personalized reports for loan brokers. Designed for real‑estate financing professionals, it streamlines daily rate updates and boosts broker productivity.

## Problem

Mortgage brokers spend valuable time manually gathering daily rate data from multiple lenders, reconciling discrepancies, and formatting reports for clients. This repetitive process reduces efficiency, increases the risk of errors, and limits the ability to provide timely, customized financing advice.

## Solution

MortgageRateBot automates the entire workflow. Using a secure mortgage data API, it retrieves current mortgage rates, runs AI‑driven comparisons, and generates custom mortgage reports in seconds. Brokers receive accurate, up‑to‑date information without leaving their workflow, allowing them to focus on client relationships and closing deals.

## Who is it for

- Mortgage loan brokers looking for faster, more reliable rate information.  
- Real‑estate financing agents who need to deliver personalized financing options to homebuyers.  
- Brokerage firms seeking to improve team productivity with automated reporting tools.

## Features

- **Daily rate updates** – Pulls the latest mortgage rates from multiple lenders each day.  
- **AI mortgage assistant** – Analyzes and compares rates to highlight the best options for each client profile.  
- **Custom mortgage reports** – Generates PDF/HTML reports tailored to individual borrowers, including rate trends and financing scenarios.  
- **RESTful API** – Simple endpoints (`/health` and a demo endpoint) for integration with existing broker platforms.  
- **Docker support** – Deploy the service quickly in any environment.  
- **Extensible configuration** – Adjust data sources, report templates, and comparison criteria via a single YAML file.

## Use cases

1. **Instant client proposals** – A broker receives a client request, runs MortgageRateBot, and sends a personalized rate comparison report within minutes.  
2. **Team dashboard** – A brokerage firm integrates the API into its internal dashboard, giving every agent real‑time access to the latest mortgage rates.  
3. **Automated email campaigns** – Schedule daily emails that include custom mortgage reports for leads who have opted in for rate updates.  
4. **Rate trend analysis** – Use the AI assistant to identify emerging trends in mortgage rates and advise clients on optimal timing for loan applications.

## Installation and configuration

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

For Docker users:

```bash
docker build -t app .
docker run -p 8000:8000 app
```

The service reads configuration from `config.yaml`. Update the file with your preferred data sources and report templates before starting the application.

## Usage examples

- **Health check**

  ```bash
  curl http://localhost:8000/health
  ```

  Returns `{ "status": "ok" }` if the service is running.

- **Demo endpoint**

  ```bash
  curl http://localhost:8000/demo?broker_id=123&client_id=456
  ```

  Returns a JSON payload with a sample custom mortgage report, including rate comparisons and financing suggestions.

- **Integrating into a broker portal**

  ```python
  import requests

  response = requests.get(
      "http://localhost:8000/demo",
      params={"broker_id": "789", "client_id": "101112"}
  )
  report = response.json()
  # Render the report in the portal UI
  ```

## Limitations

- The current demo endpoint provides a static example; production use requires configuring real data sources in `config.yaml`.  
- MortgageRateBot relies on publicly available mortgage data APIs; coverage may vary by region and lender.  
- Custom report templates are limited to the built‑in PDF and HTML formats; additional formats need further development.  

## Next steps

- Add support for additional lenders and regional mortgage data feeds.  
- Implement authentication and role‑based access for secure multi‑user environments.  
- Expand reporting options with Excel export and interactive visualizations.
