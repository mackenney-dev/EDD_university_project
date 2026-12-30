# Car Dealership Manager

A desktop app for a car dealership, built for a university data structures course. It includes a search engine that indexes vehicles in hash tables and compares that with linear search. The app is in Spanish.

## Features

- **Customers** browse, filter and buy vehicles.
- **Employees** sell vehicles and follow their sales and commissions.
- **Administrators** get a dashboard with key figures, charts and queries.

The sample data is generated, and no real company is involved. The files hold 30,000 vehicles, 500 users and 10,000 transactions. The app loads the first 1,000 vehicles and 2,000 transactions to stay quick.

## Run it

Needs Python 3 with Tkinter.

```bash
pip install -r requirements.txt pillow
python main_compact.py
```

`python main_modular.py` opens the version with the search comparison.

Sample logins: `1001` (customer), `2001` (employee), `3001` (administrator).

## Structure

| Folder | Contents |
|---|---|
| `models/` | People, vehicles and transactions, as classes with inheritance |
| `src/data/` | CSV storage, the hash index and the search comparison |
| `src/ui/` | One window per role |
| `data/` | The sample data |
