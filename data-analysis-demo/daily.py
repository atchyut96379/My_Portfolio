"""Local example. Install dagster and run python daily.py."""
from dagster import DailyPartitionsDefinition, Definitions, asset, materialize

days = DailyPartitionsDefinition(start_date="2025-01-01")


@asset(partitions_def=days)
def orders(context):
    return [(context.partition_key, 1250), (context.partition_key, 550)]


@asset(partitions_def=days)
def reconciled_total(context, orders):
    expected_cents = 1800  # synthetic control total
    total = sum(amount for day, amount in orders if day == context.partition_key)
    if total != expected_cents:
        raise ValueError("Daily control total mismatch")
    return total


assets = [orders, reconciled_total]
defs = Definitions(assets=assets)

if __name__ == "__main__":
    materialize(assets, partition_key="2025-01-01")
